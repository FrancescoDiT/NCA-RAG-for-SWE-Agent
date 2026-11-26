"""Document chunking, storage, and retrieval components for railway passenger rights."""

import re
from abc import ABC, abstractmethod
from typing import Optional, List, Any

from rank_bm25 import BM25Okapi

from chunking import Chunk


class RetrieverStrategy(ABC):
    """Abstract base class for chunk retrieval strategies."""

    def __init__(self, chunks: List[Chunk]):
        """
        Initialize the retrieval strategy with document chunks.

        Args:
            chunks: The corpus of Chunk objects to index and search over.
        """
        self.chunks = chunks

    @staticmethod
    @abstractmethod
    def _tokenize(text: str) -> List[str]:
        """
        Tokenize input text into a list of word tokens.

        Args:
            text: Raw input string.

        Returns:
            List of normalized string tokens.
        """

    @abstractmethod
    def _fit(self) -> Any:
        """
        Build and cache mathematical index structures (vocabulary, frequencies, index models).
        """

    @abstractmethod
    def retrieve(self, query: str, top_k: int = 3) -> List[Chunk]:
        """
        Score and retrieve the top-k most relevant chunks for a given query.

        Args:
            query: The search query string.
            top_k: Number of highest-ranking chunks to return.

        Returns:
            List of the top-k matching Chunk instances.
        """


class BM25Strategy(RetrieverStrategy):
    """Lexical retrieval strategy implementing the BM25 algorithm via rank-bm25."""

    def __init__(self, chunks: List[Chunk]):
        """
        Initialize and fit the BM25 index once for the given chunk corpus.

        Args:
            chunks: List of Chunk objects to index.
        """
        super().__init__(chunks)
        self._bm25_index: Optional[BM25Okapi] = None
        self._fit()

    @staticmethod
    def _tokenize(text: str) -> List[str]:
        """
        Tokenize and lower-case text into alphanumeric words.

        Args:
            text: Raw input string.

        Returns:
            List of lower-case tokens.
        """
        return re.findall(r"\w+", text.lower())

    def _fit(self) -> BM25Okapi:
        """
        Build the BM25 index over the chunk corpus once and cache it in memory.

        Returns:
            The fitted BM25Okapi index instance.
        """
        if self._bm25_index is None:
            tokenized_corpus = [self._tokenize(chunk.text) for chunk in self.chunks]
            self._bm25_index = BM25Okapi(tokenized_corpus)
        assert self._bm25_index is not None
        return self._bm25_index

    def retrieve(self, query: str, top_k: int = 3) -> List[Chunk]:
        """
        Tokenize the query and retrieve top-k chunks using the pre-computed BM25 index.

        Args:
            query: The search query string.
            top_k: Number of highest-scoring chunks to return.

        Returns:
            List of top-k Chunk objects ranked by BM25 relevance.
        """
        if self._bm25_index is None:
            self._fit()

        query_tokens = self._tokenize(query)
        if not query_tokens:
            return self.chunks[:top_k]

        assert self._bm25_index is not None
        return self._bm25_index.get_top_n(query_tokens, self.chunks, n=top_k)
