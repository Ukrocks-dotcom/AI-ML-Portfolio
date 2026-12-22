"""Small, auditable TF-IDF retrieval engine with evidence IDs."""
import argparse
import json
from pathlib import Path
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

HERE = Path(__file__).resolve().parent


class Retriever:
    def __init__(self, documents):
        if not documents or len({d["id"] for d in documents}) != len(documents):
            raise ValueError("Need a non-empty corpus with unique IDs")
        self.documents = documents
        # Learn the vocabulary and inverse document frequencies from the corpus.
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
        self.matrix = self.vectorizer.fit_transform(
            [d["title"] + " " + d["text"] for d in documents]
        )

    def search(self, query, k=3, minimum=.08):
        if not isinstance(query, str) or k < 1 or not 0 <= minimum <= 1:
            raise ValueError("Use a text query, k >= 1 and a threshold from 0 to 1")
        # Transform the query using the SAME vocabulary; never fit on the query.
        q = self.vectorizer.transform([query])
        scores = cosine_similarity(q, self.matrix).ravel()
        # Secondary key makes ties reproducible.
        order = sorted(range(len(scores)), key=lambda j: (-scores[j], self.documents[j]["id"]))
        return [
            {**self.documents[i], "score": round(float(scores[i]), 6)}
            for i in order[:k] if scores[i] > 0 and scores[i] >= minimum
        ]


def token_overlap(query, docs, k=3):
    tokens = set(re.findall(r"\w+", query.lower()))
    def score(d):
        return len(tokens & set(re.findall(r"\w+", (d["title"] + " " + d["text"]).lower())))
    return [d for d in sorted(docs, key=lambda d: (-score(d), d["id"]))[:k] if score(d)]


def evaluate(retriever):
    # A small manually authored demo benchmark. Not a general retrieval benchmark.
    examples = [
        ("How can I prevent data leakage when selecting hyperparameters?", "ml-split"),
        ("seven day seasonal naive demand forecast", "time-series"),
        ("cosine similarity TF IDF document vector", "retrieval"),
        ("harmonic mean precision recall", "classification"),
        ("what is abstention when evidence is weak", "uncertainty"),
        ("random seed reproducible preprocessing pipeline", "pipeline"),
        ("staging and committing in git", "git"),
        ("python unit test edge cases continuous integration", "testing"),
    ]
    reports = {}
    for name, search in [
        ("tfidf", lambda q: retriever.search(q, k=3)),
        ("word_overlap_baseline", lambda q: token_overlap(q, retriever.documents)),
    ]:
        ranks = []
        for query, correct in examples:
            ids = [d["id"] for d in search(query)]
            ranks.append(ids.index(correct) + 1 if correct in ids else 0)
        reports[name] = {
            "recall_at_3": round(sum(r > 0 for r in ranks) / len(ranks), 4),
            "mrr_at_3": round(sum(1/r if r else 0 for r in ranks) / len(ranks), 4),
            "top_1_accuracy": round(sum(r == 1 for r in ranks) / len(ranks), 4),
            "ranks": ranks,
        }
    return {
        "dataset": "8 original knowledge articles and 8 hand-authored queries",
        "queries": len(examples), "metrics": reports,
        "out_of_corpus_abstention": not retriever.search("quasar meteorite nebula"),
        "limitation": "Tiny demonstration; no statistically reliable production-quality claim.",
    }


def load_retriever():
    return Retriever(json.loads((HERE / "knowledge.json").read_text()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", help="Search the local knowledge base")
    parser.add_argument("--evaluate", action="store_true")
    parser.add_argument("--output", type=Path, default=Path("results.json"))
    args = parser.parse_args()
    engine = load_retriever()
    if args.evaluate:
        result = evaluate(engine)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    elif args.query:
        hits = engine.search(args.query)
        result = {"query": args.query, "status": "evidence_found" if hits else "insufficient_evidence",
                  "sources": hits}
    else:
        parser.error("provide a query or --evaluate")
    print(json.dumps(result, indent=2))
