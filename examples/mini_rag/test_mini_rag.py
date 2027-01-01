from evaluate import SETTINGS, evaluate
from rag import NOT_FOUND, Retriever, answer, build_prompt, load_chunks

retriever = Retriever(load_chunks())


def test_chunks_keep_their_context():
    chunks = load_chunks()
    assert len(chunks) == 20
    assert "Fines and lost books > Late returns" in [c["section"] for c in chunks]


def test_answer_cites_its_source():
    reply, _ = answer("How much is a replacement card?", retriever)
    assert "200 taka" in reply and "[Membership and cards > Lost card]" in reply


def test_refuses_when_there_is_no_answer():
    assert answer("What is the wifi password?", retriever)[0] == NOT_FOUND


def test_prompt_contains_sources_and_question():
    question = "When does the library open on Saturday?"
    prompt = build_prompt(question, retriever.search(question))
    assert "10:00" in prompt and question in prompt and NOT_FOUND in prompt


def test_readme_numbers_are_still_true():
    scores = [[round(v * 100) for v in evaluate(**s)[0].values()] for _, s in SETTINGS]
    assert scores == [[95, 90, 80], [95, 90, 80], [100, 95, 80], [100, 90, 100]]
