from chunk_store import ChunkStore
from chunking import MarkdownHeaderChunker, Chunk
from typing import Optional, List, Dict, Any

from constants import SEMGREP_CLIDOCS_FILE, RUFF_LINTER_FILE, RUFF_FORMATTER_FILE, DEFAULT_CHUNKS_FILENAME, DOCUMENTS

if __name__ == '__main__':
    chunker = MarkdownHeaderChunker()
    chunk_store = ChunkStore()

    chunk_list: List[Chunk] = chunker.chunk(DOCUMENTS)

    chunk_store.store(chunk_list, DEFAULT_CHUNKS_FILENAME)

    # doc_id=doc_id,
    # tags=tags,
    # text=sec_text