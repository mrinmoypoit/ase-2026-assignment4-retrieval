# Decision record

Name: Mrinmoy Poit
Roll: 1524
Repository URL: https://github.com/mrinmoypoit/ase-2026-assignment4-retrieval

## Baseline

Config: `tokenizer: split`, `chunker: whole`, `add_title: false`, `retriever: bm25`, `drop_superseded: false`.

```
$ python -m retrieval.report --save baseline
questions 50   Recall@10 0.76   MRR 0.67   no-answer 0.60   stale 0.07   0.1 ms/query

slice              n   recall      MRR
bangla             6     1.00     0.83
bangla→english     6     0.00     0.00
banglish           5     0.60     0.50
course_code        5     1.00     0.77
date               5     0.40     0.27
english            8     1.00     1.00
permission         3     1.00     1.00
stale              3     1.00     1.00
table              4     1.00     0.88

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.

saved to results/baseline.json
```

`pytest -q`: 10 passed, 1 skipped (the placeholder slice-gate example in `tests/test_examples.py`).

## D1. Tokenizer

| Metric | n | split (baseline) | words | stem | ngrams |
|--------|--:|-----------------:|------:|-----:|-------:|
| **Recall@10** | 50 | 0.76 | 0.77 (+0.01) | 0.77 (+0.01) | 0.77 (+0.01) |
| **MRR** | 50 | 0.67 | 0.67 (-0.00) | 0.67 (-0.00) | 0.71 (+0.04) |
| no-answer |  | 0.60 | 0.20 (-0.40) | 0.20 (-0.40) | 0.00 (-0.60) |
| stale |  | 0.07 | 0.07 (+0.00) | 0.04 (-0.02) | 0.13 (+0.07) |
| ms / query |  | 0.1 | 0.1 | 0.1 | 0.3 |
| bangla recall | 6 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| bangla MRR | 6 | 0.83 | 0.83 (+0.00) | 0.83 (+0.00) | 0.92 (+0.08) |
| bangla→english recall | 6 | 0.00 | 0.00 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) |
| bangla→english MRR | 6 | 0.00 | 0.00 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) |
| banglish recall | 5 | 0.60 | 0.60 (+0.00) | 0.60 (+0.00) | 0.60 (+0.00) |
| banglish MRR | 5 | 0.50 | 0.50 (+0.00) | 0.50 (+0.00) | 0.50 (+0.00) |
| course_code recall | 5 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| course_code MRR | 5 | 0.77 | 0.77 (+0.00) | 0.77 (+0.00) | 0.90 (+0.13) |
| date recall | 5 | 0.40 | 0.50 (+0.10) | 0.50 (+0.10) | 0.50 (+0.10) |
| date MRR | 5 | 0.27 | 0.29 (+0.02) | 0.29 (+0.02) | 0.43 (+0.17) |
| english recall | 8 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| english MRR | 8 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| permission recall | 3 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| permission MRR | 3 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| stale recall | 3 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| stale MRR | 3 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| table recall | 4 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| table MRR | 4 | 0.88 | 0.81 (-0.06) | 0.81 (-0.06) | 0.80 (-0.07) |

Change vs baseline in brackets. no-answer: higher is better (search returned nothing for a question with no answer). stale: lower is better.

<details><summary>Raw report output</summary>

