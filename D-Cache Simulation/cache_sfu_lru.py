from collections import deque
from line import Line

class CacheSet:

    def __init__(self, associativity: int, alpha: int = 1):
        self.lines = [Line(8) for _ in range(associativity)]  # Initialize lines with 8‑byte block size
        self.lru_queue: deque[int] = deque(range(associativity))  # Track MRU (left) to LRU (right) order
        self.freq: dict[int, int] = {}  # Dictionary to store reference count (y) for each tag
        self.alpha = alpha  # Alpha parameter as used in RFCV formula

    def _rfcv(self, tag: int, is_read: bool) -> int:
        """Compute RFCV as (y+α)·R for reads and a constant 1 for writes"""
        return 1 if not is_read else self.freq.get(tag, 0) + self.alpha

    def _update_lru(self, idx: int) -> None:
        """Move *idx* to the MRU position (left)."""
        try:
            self.lru_queue.remove(idx)  # Remove if already in queue
        except ValueError:
            pass  # Index not in queue yet (cold start)
        self.lru_queue.appendleft(idx)  # Reinsert as most recently used

    def access(self, tag: int, is_read: bool) -> bool:
        """Return True on hit, False on miss; update state accordingly."""
        # Search for matching tag in valid lines
        for idx, line in enumerate(self.lines):
            if line.valid and line.tag == tag:
                self.freq[tag] = self.freq.get(tag, 0) + 1  # Increment reference count
                self._update_lru(idx)
                return True

        # Cache miss — call replacement logic
        self._replace(tag, is_read)
        return False

    def _replace(self, tag: int, is_read: bool) -> None:
        # Check for any invalid line first (cold miss)
        for idx, line in enumerate(self.lines):
            if not line.valid:
                line.valid, line.tag = True, tag
                self.freq[tag] = 1
                self._update_lru(idx)
                return

        # All lines are valid — apply second chance logic
        lru_idx = self.lru_queue.pop()       # Least Recently Used
        prev_idx = self.lru_queue[-1]        # Second Least Recently Used

        rfcv_lru = self._rfcv(self.lines[lru_idx].tag, is_read)
        rfcv_prev = self._rfcv(self.lines[prev_idx].tag, is_read)

        # If LRU has higher RFCV than the second LRU, give it a second chance
        if rfcv_lru > rfcv_prev:
            victim_idx = prev_idx
            self.freq[self.lines[lru_idx].tag] = 1  # Reset spared line’s RFCV
            self.lru_queue.remove(prev_idx)
            self._update_lru(lru_idx)  # Move spared line to MRU
        else:
            victim_idx = lru_idx  # Evict the LRU line

        # Replace the victim
        evicted_tag = self.lines[victim_idx].tag
        self.lines[victim_idx].tag = tag
        self.lines[victim_idx].valid = True
        self.freq[tag] = 1
        self.freq.pop(evicted_tag, None)  # Clean up evicted tag
        self._update_lru(victim_idx)


class Cache:
    """Set‑associative cache wrapper around CacheSets."""

    def __init__(self, num_sets: int, associativity: int, alpha: int = 1):
        self.sets = [CacheSet(associativity, alpha) for _ in range(num_sets)]  # Initialize all sets
        self.num_sets = num_sets
        self.hits = 0
        self.misses = 0

    def access(self, address: int, is_read: bool) -> None:
        set_index = (address >> 3) % self.num_sets  # Derive set index from address (8B block → 3 bits)
        tag = address >> (3 + self.num_sets.bit_length() - 1)  # Compute tag by shifting out block+index bits
        if self.sets[set_index].access(tag, is_read):
            self.hits += 1
        else:
            self.misses += 1

    def report(self) -> None:
        total = self.hits + self.misses
        hit_rate  = self.hits / total if total else 0.0
        miss_rate = self.misses / total if total else 0.0
        print(f"Hits: {self.hits}, Misses: {self.misses}, "
              f"Hit-rate: {hit_rate:.2%}, Miss-rate: {miss_rate:.2%}")
