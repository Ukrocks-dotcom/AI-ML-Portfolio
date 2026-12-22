import unittest
from main import evaluate, load_retriever, Retriever


class RetrieverTests(unittest.TestCase):
    def setUp(self):
        self.engine = load_retriever()

    def test_relevant_document_has_source(self):
        hits = self.engine.search("confusion matrix precision recall")
        self.assertEqual(hits[0]["id"], "classification")
        self.assertTrue(0 < hits[0]["score"] <= 1)

    def test_unknown_query_abstains(self):
        self.assertEqual(self.engine.search("quasar meteorite nebula"), [])
        self.assertEqual(self.engine.search(""), [])

    def test_evaluation(self):
        report = evaluate(self.engine)
        self.assertEqual(report["queries"], 8)
        self.assertTrue(report["out_of_corpus_abstention"])
        self.assertGreaterEqual(report["metrics"]["tfidf"]["recall_at_3"], .75)

    def test_invalid_corpus_and_k(self):
        with self.assertRaises(ValueError):
            Retriever([])
        with self.assertRaises(ValueError):
            self.engine.search("git", k=0)


if __name__ == "__main__":
    unittest.main()