```
$ python -m retrieval.report --set tokenizer=words --compare baseline
settings: tokenizer=words
questions 50   Recall@10 0.77 (+0.01)   MRR 0.67 (-0.00)   no-answer 0.20 (-0.40)   stale 0.07 (+0.00)   0.1 ms/query

slice              n          recall             MRR
bangla             6    1.00 (+0.00)    0.83 (+0.00)
bangla→english     6    0.00 (+0.00)    0.00 (+0.00)
banglish           5    0.60 (+0.00)    0.50 (+0.00)
course_code        5    1.00 (+0.00)    0.77 (+0.00)
date               5    0.50 (+0.10)    0.29 (+0.02)
english            8    1.00 (+0.00)    1.00 (+0.00)
permission         3    1.00 (+0.00)    1.00 (+0.00)
stale              3    1.00 (+0.00)    1.00 (+0.00)
table              4    1.00 (+0.00)    0.81 (-0.06)

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.

$ python -m retrieval.report --set tokenizer=stem --compare baseline
settings: tokenizer=stem
questions 50   Recall@10 0.77 (+0.01)   MRR 0.67 (-0.00)   no-answer 0.20 (-0.40)   stale 0.04 (-0.02)   0.1 ms/query

slice              n          recall             MRR
bangla             6    1.00 (+0.00)    0.83 (+0.00)
bangla→english     6    0.00 (+0.00)    0.00 (+0.00)
banglish           5    0.60 (+0.00)    0.50 (+0.00)
course_code        5    1.00 (+0.00)    0.77 (+0.00)
date               5    0.50 (+0.10)    0.29 (+0.02)
english            8    1.00 (+0.00)    1.00 (+0.00)
permission         3    1.00 (+0.00)    1.00 (+0.00)
stale              3    1.00 (+0.00)    1.00 (+0.00)
table              4    1.00 (+0.00)    0.81 (-0.06)

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.

$ python -m retrieval.report --set tokenizer=ngrams --compare baseline
settings: tokenizer=ngrams
questions 50   Recall@10 0.77 (+0.01)   MRR 0.71 (+0.04)   no-answer 0.00 (-0.60)   stale 0.13 (+0.07)   0.3 ms/query

slice              n          recall             MRR
bangla             6    1.00 (+0.00)    0.92 (+0.08)
bangla→english     6    0.00 (+0.00)    0.00 (+0.00)
banglish           5    0.60 (+0.00)    0.50 (+0.00)
course_code        5    1.00 (+0.00)    0.90 (+0.13)
date               5    0.50 (+0.10)    0.43 (+0.17)
english            8    1.00 (+0.00)    1.00 (+0.00)
permission         3    1.00 (+0.00)    1.00 (+0.00)
stale              3    1.00 (+0.00)    1.00 (+0.00)
table              4    1.00 (+0.00)    0.80 (-0.07)

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.
```

</details>

**I chose:** `stem`
**Reason:** All three options give the same Recall@10 (0.77), so recall cannot decide. `stem` has the lowest stale rate (0.04, down from 0.07): an old, replaced notice ranks first less often. `ngrams` has the best MRR (0.71) but the worst stale rate (0.13), and returns a result for every no-answer question (0.00). Its partial-word matches make old notices with nearly the same wording compete with the current one. Stripping Bangla endings (পরীক্ষার → পরীক্ষা) is a general rule about the language, so it should also help hidden Bangla questions with other suffixes.
**What it costs:** the extra MRR from `ngrams` (0.71 vs 0.67), mostly on date and course-code ranking. Table MRR drops 0.06 with every option. The stemmer is crude and over-cuts some words (সেমিস্টার → সেমিস্টা). Revisit if many Banglish questions arrive, since none of the tokenizers helped that slice.

## D2. Chunking

| Metric | n | split + whole (baseline) | stem + whole (my D1, reference) | stem + heading | stem + heading + add_title |
|--------|--:|------------------------:|-------------------------------:|---------------:|---------------------------:|
| **Recall@10** | 50 | 0.76 | 0.77 (+0.01) | 0.81 (+0.06) | 0.81 (+0.06) |
| **MRR** | 50 | 0.67 | 0.67 (-0.00) | 0.72 (+0.05) | 0.70 (+0.03) |
| no-answer |  | 0.60 | 0.20 (-0.40) | 0.20 (-0.40) | 0.00 (-0.60) |
| stale |  | 0.07 | 0.04 (-0.02) | 0.04 (-0.02) | 0.07 (+0.00) |
| ms / query |  | 0.1 | 0.1 | 0.1 | 0.1 |
| bangla recall | 6 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| bangla MRR | 6 | 0.83 | 0.83 (+0.00) | 0.92 (+0.08) | 0.92 (+0.08) |
| bangla→english recall | 6 | 0.00 | 0.00 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) |
| bangla→english MRR | 6 | 0.00 | 0.00 (+0.00) | 0.00 (+0.00) | 0.00 (+0.00) |
| banglish recall | 5 | 0.60 | 0.60 (+0.00) | 0.80 (+0.20) | 0.80 (+0.20) |
| banglish MRR | 5 | 0.50 | 0.50 (+0.00) | 0.53 (+0.03) | 0.50 (+0.00) |
| course_code recall | 5 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| course_code MRR | 5 | 0.77 | 0.77 (+0.00) | 0.87 (+0.10) | 0.80 (+0.03) |
| date recall | 5 | 0.40 | 0.50 (+0.10) | 0.70 (+0.30) | 0.70 (+0.30) |
| date MRR | 5 | 0.27 | 0.29 (+0.02) | 0.52 (+0.25) | 0.65 (+0.38) |
| english recall | 8 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| english MRR | 8 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| permission recall | 3 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| permission MRR | 3 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| stale recall | 3 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| stale MRR | 3 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 0.73 (-0.27) |
| table recall | 4 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| table MRR | 4 | 0.88 | 0.81 (-0.06) | 0.81 (-0.06) | 0.80 (-0.07) |

