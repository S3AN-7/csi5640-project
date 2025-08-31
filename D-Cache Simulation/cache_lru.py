# Restored cache.py with basic LRU replacement policy and 8-byte block size

from collections import deque  # Used to maintain LRU ordering
from line import Line  # Line represents a single cache block

class CacheSet:
    def __init__(self, associativity):
        # Initialize each cache line with 8-byte block size
        self.lines = [Line(8) for _ in range(associativity)]
        # deque to track least recently used ordering: left = LRU, right = MRU
        self.lru_queue = deque()

    def access(self, tag, is_read):
        # Check for a cache hit
        for i, line in enumerate(self.lines):
            if line.valid and line.tag == tag:
                self._update_lru(i)  # Move accessed line to MRU
                return True

        # If no hit, it's a miss — replace a block
        self.replace(tag)
        return False

    def replace(self, tag):
        # Try to fill an invalid (empty) line first
        for i, line in enumerate(self.lines):
            if not line.valid:
                self.lines[i].valid = True
                self.lines[i].tag = tag
                self._update_lru(i)
                return

        # All lines are valid — evict the least recently used line
        evict_index = self.lru_queue.popleft()  # Remove LRU index
        self.lines[evict_index].tag = tag
        self.lines[evict_index].valid = True
        self._update_lru(evict_index)

    def _update_lru(self, index):
        # Remove if already in queue to avoid duplicates
        if index in self.lru_queue:
            self.lru_queue.remove(index)
        # Add to the right (MRU position)
        self.lru_queue.append(index)


class Cache:
    def __init__(self, num_sets, associativity):
        # Initialize each cache set
        self.sets = [CacheSet(associativity) for _ in range(num_sets)]
        self.num_sets = num_sets
        self.associativity = associativity
        self.hits = 0
        self.misses = 0

    def access(self, address, is_read):
        # Calculate set index: shift out block offset bits (3 for 8-byte block), then mod by number of sets
        set_index = (address >> 3) % self.num_sets
        # Calculate tag: shift out block offset and set index bits
        tag = address >> (3 + self.num_sets.bit_length() - 1)

        # Access the set and update hit/miss counters
        if self.sets[set_index].access(tag, is_read):
            self.hits += 1
        else:
            self.misses += 1

    def report(self):
        # Print performance summary
        total = self.hits + self.misses
        hit_rate  = self.hits  / total if total else 0
        miss_rate = self.misses / total if total else 0  # Alternatively, miss_rate = 1 - hit_rate
        print(f"Hits: {self.hits}, Misses: {self.misses}, "
              f"Hit Rate: {hit_rate:.2%}, Miss Rate: {miss_rate:.2%}")
