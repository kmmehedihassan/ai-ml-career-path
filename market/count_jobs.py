"""Count what open AI engineer jobs ask for.

    python market/collect_jobs.py     downloads the jobs into market/jobs.json (about 2 minutes)
    python market/count_jobs.py       counts them, and writes market/results.json

Only the counts are kept in this repo. The texts belong to the companies.
"""

import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
MOST_PER_COMPANY = 8        # so that one big company can't decide the result
I = re.I

AI = re.compile(r"\b(AI|LLMs?|Gen ?AI|Generative|Agents?|Agentic|Conversational)\b", I)
ML = re.compile(r"\b(machine learning|ML|MLOps)\b", I)
ENGINEER = re.compile(r"\b(engineer|engineers|developer|member of technical staff)\b", I)
# Other jobs that only carry "AI" in the title.
OTHER = re.compile(
    r"\b(manager|director|head of|vp|vice president|recruiter|network|networking|reliab\w*|sre|security|support|hardware|"
    r"data ?cent(er|re)|gpu|kernel|compiler|firmware|electrical|electronics|mechanical|materials|process|packaging|satellites?|"
    r"manufacturing|sales|curriculum|trainer|tutor|annotat\w*|writer|marketing|research|scientist|supply|facilit\w*|"
    r"infrastructure|infra|compute|inference|training|robot\w*|vision|perception|silicon|chip|test|qa|counsel|designer|analyst|"
    r"systems engineer|devops|data engineer|customer engineer|environmental|analytics|mission|community|strategy|endpoint|value engineer|solutions? (architect|engineer|consult\w*)|account|customer success)\b", I)

SKILLS = json.loads((HERE / "skills.json").read_text(encoding="utf-8"))
LANGCHAIN_OWN = {"langchain"}      # their own product appears in every post
FACTS = {
    "degree": r"\b(bachelor|master|ph\.?d|degree)\b",
    "or_experience": r"\b(or|and/or) (equivalent|comparable|similar)( \w+){0,3} experience\b|\bequivalent (practical |work |professional |industry )*experience\b",
    "show_your_work": r"\b(portfolio|github|side projects?|open[- ]source|things you('ve| have) built|personal projects?)\b",
    "shipped": r"\bshipp(ed|ing)\b",
    "own": r"\bend[- ]to[- ]end\b",
}
TITLES = {
    "Applied AI engineer": r"\bapplied (ai|engineer)", "Forward deployed or deployment engineer": r"\bforward[- ]deployed|\bdeployment engineer|\bFDE\b",
    "Software engineer, AI or agents": r"\bsoftware engineer|\b(back|front|full)[- ]?(end|stack)", "AI engineer": r"\bai (software |application |product |platform )?engineer",
}
ENTRY = re.compile(r"\b(junior|jr|associate|intern|internship|new grad\w*|graduate|entry|early career|apprentice|engineer i)\b", I)
SENIOR = re.compile(r"\b(senior|sr|staff|principal|lead|distinguished|architect)\b", I)
YEARS = re.compile(r"(\d{1,2})\s*(?:\+|plus)?\s*(?:(?:-|–|—|to)\s*\d{1,2}\s*\+?)?\s*(?:years|yrs)[^.;]{0,90}?\b(?:experience|build\w*|develop\w*|work\w*|engineering|software|shipping|hands-on|professional)\b", I)
ASIA = re.compile(r"\b(bangladesh|dhaka|india|bengaluru|bangalore|hyderabad|noida|gurgaon|pune|mumbai|delhi|singapore|pakistan|sri lanka|apac|asia)\b", I)
ANYWHERE = re.compile(r"\b(worldwide|anywhere(?! in)|global(ly)?)\b", I)


def kind(title):
    """Return "ai", "ml" or None for a job title."""
    if not ENGINEER.search(title) or re.search(r"\b(manager|director|head|recruiter|research|scientist)\b", title, I):
        return None
    if ML.search(title):
        return "ml"
    return "ai" if AI.search(title) and not OTHER.search(title) else None


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?:;])\s+|\n+|•", text) if s.strip()]


def own_words(jobs):
    """Remove sentences that a company repeats in most of its posts, such as "About us"."""
    posts, repeated = defaultdict(list), {}
    for job in jobs:
        posts[job["company"]].append(set(sentences(job["text"])))
    for company, texts in posts.items():
        seen = Counter(s for t in texts for s in t)
        repeated[company] = {s for s, n in seen.items() if n >= 4 and n / len(texts) > 0.25}
    return lambda job: " ".join(s for s in sentences(job["text"]) if s not in repeated[job["company"]])


def unique(jobs):
    """One job posted in five cities counts once. Keep the newest few of each company."""
    found, counted = {}, Counter()
    for job in sorted(jobs, key=lambda j: j["date"], reverse=True):
        name = (job["company"], re.sub(r"\W+", " ", job["title"].lower()).strip())
        if name not in found and counted[job["company"]] < MOST_PER_COMPANY:
            counted[job["company"]] += 1
            found[name] = job
    return list(found.values())


def years_asked(text):
    """Years of experience in total. "5+ years of software, 2+ with LLMs" asks for 5."""
    found = [int(n) for n in YEARS.findall(text) if 0 < int(n) <= 15]
    return max(found) if found else None


def share(part, whole):
    return round(100 * part / whole) if whole else 0


def summary(jobs, clean):
    texts = [clean(j) for j in jobs]
    years = [y for y in map(years_asked, texts) if y]
    skills = {name: share(sum(bool(re.search(p, t, I)) for j, t in zip(jobs, texts)
                              if not (name.startswith("LangChain") and j["company"] in LANGCHAIN_OWN)), len(jobs))
              for name, p in SKILLS.items()}
    return {
        "jobs": len(jobs), "companies": len({j["company"] for j in jobs}),
        "skills": dict(sorted(skills.items(), key=lambda x: -x[1])),
        "web": share(sum(bool(re.search(SKILLS["TypeScript or JavaScript"] + "|" + SKILLS["React or front end"], t, I)) for t in texts), len(jobs)),
        "facts": {name: share(sum(bool(re.search(p, t, I)) for t in texts), len(jobs)) for name, p in FACTS.items()},
        "titles": {name: share(sum(bool(re.search(p, j["title"], I)) for j in jobs), len(jobs)) for name, p in TITLES.items()},
        "entry_level": sum(bool(ENTRY.search(j["title"]) and not SENIOR.search(j["title"])) for j in jobs),
        "senior": sum(bool(SENIOR.search(j["title"])) for j in jobs),
        "say_years": len(years), "median_years": statistics.median(years) if years else None,
        "years": {str(y): n for y, n in sorted(Counter(years).items())},
        "three_years_or_less": sum(y <= 3 for y in years),
        "remote": sum("remote" in j["loc"].lower() for j in jobs),
        "asia": sum(bool(ASIA.search(j["loc"])) for j in jobs),
        "anywhere": sum(bool(ANYWHERE.search(j["loc"])) for j in jobs),
    }


def main():
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "jobs.json"
    jobs = json.loads(source.read_text(encoding="utf-8"))
    clean = own_words(jobs)
    groups = defaultdict(list)
    for job in jobs:
        if kind(job["title"]) and len(job["text"]) > 400:
            groups[kind(job["title"])].append(job)
    result = {"date": max(j["date"] for j in jobs), "all_jobs": len(jobs), "boards": len({j["company"] for j in jobs})}
    for name, found in groups.items():
        result[name] = {"found": len(found), **summary(unique(found), clean)}
    (HERE / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