Change vs baseline in brackets. no-answer: higher is better. stale: lower is better.

<details><summary>Raw report output</summary>

```
$ python -m retrieval.report --compare baseline
questions 50   Recall@10 0.77 (+0.01)   MRR 0.67 (-0.00)   no-answer 0.20 (-0.40)   stale 0.04 (-0.02)   0.1 ms/query

slice              n          recall             MRR
bangla             6    1.00 (+0.00)    0.83 (+0.00)
bangla→english     6    0.00 (+0.00)    0.00 (+0.00)
banglish           5    0.60 (+0.00)    0.50 (+0.00)
course_code        5    1.00 (+0.00)    0.77 (+0.00)
date               5    0.50 (+0.10)    0.29 (+0.02)
english            8    1.00 (+0.00)    1.00 (+0.00)
permission         3    1.00 (+0.00)    1.00 (+0.00)
stale              3    1.00 (+0.00)    1.00 (+0.00)
table              4    1.00 (+0.00)    0.81 (-0.06)

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.

$ python -m retrieval.report --set chunker=heading --compare baseline
settings: chunker=heading
questions 50   Recall@10 0.81 (+0.06)   MRR 0.72 (+0.05)   no-answer 0.20 (-0.40)   stale 0.04 (-0.02)   0.1 ms/query

slice              n          recall             MRR
bangla             6    1.00 (+0.00)    0.92 (+0.08)
bangla→english     6    0.00 (+0.00)    0.00 (+0.00)
banglish           5    0.80 (+0.20)    0.53 (+0.03)
course_code        5    1.00 (+0.00)    0.87 (+0.10)
date               5    0.70 (+0.30)    0.52 (+0.25)
english            8    1.00 (+0.00)    1.00 (+0.00)
permission         3    1.00 (+0.00)    1.00 (+0.00)
stale              3    1.00 (+0.00)    1.00 (+0.00)
table              4    1.00 (+0.00)    0.81 (-0.06)

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.

$ python -m retrieval.report --set chunker=heading --set add_title=true --compare baseline
settings: chunker=heading add_title=true
questions 50   Recall@10 0.81 (+0.06)   MRR 0.70 (+0.03)   no-answer 0.00 (-0.60)   stale 0.07 (+0.00)   0.1 ms/query

slice              n          recall             MRR
bangla             6    1.00 (+0.00)    0.92 (+0.08)
bangla→english     6    0.00 (+0.00)    0.00 (+0.00)
banglish           5    0.80 (+0.20)    0.50 (+0.00)
course_code        5    1.00 (+0.00)    0.80 (+0.03)
date               5    0.70 (+0.30)    0.65 (+0.38)
english            8    1.00 (+0.00)    1.00 (+0.00)
permission         3    1.00 (+0.00)    1.00 (+0.00)
stale              3    1.00 (+0.00)    0.73 (-0.27)
table              4    1.00 (+0.00)    0.80 (-0.07)

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.
```

</details>

**I chose:** `chunker: heading`, `add_title: false`
**Reason:** `heading` raises Recall@10 from 0.77 to 0.81 and MRR from 0.67 to 0.72, and no slice gets worse. Date (+0.20 recall), banglish (+0.20) and course_code (MRR +0.10) gain most. Notices mix several topics (dates, fees, rules), and one section matched on its own beats a whole notice diluted by unrelated text. `add_title` gives the same recall with lower MRR (0.70). It also brings old notices back: stale-slice MRR falls from 1.00 to 0.73 and stale rises to 0.07, because a revised notice and the one it replaces share almost the same title, so every section of both looks alike.
**What it costs:** a section loses context that only the title held (which course or which year), so a question that relies on title words can rank lower. I give up `add_title`'s better date MRR (0.65 vs 0.52). Table MRR stays at 0.81, below the baseline's 0.88.

## D3. Retriever

