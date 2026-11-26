import sys
from typing import List

from chunk_store import ChunkStore
from chunking import Chunk
from constants import DEFAULT_CHUNKS_FILENAME
from retrieval import RetrieverStrategy, BM25Strategy


def print_usage():
    print("Usage: python main.py <tags> <query>")
    print('Example: python main.py "tag1,tag2,tag3" "my search query"')


def main():
    if len(sys.argv) != 3:
        print_usage()
        sys.exit(1)

    tags = sys.argv[1].split(",")
    query = sys.argv[2]

    #Retrieve all the chunks
    chunk_store = ChunkStore()
    all_chunks: List[Chunk] = chunk_store.load(DEFAULT_CHUNKS_FILENAME)

    #Filter on tags
    tag_filtered_chunks = [
        chunk for chunk in all_chunks
        if all(tag in chunk.tags for tag in tags)
    ]

    if not tag_filtered_chunks:
        print("No chunks found with the specified tags.")
        sys.exit(1)

    #Retrieve relevant chunks
    retriever: RetrieverStrategy = BM25Strategy(tag_filtered_chunks)
    relevant_chunks: List[Chunk] = retriever.retrieve(query, top_k=3)

    #Print chunks
    for chunk in relevant_chunks:
        print(chunk.text)


if __name__ == "__main__":
    main()
