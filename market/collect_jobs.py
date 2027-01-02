"""Download open jobs from the public job boards of about 250 companies.

Greenhouse, Ashby and Lever publish these lists so that other sites can show them.
The result goes to market/jobs.json, which stays on your computer.
"""

import html
import json
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
GREENHOUSE = """
2k affirm airbnb airtable algolia andurilindustries anthropic appen arizeai asana assemblyai attentive axon block
braze brex c6bank cabify calm canonical carta celonis checkr chime cloudflare cockroachlabs coinbase contentful
coreweave databricks datadog dataiku deliveroo descript discord doordashusa dropbox duolingo elastic epicgames faire
figma fivetran flatironhealth flexport gitlab gleanwork glossier gocardless gongio graphcore gusto hubspotjobs
humeai inflectionai instacart intercom invisibletech khanacademy klaviyo labelbox lattice lyft mercury mixpanel
modernhealth mongodb monzo motive n26 newrelic nextdoor nuro observeai okta oscar pagerduty peloton pinterest reddit
relativity riotgames robinhood roblox roku rubrik salesloft samsara scaleai scopely sigmacomputing snorkelai sofi
spacex stabilityai starburst stitchfix stripe sumologic tanium toast togetherai traderepublicbank turing twilio
twitch typeface typeform verkada vtex waymo wildlifestudios wise yext zocdoc zscaler
""".split()
ASHBY = """
abridge airbyte alan alma ambiencehealthcare apollo arcade artisan astronomer attio baseten bland braintrust
cartesia causal clerk clickhouse cognition cohere column composio corti cube decagon deepl dust e2b elevenlabs exa
factory firecrawl freed grow-therapy harvey headway hedra helsing hex hightouch knock krea langchain legora
lightdash linear livekit llamaindex lovable magic materialize maven-clinic mercor mintlify modal motherduck
multiverse n8n nabla neon nomic notion numeric openai parloa pennylane perplexity persona photoroom pika pinecone
plaid poolside posthog prefect qonto railway ramp reka render replit rescale resend retell-ai rogo runway sardine
sentry sesame sierra snowflake socure speakeasy suno supabase synthesia tandem-health tavus twelve-labs unify unit
unstructured vanta vapi warp weaviate workos writer zapier
""".split()
LEVER = """
15five anchorage bazaarvoice binance coupa cred dnb fullscript gopuff ion jumpcloud levelai matchgroup meesho
metabase neighbor nium olo outreach palantir pattern paytmpayments ro rover saviynt swile tala veeva wealthfront
weride wpromote zeta zoox
""".split()


def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "ai-ml-career-path", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=40) as answer:
            return json.load(answer)
    except (OSError, ValueError):
        return None     # a company left this board


def plain(text):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(html.unescape(text or "")))).strip()


def greenhouse(company):
    data = get(f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs?content=true") or {}
    return [{"company": company, "title": j["title"], "loc": (j.get("location") or {}).get("name") or "", "url": j["absolute_url"],
             "date": (j.get("first_published") or j.get("updated_at") or "")[:10], "text": plain(j.get("content"))} for j in data.get("jobs", [])]


def ashby(company):
    data = get(f"https://api.ashbyhq.com/posting-api/job-board/{company}") or {}
    return [{"company": company, "title": j["title"], "loc": (j.get("location") or "") + (" | Remote" if j.get("isRemote") else ""),
             "url": j.get("jobUrl"), "date": (j.get("publishedAt") or "")[:10],
             "text": j.get("descriptionPlain") or plain(j.get("descriptionHtml"))} for j in data.get("jobs", [])]


def lever(company):
    data = get(f"https://api.lever.co/v0/postings/{company}?mode=json") or get(f"https://api.eu.lever.co/v0/postings/{company}?mode=json") or []
    return [{"company": company, "title": j["text"], "loc": (j.get("categories") or {}).get("location") or "", "url": j["hostedUrl"],
             "date": time.strftime("%Y-%m-%d", time.gmtime(j.get("createdAt", 0) / 1000)),
             "text": " ".join([j.get("descriptionPlain") or "", *(f"{x['text']} {plain(x['content'])}" for x in j.get("lists", [])),
                               j.get("additionalPlain") or ""])} for j in data]


def main():
    work = [(greenhouse, c) for c in GREENHOUSE] + [(ashby, c) for c in ASHBY] + [(lever, c) for c in LEVER]
    with ThreadPoolExecutor(8) as pool:
        jobs = [job for found in pool.map(lambda w: w[0](w[1]), work) for job in found]
    (HERE / "jobs.json").write_text(json.dumps(jobs, ensure_ascii=False), encoding="utf-8")
    print(f"{len(jobs)} jobs from {len({j['company'] for j in jobs})} companies")


if __name__ == "__main__":
    main()