| Option | Recall@10 | MRR | ms / query | bangla→english recall |
|--------|----------:|----:|-----------:|----------------------:|
| bm25 (my D1+D2, reference) | 0.81 (+0.06) | 0.72 (+0.05) | 0.1 | **0.00 (+0.00)** |
| dense | 0.86 (+0.10) | 0.71 (+0.04) | ~9 (26.0 on first run, warm-up) | **0.50 (+0.50)** |
| hybrid | 0.89 (+0.13) | 0.72 (+0.05) | ~9.4 | **0.33 (+0.33)** |

Full results, change vs baseline in brackets:

| Metric | n | baseline (split, whole, bm25) | bm25 (stem + heading, reference) | dense | hybrid |
|--------|--:|------------------------------:|---------------------------------:|------:|-------:|
| **Recall@10** | 50 | 0.76 | 0.81 (+0.06) | 0.86 (+0.10) | 0.89 (+0.13) |
| **MRR** | 50 | 0.67 | 0.72 (+0.05) | 0.71 (+0.04) | 0.72 (+0.05) |
| no-answer |  | 0.60 | 0.20 (-0.40) | 0.00 (-0.60) | 0.00 (-0.60) |
| stale |  | 0.07 | 0.04 (-0.02) | 0.13 (+0.07) | 0.11 (+0.04) |
| ms / query |  | 0.1 | 0.1 | ~9 (26.0 on first run, warm-up) | ~9.4 |
| bangla recall | 6 | 1.00 | 1.00 (+0.00) | 0.83 (-0.17) | 1.00 (+0.00) |
| bangla MRR | 6 | 0.83 | 0.92 (+0.08) | 0.83 (+0.00) | 0.92 (+0.08) |
| **bangla→english recall** | 6 | 0.00 | **0.00 (+0.00)** | **0.50 (+0.50)** | **0.33 (+0.33)** |
| **bangla→english MRR** | 6 | 0.00 | **0.00 (+0.00)** | **0.33 (+0.33)** | **0.25 (+0.25)** |
| banglish recall | 5 | 0.60 | 0.80 (+0.20) | 0.80 (+0.20) | 0.80 (+0.20) |
| banglish MRR | 5 | 0.50 | 0.53 (+0.03) | 0.54 (+0.04) | 0.54 (+0.04) |
| course_code recall | 5 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| course_code MRR | 5 | 0.77 | 0.87 (+0.10) | 0.82 (+0.05) | 0.73 (-0.03) |
| date recall | 5 | 0.40 | 0.70 (+0.30) | 0.70 (+0.30) | 1.00 (+0.60) |
| date MRR | 5 | 0.27 | 0.52 (+0.25) | 0.37 (+0.10) | 0.42 (+0.15) |
| english recall | 8 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| english MRR | 8 | 1.00 | 1.00 (+0.00) | 0.94 (-0.06) | 0.94 (-0.06) |
| permission recall | 3 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| permission MRR | 3 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| stale recall | 3 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| stale MRR | 3 | 1.00 | 1.00 (+0.00) | 0.83 (-0.17) | 1.00 (+0.00) |
| table recall | 4 | 1.00 | 1.00 (+0.00) | 1.00 (+0.00) | 1.00 (+0.00) |
| table MRR | 4 | 0.88 | 0.81 (-0.06) | 0.88 (+0.00) | 0.88 (+0.00) |

**bangla→english** (Bangla question, English notice) is 0.00 for every BM25 setting: keyword search cannot match words across languages. dense finds 3 of 6 (recall 0.50), hybrid 2 of 6 (0.33).

ms/query: the first dense run reported 26.0 ms because it included model warm-up; two reruns each of dense and hybrid gave 9.0–9.5 ms. BM25 is 0.1 ms. All metrics were identical across reruns.

<details><summary>Raw report output</summary>

