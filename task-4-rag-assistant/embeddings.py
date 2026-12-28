from sklearn.feature_extraction.text import TfidfVectorizer


class EmbeddingModel:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
        )

    def fit(self, texts):
        self.matrix = self.vectorizer.fit_transform(texts)
        return self

    def transform(self, texts):
        return self.vectorizer.transform(texts)
