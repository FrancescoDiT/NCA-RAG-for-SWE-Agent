
import re
from abc import ABC, abstractmethod
from dataclasses import dataclass

from typing import Optional, List, Union, Dict, Any

@dataclass
class Chunk:
    """Represents a discrete semantic chunk of a rule document."""
    chunk_id: str
    doc_id: str
    company: str
    title: str
    language: str
    text: str


class ChunkingStrategy(ABC):
    """Abstract base class defining the contract for document chunking strategies."""

    def __init__(self, documents: Optional[List[Dict[str, Any]]] = None):
        """
        Initialize the chunking strategy.

        Args:
            documents: Optional list of documents to chunk upon initialization.
        """
        self.documents = documents

    @abstractmethod
    def chunk(self, documents: Union[List[Dict[str, Any]], Dict[str, Any]]) -> List[Chunk]:
        """
        Split document(s) into a flat list of Chunk objects.

        Args:
            documents: A single document dict or a list of document dicts.

        Returns:
            A flat list of Chunk instances.
        """


class RegexChunker(ChunkingStrategy):
    """Chunks documents using a regular expression delimiter."""

    def __init__(self, documents: Optional[List[Dict[str, Any]]] = None, regex: str = r"\n(?=#{2,3}\s)"):
        """
        Initialize the regex-based chunker.

        Args:
            documents: Optional list of documents to chunk.
            regex: Regular expression pattern used to split document text.
        """
        super().__init__(documents)
        self.regex = re.compile(regex)

    def chunk(self, documents: Union[List[Dict[str, Any]], Dict[str, Any]]) -> List[Chunk]:
        """
        Split document(s) into semantic chunks based on the compiled regex pattern.
        Supports both a single document dict and a list of document dicts.

        Args:
            documents: A single document dict or a list of document dicts.

        Returns:
            A flat list of Chunk instances with unique chunk IDs.
        """
        if isinstance(documents, dict):
            doc_list = [documents]
        else:
            doc_list = documents

        chunks: List[Chunk] = []

        for doc in doc_list:
            doc_id = doc["doc_id"]
            company = doc["company"]
            title = doc["title"]
            language = doc["language"]
            raw_text = doc["text"]

            sections = self.regex.split(raw_text)

            for idx, sec in enumerate(sections):
                sec_text = sec.strip()
                if not sec_text:
                    continue
                # Unique chunk ID combining document ID and section index
                chunks.append(Chunk(
                    chunk_id=f"{doc_id}_{idx}",
                    doc_id=doc_id,
                    company=company,
                    title=title,
                    language=language,
                    text=sec_text
                ))

        return chunks


class MarkdownHeaderChunker(RegexChunker):
    """Specialized chunker that splits Markdown documents by section headings (## and ###)."""

    def __init__(self, documents: Optional[List[Dict[str, Any]]] = None):
        """
        Initialize the Markdown header chunker.

        Args:
            documents: Optional list of documents to chunk.
        """
        super().__init__(documents, r'\n(?=#{2,3}\s)')

    def chunk(self, documents: Union[List[Dict[str, Any]], Dict[str, Any]]) -> List[Chunk]:
        """
        Chunk Markdown text by heading sections.

        Args:
            documents: A single document dict or a list of document dicts.

        Returns:
            A flat list of Chunk instances.
        """
        return super().chunk(documents)