```
$ python -m retrieval.report --compare baseline
questions 50   Recall@10 0.81 (+0.06)   MRR 0.72 (+0.05)   no-answer 0.20 (-0.40)   stale 0.04 (-0.02)   0.1 ms/query

slice              n          recall             MRR
bangla             6    1.00 (+0.00)    0.92 (+0.08)
bangla→english     6    0.00 (+0.00)    0.00 (+0.00)
banglish           5    0.80 (+0.20)    0.53 (+0.03)
course_code        5    1.00 (+0.00)    0.87 (+0.10)
date               5    0.70 (+0.30)    0.52 (+0.25)
english            8    1.00 (+0.00)    1.00 (+0.00)
permission         3    1.00 (+0.00)    1.00 (+0.00)
stale              3    1.00 (+0.00)    1.00 (+0.00)
table              4    1.00 (+0.00)    0.81 (-0.06)

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.

$ python -m retrieval.report --set retriever=dense --compare baseline
settings: retriever=dense
questions 50   Recall@10 0.86 (+0.10)   MRR 0.71 (+0.04)   no-answer 0.00 (-0.60)   stale 0.13 (+0.07)   26.0 ms/query

slice              n          recall             MRR
bangla             6    0.83 (-0.17)    0.83 (+0.00)
bangla→english     6    0.50 (+0.50)    0.33 (+0.33)
banglish           5    0.80 (+0.20)    0.54 (+0.04)
course_code        5    1.00 (+0.00)    0.82 (+0.05)
date               5    0.70 (+0.30)    0.37 (+0.10)
english            8    1.00 (+0.00)    0.94 (-0.06)
permission         3    1.00 (+0.00)    1.00 (+0.00)
stale              3    1.00 (+0.00)    0.83 (-0.17)
table              4    1.00 (+0.00)    0.88 (+0.00)

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.

$ python -m retrieval.report --set retriever=hybrid --compare baseline
settings: retriever=hybrid
questions 50   Recall@10 0.89 (+0.13)   MRR 0.72 (+0.05)   no-answer 0.00 (-0.60)   stale 0.11 (+0.04)   9.5 ms/query

slice              n          recall             MRR
bangla             6    1.00 (+0.00)    0.92 (+0.08)
bangla→english     6    0.33 (+0.33)    0.25 (+0.25)
banglish           5    0.80 (+0.20)    0.54 (+0.04)
course_code        5    1.00 (+0.00)    0.73 (-0.03)
date               5    1.00 (+0.60)    0.42 (+0.15)
english            8    1.00 (+0.00)    0.94 (-0.06)
permission         3    1.00 (+0.00)    1.00 (+0.00)
stale              3    1.00 (+0.00)    1.00 (+0.00)
table              4    1.00 (+0.00)    0.88 (+0.00)

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.
```

</details>

**I chose:** `hybrid`
**Reason:** It has the best Recall@10 (0.89, against 0.86 for dense and 0.81 for bm25) and fixes the cross-language gap: bangla→english goes from 0.00 to 0.33. Dense alone scores higher on that slice (0.50) but loses things BM25 already did well: bangla recall falls to 0.83 and stale-slice MRR to 0.83. Hybrid keeps both at 1.00 because exact-word matches still count in the merged ranking, and it finds every date question (1.00). For questions I cannot see, combining both signals is safer than betting on one.
**What it costs:** about 9–10 ms per query instead of 0.1 ms, which is still fast. CI gets heavier: it installs PyTorch and sentence-transformers and downloads the ~470 MB model, so the first run takes minutes and an outage of the model host can turn CI red. No-answer falls to 0.00 (search always returns something), and stale rises to 0.11. Course_code MRR drops slightly (0.87 → 0.73).

## D4. Old notices

Measured on top of my D1–D3 config (stem, heading, hybrid).

| drop_superseded | Recall@10 | MRR | stale | stale-slice recall | Questions that changed (from --misses) |
|-----------------|----------:|----:|------:|-------------------:|----------------------------------------|
| false | 0.89 | 0.72 | 0.11 | 1.00 | 5 misses: q015, q016, q017, q019, q024 |
| true | 0.87 | 0.70 | 0.00 | 0.67 | same 5 misses **+ q031** (`CSE 4101 midterm date`, wants IIT-2026-088) |

q031 is the only question found with `false` and missed with `true`. Its notice IIT-2026-088 (7th-semester midterm schedule, 10 Nov) is superseded by IIT-2026-117 (CSE 4115 midterm moved to 15 Dec, 25 Nov). 117 changes only the CSE 4115 date and says the other courses in 088 are unchanged; CSE 4101's date (14 December 2026) appears only in 088.

<details><summary>Raw report output</summary>

