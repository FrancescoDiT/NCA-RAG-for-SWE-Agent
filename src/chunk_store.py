import pickle
import threading
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Optional, List, Union

from chunking import Chunk
from constants import DEFAULT_CHUNKS_FILENAME


class ChunkStore:
    """
    Thread-safe Singleton responsible for persisting and loading chunks to and from disk.
    Maintains an in-memory cache to eliminate redundant disk reads within the same process.
    """
    _instance: Optional["ChunkStore"] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls, *args, **kwargs) -> "ChunkStore":
        """Ensure a single thread-safe instance of ChunkStore exists."""
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    instance = super().__new__(cls)
                    instance._initialized = False
                    cls._instance = instance
        assert cls._instance is not None
        return cls._instance

    def __init__(self, filename: str = DEFAULT_CHUNKS_FILENAME):
        """
        Initialize the ChunkStore singleton instance once.

        Args:
            filename: Target filename for storing serialized chunks.
        """
        if getattr(self, "_initialized", False):
            return

        self.filename = filename
        self._chunks_cache: Optional[List[Chunk]] = None
        self._cache_lock = threading.Lock()
        self._initialized = True

    def store(self, chunks: List[Chunk], cache_dir: Union[str, Path]) -> Path:
        """
        Serialize and persist a list of chunks into cache_dir (called during setup()).

        Args:
            chunks: Flat list of Chunk objects to serialize.
            cache_dir: Directory where the chunk file will be written.

        Returns:
            The Path to the written file.
        """
        target_dir = Path(cache_dir)
        target_dir.mkdir(parents=True, exist_ok=True)
        target_file = target_dir / self.filename

        # Convert chunks to dictionaries for portability and pickle compatibility
        serialized_data = [asdict(c) if is_dataclass(c) else c for c in chunks]

        with open(target_file, "wb") as f:
            pickle.dump(serialized_data, f, protocol=pickle.HIGHEST_PROTOCOL)

        with self._cache_lock:
            self._chunks_cache = list(chunks)

        return target_file

    def load(self, cache_dir: Union[str, Path], force_reload: bool = False) -> List[Chunk]:
        """
        Load persisted chunks from disk (called during solve()).
        Returns in-memory cached chunks if already loaded in the active process.

        Args:
            cache_dir: Directory where chunks.pkl is stored.
            force_reload: If True, forces re-reading the file from disk.

        Returns:
            The list of deserialized Chunk instances.

        Raises:
            FileNotFoundError: If the chunk file does not exist in cache_dir.
        """
        with self._cache_lock:
            if self._chunks_cache is not None and not force_reload:
                return self._chunks_cache

            target_file = Path(cache_dir) / self.filename
            if not target_file.is_file():
                raise FileNotFoundError(
                    f"Chunk file not found at {target_file}. "
                    "Ensure that setup(tools) completed successfully before loading."
                )

            with open(target_file, "rb") as f:
                data = pickle.load(f)

            # Reconstruct Chunk dataclass instances
            chunks = [Chunk(**item) if isinstance(item, dict) else item for item in data]
            self._chunks_cache = chunks
            assert self._chunks_cache is not None
            return self._chunks_cache

    def clear_memory_cache(self) -> None:
        """Clear the in-memory cache of chunks for the current singleton instance."""
        with self._cache_lock:
            self._chunks_cache = None