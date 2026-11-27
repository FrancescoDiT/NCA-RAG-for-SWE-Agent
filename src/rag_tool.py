#!/usr/bin/env python3
"""Typer-based RAG documentation retrieval CLI optimized for LLM/SWE-agent usage."""

import json
import sys
from collections import Counter
from pathlib import Path
from typing import List, Optional, Tuple

import typer

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from chunk_store import ChunkStore
from chunking import Chunk, MarkdownHeaderChunker
from constants import DEFAULT_CHUNKS_FILENAME, DOCUMENTS
from retrieval import BM25Strategy, RetrieverStrategy

app = typer.Typer(
    name="rag_tool",
    help=(
        "Retrieve relevant sections from indexed CLI documentation "
        "(Semgrep CLI, Ruff linter, Ruff formatter) using BM25.\n\n"
        "Examples:\n"
        "  rag_tool --list-tags\n"
        '  rag_tool "sarif output format" --tags semgrep\n'
        '  rag_tool "select and ignore rules" --tags ruff,check --top-k 5\n'
        '  rag_tool "line length" -t ruff -t format'
    ),
    add_completion=False,
    pretty_exceptions_enable=False,
    rich_markup_mode=None,
)


def _load_chunks() -> List[Chunk]:
    """Load persisted chunks from disk, building them on-the-fly if missing."""
    chunk_store = ChunkStore()
    try:
        return chunk_store.load(DEFAULT_CHUNKS_FILENAME)
    except FileNotFoundError:
        chunks = MarkdownHeaderChunker().chunk(DOCUMENTS)
        chunk_store.store(chunks, DEFAULT_CHUNKS_FILENAME)
        return chunks


def _parse_tags(raw_tags: Optional[List[str]]) -> List[str]:
    """Normalize comma-separated or repeated tag arguments into unique lowercase tags."""
    if not raw_tags:
        return []

    parsed: List[str] = []
    seen = set()
    for item in raw_tags:
        for part in item.split(","):
            normalized = part.strip().lower()
            if normalized and normalized not in seen:
                seen.add(normalized)
                parsed.append(normalized)
    return parsed


def _summarize_tags(chunks: List[Chunk]) -> Tuple[List[str], Counter]:
    """Return sorted individual tags and a Counter of tag groups across chunks."""
    individual_tags = sorted({tag.lower() for chunk in chunks for tag in chunk.tags})
    group_counts = Counter(tuple(tag.lower() for tag in chunk.tags) for chunk in chunks)
    return individual_tags, group_counts


def _format_text_results(query: str, tags: List[str], results: List[Chunk]) -> str:
    """Format retrieved chunks as clearly delimited plain text for LLM consumption."""
    tags_label = ", ".join(tags) if tags else "all"
    total = len(results)
    lines = [
        f'Query: "{query}"',
        f"Tags: {tags_label}",
        f"Returned: {total} chunk(s)",
    ]

    for idx, chunk in enumerate(results, start=1):
        chunk_tags = ", ".join(chunk.tags)
        lines.append("")
        lines.append(
            f"=== [{idx}/{total}] chunk_id={chunk.chunk_id} | doc_id={chunk.doc_id} | tags={chunk_tags} ==="
        )
        lines.append(chunk.text)

    return "\n".join(lines)


def _format_json_results(
    query: str, tags: List[str], top_k: int, results: List[Chunk]
) -> str:
    """Serialize retrieved chunks and query metadata as formatted JSON."""
    payload = {
        "query": query,
        "tags": tags,
        "top_k": top_k,
        "count": len(results),
        "results": [
            {
                "rank": idx,
                "chunk_id": chunk.chunk_id,
                "doc_id": chunk.doc_id,
                "tags": chunk.tags,
                "text": chunk.text,
            }
            for idx, chunk in enumerate(results, start=1)
        ],
    }
    return json.dumps(payload, indent=2, ensure_ascii=False)


@app.command()
def main(
    query: Optional[str] = typer.Argument(
        None,
        help="Search query for BM25 documentation retrieval.",
    ),
    query_opt: Optional[str] = typer.Option(
        None,
        "--query",
        "-q",
        help="Optional named flag alternative for passing the search query.",
    ),
    tags: Optional[List[str]] = typer.Option(
        None,
        "--tags",
        "-t",
        help=(
            "Filter chunks by tags (all given tags must match). "
            "Supports comma-separated values (--tags ruff,check) or repeated flags (-t ruff -t check). "
            "Omit to search all indexed documentation."
        ),
    ),
    top_k: int = typer.Option(
        3,
        "--top-k",
        "-k",
        min=1,
        max=20,
        help="Number of top matching chunks to return.",
    ),
    list_tags: bool = typer.Option(
        False,
        "--list-tags",
        help="List all available tags and tag groups in the index, then exit.",
    ),
    json_output: bool = typer.Option(
        False,
        "--json",
        help="Output results in JSON format.",
    ),
) -> None:
    """Search indexed Semgrep and Ruff documentation chunks using BM25."""
    all_chunks = _load_chunks()

    if list_tags:
        individual_tags, group_counts = _summarize_tags(all_chunks)
        if json_output:
            typer.echo(
                json.dumps(
                    {
                        "available_tags": individual_tags,
                        "tag_groups": [
                            {"tags": list(group), "chunks": count}
                            for group, count in sorted(group_counts.items())
                        ],
                    },
                    indent=2,
                )
            )
        else:
            typer.echo(f"Available tags: {', '.join(individual_tags)}")
            typer.echo("Available tag groups:")
            for group, count in sorted(group_counts.items()):
                typer.echo(f"  - {', '.join(group)} ({count} chunks)")
        raise typer.Exit(code=0)

    if query is not None and query_opt is not None:
        typer.echo(
            "Error: Pass the search query either positionally or with --query/-q, not both.",
            err=True,
        )
        raise typer.Exit(code=2)

    effective_query = (query if query is not None else query_opt or "").strip()
    if not effective_query:
        typer.echo(
            "Error: A non-empty search query is required (unless --list-tags is used). "
            "Run `rag_tool --help` for usage.",
            err=True,
        )
        raise typer.Exit(code=2)

    parsed_tags = _parse_tags(tags)

    if parsed_tags:
        filtered_chunks = [
            chunk
            for chunk in all_chunks
            if all(tag in {t.lower() for t in chunk.tags} for tag in parsed_tags)
        ]
    else:
        filtered_chunks = all_chunks

    if not filtered_chunks:
        individual_tags, group_counts = _summarize_tags(all_chunks)
        groups_str = "; ".join(", ".join(group) for group in sorted(group_counts))
        typer.echo(
            f"No chunks found matching all tags: {', '.join(parsed_tags)}.\n"
            f"Available tags: {', '.join(individual_tags)}\n"
            f"Valid tag groups: {groups_str}",
            err=True,
        )
        raise typer.Exit(code=1)

    retriever: RetrieverStrategy = BM25Strategy(filtered_chunks)
    relevant_chunks: List[Chunk] = retriever.retrieve(
        effective_query, top_k=min(top_k, len(filtered_chunks))
    )

    if json_output:
        typer.echo(
            _format_json_results(effective_query, parsed_tags, top_k, relevant_chunks)
        )
    else:
        typer.echo(_format_text_results(effective_query, parsed_tags, relevant_chunks))


if __name__ == "__main__":
    app()