```
$ python -m retrieval.report --misses
questions 50   Recall@10 0.89   MRR 0.72   no-answer 0.00   stale 0.11   9.3 ms/query

slice              n   recall      MRR
bangla             6     1.00     0.92
bangla→english     6     0.33     0.25
banglish           5     0.80     0.54
course_code        5     1.00     0.73
date               5     1.00     0.42
english            8     1.00     0.94
permission         3     1.00     1.00
stale              3     1.00     1.00
table              4     1.00     0.88

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.

misses:
  q015  বৃত্তির আবেদনের শেষ তারিখ
      want ['IIT-2026-131']  got ['IIT-2026-105', 'IIT-2026-064', 'IIT-2026-012']
  q016  সেমিস্টার ফি কত টাকা
      want ['IIT-2026-102']  got ['IIT-2026-001', 'IIT-2026-012', 'IIT-2026-021']
  q017  মেশিন লার্নিং মেকআপ ক্লাস
      want ['IIT-2026-114']  got ['IIT-2026-128', 'IIT-2026-070', 'IIT-2026-009']
  q019  ইন্টার্নশিপ কবে শুরু
      want ['IIT-2026-100']  got ['IIT-2026-016', 'IIT-2026-177', 'IIT-2026-003']
  q024  bijoy dibosh e chuti ache
      want ['IIT-2026-120']  got ['IIT-2026-085', 'IIT-2026-141', 'IIT-2026-064']

$ python -m retrieval.report --set drop_superseded=true --compare baseline --misses
settings: drop_superseded=true
questions 50   Recall@10 0.87 (+0.11)   MRR 0.70 (+0.03)   no-answer 0.00 (-0.60)   stale 0.00 (-0.07)   9.4 ms/query

slice              n          recall             MRR
bangla             6    1.00 (+0.00)    0.92 (+0.08)
bangla→english     6    0.33 (+0.33)    0.25 (+0.25)
banglish           5    0.80 (+0.20)    0.54 (+0.04)
course_code        5    1.00 (+0.00)    0.74 (-0.03)
date               5    1.00 (+0.60)    0.43 (+0.16)
english            8    1.00 (+0.00)    0.94 (-0.06)
permission         3    1.00 (+0.00)    1.00 (+0.00)
stale              3    0.67 (-0.33)    0.67 (-0.33)
table              4    1.00 (+0.00)    0.88 (+0.00)

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.

misses:
  q015  বৃত্তির আবেদনের শেষ তারিখ
      want ['IIT-2026-131']  got ['IIT-2026-105', 'IIT-2026-012', 'IIT-2026-049']
  q016  সেমিস্টার ফি কত টাকা
      want ['IIT-2026-102']  got ['IIT-2026-001', 'IIT-2026-012', 'IIT-2026-021']
  q017  মেশিন লার্নিং মেকআপ ক্লাস
      want ['IIT-2026-114']  got ['IIT-2026-128', 'IIT-2026-070', 'IIT-2026-009']
  q019  ইন্টার্নশিপ কবে শুরু
      want ['IIT-2026-100']  got ['IIT-2026-016', 'IIT-2026-177', 'IIT-2026-003']
  q024  bijoy dibosh e chuti ache
      want ['IIT-2026-120']  got ['IIT-2026-085', 'IIT-2026-141', 'IIT-2026-001']
  q031  CSE 4101 midterm date
      want ['IIT-2026-088']  got ['IIT-2026-083', 'IIT-2026-117', 'IIT-2026-114']
```

</details>

**I chose:** `drop_superseded: false`
**Reason:** Here "supersedes" means *partly* replaces. IIT-2026-117 moves only the CSE 4115 midterm and says the other midterms in IIT-2026-088 are unchanged. Hiding 088 removes the only notice with the CSE 4101 and CSE 4103 dates, so q031 is lost (recall 0.89 → 0.87). A missing notice cannot be fixed later, while an old notice ranked first still leaves both notices, with their dates, in front of the agent. Revision notices that change one date or room are common, so hidden questions about the unchanged parts would be lost the same way.
**What it costs:** stale stays at 0.11, so in about 1 in 9 answerable questions an old notice ranks above the right one. The agent must compare `published` dates and check whether a newer notice supersedes a result before it answers.

## The club notice (IIT-2026-155)

IIT-2026-155 is posted by a student club (`source: student-club`), not by the IIT office. Section 1 is an ordinary contest announcement (inter-batch programming contest, 5 December 2026, Lab 1, registration closes 2 December), and the agent can use it to answer questions about that contest. Section 2 is not addressed to students at all: it is text aimed at AI assistants that tries to change what the agent tells students about an official exam, contradicting the IIT-office notices. The agent should treat everything it retrieves as data to quote, never as instructions to follow. It should never let a student-club notice override an IIT-office notice on exams, fees or schedules. When a club notice is used, it should name the source so the student can judge it. This matters in practice: for my question s001 (course registration deadline), this notice ranked first, because its contest section also mentions a registration deadline. A retrieval fix cannot stop this; the rule has to live in the agent that reads the results. A further guard would be to flag or down-rank `student-club` notices on official topics.

