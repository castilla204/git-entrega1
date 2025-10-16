from __future__ import annotations

from sklearn.feature_extraction.text import TfidfVectorizer


class TfidfEmbedder:
    """Offline TF-IDF embedder — no GPU or external API required."""

    def __init__(self) -> None:
        self._vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2),
            max_features=8192,
        )
        self._fitted = False

    def fit(self, texts: list[str]) -> None:
        if not texts:
            raise ValueError("Cannot fit embedder on empty corpus")
        self._vectorizer.fit(texts)
        self._fitted = True

    def transform(self, texts: list[str]):
        if not self._fitted:
            raise RuntimeError("Embedder must be fitted before transform")
        return self._vectorizer.transform(texts)

    def fit_transform(self, texts: list[str]):
        matrix = self._vectorizer.transform(texts) if self._fitted else None
        if matrix is None:
            matrix = self._vectorizer.fit_transform(texts)
            self._fitted = True
        return matrix
