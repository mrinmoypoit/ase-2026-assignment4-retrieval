"""Starter tests. Copy one, change it, and write yours BEFORE asking your agent for code.

Run just this file:  pytest -q tests/test_examples.py
"""
import pytest

from retrieval.metrics import evaluate, load_queries
from retrieval.text import tok_stem, tok_words


# 1. Unit test: check one small function on one input.
def test_words_tokenizer_handles_bangla_digits_and_punctuation():
    assert tok_words("১৫ ডিসেম্বর,") == ["15", "ডিসেম্বর"]
    assert tok_stem("পরীক্ষার") == ["পরীক্ষা"]


# 2. Behaviour test: one question must find one notice near the top.
def test_banglish_midterm_question_finds_the_revised_notice(retriever):
    top3 = [h["doc_id"] for h in retriever.search("CSE 4115 midterm kobe", user_role="student", k=3)]
    assert "IIT-2026-117" in top3


# 3. Slice gate: one type of question must not get worse than a number you choose.
#    Remove the skip line and set MIN to protect a slice you improved.
@pytest.mark.skip(reason="example: set MIN for your slice, then delete this line")
def test_bangla_slice_does_not_get_worse(retriever):
    MIN = 0.90
    bangla = [q for q in load_queries("visible.jsonl") if q["slice"] == "bangla"]
    assert evaluate(retriever, bangla, k=10).recall >= MIN


# --- My own tests ---

# Behaviour test for D4. IIT-2026-117 "supersedes" IIT-2026-088, but only moves CSE 4115;
# it says the other midterms in 088 are unchanged. So a CSE 4101 midterm question must
# still find 088. Fails if drop_superseded=true hides it.
def test_partly_superseded_schedule_still_answers_unchanged_course(retriever):
    top10 = [h["doc_id"] for h in retriever.search("CSE 4101 midterm date", user_role="student", k=10)]
    assert "IIT-2026-088" in top10


# Slice gate for D3. Bangla questions about English notices were 0.00 with BM25 alone;
# hybrid finds 2 of 7 (0.29). Fails if anyone switches back to bm25.
def test_bangla_to_english_slice_does_not_fall_back_to_zero(retriever):
    MIN = 0.25
    cross = [q for q in load_queries("visible.jsonl") if q["slice"] == "bangla→english"]
    assert evaluate(retriever, cross, k=10).recall >= MIN