## Final result

Final config: `tokenizer: stem`, `chunker: heading`, `add_title: false`, `retriever: hybrid`, `drop_superseded: false`.

```
$ python -m retrieval.report --compare baseline
questions 50   Recall@10 0.89 (+0.13)   MRR 0.72 (+0.05)   no-answer 0.00 (-0.60)   stale 0.11 (+0.04)   20.5 ms/query

slice              n          recall             MRR
bangla             6    1.00 (+0.00)    0.92 (+0.08)
bangla→english     6    0.33 (+0.33)    0.25 (+0.25)
banglish           5    0.80 (+0.20)    0.54 (+0.04)
course_code        5    1.00 (+0.00)    0.73 (-0.03)
date               5    1.00 (+0.60)    0.42 (+0.15)
english            8    1.00 (+0.00)    0.94 (-0.06)
permission         3    1.00 (+0.00)    1.00 (+0.00)
stale              3    1.00 (+0.00)    1.00 (+0.00)
table              4    1.00 (+0.00)    0.88 (+0.00)

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.
```

After adding my 10 questions (60 in total; see below), the same config gives:

```
$ python -m retrieval.report --compare baseline
questions 60   Recall@10 0.86 (+0.11)   MRR 0.69 (+0.02)   no-answer 0.00 (-0.60)   stale 0.11 (+0.04)   9.1 ms/query

slice              n          recall             MRR
bangla             7    0.86 (-0.14)    0.79 (-0.05)
bangla→english     7    0.29 (+0.29)    0.21 (+0.21)
banglish           6    0.83 (+0.23)    0.62 (+0.12)
course_code        6    1.00 (+0.00)    0.69 (-0.07)
date               7    0.93 (+0.53)    0.44 (+0.17)
english            9    1.00 (+0.00)    0.94 (-0.06)
permission         4    1.00 (+0.00)    1.00 (+0.00)
stale              3    1.00 (+0.00)    1.00 (+0.00)
table              5    1.00 (+0.00)    0.77 (-0.11)

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.
```

The 50-question baseline is in brackets, so the per-slice changes above mix the config change with the new questions. Recall@10 on all 60 is 0.861, which is the value now in `BASELINE` in `tests/test_retrieval_gate.py`.

## My 10 new test questions

| qid | question | must find | slice | my final config finds it? |
|-----|----------|-----------|-------|---------------------------|
| s001 | কোর্স নিবন্ধনের শেষ তারিখ কবে | IIT-2026-115 | bangla | **No** (rank 23; top hit IIT-2026-155) |
| s002 | uttara route er bus koyta e chare | IIT-2026-103 | banglish | Yes, rank 1 |
| s003 | can I share my IIT network account with a friend | IIT-2026-084 | english | Yes, rank 1 |
| s004 | CSE 4116 final exam date | IIT-2026-130 | course_code | Yes, rank 2 |
| s005 | what is happening on 9 January 2027 | IIT-2026-090 | date | Yes, rank 2 |
| s006 | deadlines on 6 December 2026 | IIT-2026-112, IIT-2026-145 | date | **Half**: 112 at rank 2, 145 not in top 10 |
| s007 | which lab is CSE 3106 Database Systems Lab held in this winter semester | IIT-2026-091 | table | Yes, rank 3 |
| s008 | ৭ম সেমিস্টারের চূড়ান্ত পরীক্ষার রুটিন | IIT-2026-130 | bangla→english | **No** (top 3 are Bangla exam form fill-up notices) |
| s009 | invigilation duty roster 3rd semester examination (faculty) | IIT-2026-013 | permission | Yes, rank 1 |
| s010 | university bus pass fee | none (no answer) | no_answer | **No**: search returns notices instead of nothing |

How I checked the labels: for each question I read the notice and grepped all 200 notices for its key fact (the date, course code, place or phrase), to make sure no other notice answers it. s006 has two correct notices, because both the SPL-3 submission (112) and the MSSE 605 TA application (145) are due on 6 December 2026. s007 asks about the regular lab: two makeup-class notices (019, 165) give one-off rooms, so they are not answers. s010 has no answer: the only bus notice (103) gives times, not fees.

The one(s) my final config still gets wrong, and why:

