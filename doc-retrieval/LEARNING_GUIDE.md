# DocRetrieval — interview and code walkthrough

## 1. Main idea
Turn text into numeric vectors, compare a query with document vectors, and show the original passages. When no match exceeds the heuristic threshold, return insufficient evidence.

## 2. Code map
- knowledge.json: list of document dictionaries containing IDs, titles and text. JSON data model.
- Retriever.__init__: validates unique IDs, creates a vectorizer and fits it on the corpus. Class, constructor, set comprehension, external library.
- search: transforms query with the existing vocabulary, computes similarities, sorts candidate indices and filters by threshold. Method, lambda, sorting, list comprehension, unpacking dictionaries.
- token_overlap: compares sets of lowercase tokens, serving as a simple baseline. Regular expressions, sets and intersection.
- evaluate: loops over queries with one known relevant document; calculates hit rate and reciprocal rank.
- api.py: FastAPI routes and Pydantic validates request data. Lifespan initializes the corpus once.
- demo.html: browser form sends a JSON POST via fetch; results populate safe textContent elements.

## 3. NLP concepts
TF-IDF = term frequency × inverse document frequency (implementation applies smoothing/normalization). Important terms that are rare across documents receive higher weights. Bigrams capture two-word expressions.
Cosine similarity = (q · d)/(||q|| ||d||). With nonnegative TF-IDF vectors it lies between 0 and 1. It is similarity, not calibrated confidence.
Recall@3 for one relevant document is 1 if it appears in top three, otherwise 0. Reciprocal rank is 1/rank. MRR is the mean reciprocal rank across queries.

## 4. Interview
- Why transform the query but not fit it? Query vector coordinates must match the existing corpus vocabulary.
- What if the user asks a paraphrase with different vocabulary? Lexical retrieval may miss it; embeddings can help.
- Is this RAG? No. It is the retrieval/evidence layer; no generative model is invoked.
- Why abstain? Returning nothing is preferable to fabricated evidence when similarity is weak.

## 5. Practice
Add 30 new difficult questions with manually identified relevant IDs, freeze the questions before tuning, compare baseline versus TF-IDF, and test a hybrid semantic retriever later.
