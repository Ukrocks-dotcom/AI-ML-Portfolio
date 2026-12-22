# DocRetrieval
**Evidence-first local search with abstention**

Python · NLP · TF-IDF · cosine similarity · FastAPI

A small retrieval system answers queries by returning ranked, attributed passages from a local knowledge base. It avoids inventing an answer when no document matches. This is the **retrieval layer** of a possible RAG system, not an LLM or generative chatbot.

```mermaid
flowchart LR
A[Local articles] --> B[TF-IDF corpus index]
C[Query] --> D[Transform query]
B --> E[Cosine similarity]
D --> E
E --> F[Rank and threshold]
F --> G[Sources or abstain]
```

## Reproduce
```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python main.py --evaluate
python main.py "precision recall confusion matrix"
uvicorn api:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/ for the search UI, or http://127.0.0.1:8000/docs for the interactive API documentation.

Example API call:
```bash
curl -X POST http://127.0.0.1:8000/search -H "Content-Type: application/json" -d '{"query":"precision recall","k":3}'
```

## Measured result
Eight original articles and eight hand-authored queries are included. No external service, network or API key is needed.

| Method | Recall@3 | MRR@3 | Top-1 accuracy |
|---|---:|---:|---:|
| Token-overlap baseline | 1.00 | 1.00 | 1.00 |
| TF-IDF | 1.00 | 1.00 | 1.00 |

The unknown query "quasar meteorite nebula" returned no sources. Both methods succeed on this deliberately small benchmark. That is not evidence of 100% real-world search quality. The score threshold of 0.08 is a demonstration heuristic, not calibrated confidence.

## Code map
- `knowledge.json` — original corpus
- `main.py` — retrieval and evaluation
- `api.py`, `demo.html` — local API and browser demo
- `tests/` — ranking, abstention, invalid input, API contract
- `results.json` — measured results
- `LEARNING_GUIDE.md` — step-by-step explanation

## Next steps
Add difficult paraphrases, a larger held-out benchmark, hybrid lexical/semantic retrieval, chunking and calibrated abstention. For an eventual generation layer, use only retrieved evidence and verify citations.
