from chunk_store import ChunkStore
from chunking import MarkdownHeaderChunker, Chunk
from typing import List

from constants import DEFAULT_CHUNKS_FILENAME, DOCUMENTS

def main():

    if not DEFAULT_CHUNKS_FILENAME.exists():
        chunker = MarkdownHeaderChunker()
        chunk_store = ChunkStore()

        chunk_list: List[Chunk] = chunker.chunk(DOCUMENTS)

        chunk_store.store(chunk_list, DEFAULT_CHUNKS_FILENAME)


if __name__ == '__main__':
    main()


    # doc_id=doc_id,
    # tags=tags,
    # text=sec_text