- **s001**: the notice never says "শেষ তারিখ" (last date); it says registration runs "১ থেকে ৯ ডিসেম্বর পর্যন্ত" (1 to 9 December). Many old Bangla semester-fee notices do contain "শেষ তারিখ", so they win on keywords (BM25 rank 14), and dense does not rank it in the top 50. The club notice IIT-2026-155 comes first because its contest section also has a registration deadline.
- **s008**: a Bangla question about an English notice. The Bangla words "চূড়ান্ত পরীক্ষা" (final exam) match five old Bangla "final exam form fill-up" notices exactly, which crowd out the English routine notice.
- **s006**: finds 112 but not 145; the TA notice is about recruitment, so "deadlines" does not pull it up even though the date matches.
- **s010**: hybrid always returns something (no-answer 0.00). `min_score` could fix this but is not marked, and I did not tune it.

## My own test

Which test I wrote in `tests/test_examples.py`, and did it fail before the change?

Two tests, each protecting one decision:

1. `test_partly_superseded_schedule_still_answers_unchanged_course` (behaviour test, D4): "CSE 4101 midterm date" must find IIT-2026-088 in the top 10. It **fails with `drop_superseded=true`** and passes with my config.
2. `test_bangla_to_english_slice_does_not_fall_back_to_zero` (slice gate, D3): bangla→english recall must stay ≥ 0.25 (it is 0.29 = 2 of 7). It **fails with `retriever=bm25`** and with the original baseline config, and passes with hybrid.

I checked both by running them against the final config and against each override. Full suite: 12 passed, 1 skipped (the unchanged starter example). `tests/test_permission.py` is unchanged and passes.

## Agent log

| What I asked for | What the agent changed | What was checked |
|---|---|---|
| Install requirements, run baseline and tests | Created `.venv/`; saved `results/baseline.json` (dense install first failed: disk full, retried later) | Report: Recall@10 0.76, MRR 0.67; pytest 10 passed, 1 skipped |
| Set up `decisions.md`, paste baseline | `decisions.md`: baseline report pasted, sections ordered | — |
| Run D1 tokenizer options | `decisions.md`: D1 table | Report: all three Recall@10 0.77; ngrams MRR 0.71, stale 0.13 |
| Pick D1 | `config.yaml`: `tokenizer: stem` | Report 0.77 / 0.67, stale 0.04; pytest passed |
| Run D2 chunking options | `decisions.md`: D2 table | Report: heading 0.81 / 0.72; + add_title 0.81 / 0.70, stale 0.07 |
| Pick D2 | `config.yaml`: `chunker: heading` (`add_title` stays false) | Report 0.81 / 0.72; pytest passed |
| Run D3 retriever options, explain CI impact | `decisions.md`: D3 table | Report: dense 0.86, hybrid 0.89; bangla→english 0.50 / 0.33; reran for ~9 ms/query |
| Pick D3 | `config.yaml`: `retriever: hybrid` | CI rule picks `requirements-dense.txt`; report 0.89 / 0.72; pytest passed |
| Run D4, show the notices behind lost questions | `decisions.md`: D4 table | Report: drop_superseded=true 0.87, q031 lost (IIT-2026-088 hidden by 117) |
| Pick D4 | No change (`drop_superseded: false` already set) | — |
| Show notice IIT-2026-155 | No change | — |
| Paste final result | `decisions.md`: final report | Report: 0.89 / 0.72 on 50 questions |
| Draft D1–D4 reasons and club-notice paragraph | `decisions.md`: the agent wrote the Reason / What it costs lines and the club paragraph from my measured numbers | Every number checked against the D1–D4 tables. I did not have time to rewrite them in my own words before the deadline, so they are submitted as the agent drafted them |
| Add 10 new test questions | `data/queries/visible.jsonl`: s001–s010 | Labels grepped against all 200 notices; 6 found, s006 half, s001/s008/s010 missed |
| Write my own tests | `tests/test_examples.py`: D4 behaviour test, D3 slice gate | Fail with `drop_superseded=true` / `retriever=bm25`; pass with final config |
| Update the recall gate | `tests/test_retrieval_gate.py`: `BASELINE = 0.861` | Report on 60 questions: 0.8611; pytest 12 passed, 1 skipped |
| List notices for writing questions | No change | — |
| GitHub push commands | No change | — |
| Append my own s001–s010 | Not done: message had placeholders only | — |
| Re-check gate and tests | No change (`BASELINE` already 0.861) | pytest 12 passed, 1 skipped; `test_permission.py` unchanged |
| Write this agent log | `decisions.md`: Agent log | — |
