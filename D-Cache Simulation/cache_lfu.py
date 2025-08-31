# cache.py with basic LFU replacement policy and 8-byte block size

from collections import defaultdict
from line import Line

class CacheSet:
    def __init__(self, associativity):
        # Initialize cache lines with 8-byte block size
        self.lines = [Line(8) for _ in range(associativity)]
        # Dictionary to track access frequency per tag
        self.freq = defaultdict(int)

    def access(self, tag, is_read):
        # Check if the tag exists in any valid cache line (i.e., cache hit)
        for line in self.lines:
            if line.valid and line.tag == tag:
                self.freq[tag] += 1  # Increment frequency counter
                return True
        # On miss, perform replacement
        self.replace(tag)
        return False

    def replace(self, tag):
        # Check for any invalid (empty) line for cold-start fill
        for line in self.lines:
            if not line.valid:
                line.valid = True
                line.tag = tag
                self.freq[tag] = 1  # Initialize frequency
                return

        # If all lines are valid, evict the least frequently used line
        min_freq = float('inf')
        lfu_index = -1
        for i, line in enumerate(self.lines):
            line_freq = self.freq.get(line.tag, 0)
            if line_freq < min_freq:
                min_freq = line_freq
                lfu_index = i

        # Replace LFU line with new tag
        evicted_tag = self.lines[lfu_index].tag
        self.lines[lfu_index].tag = tag
        self.lines[lfu_index].valid = True
        self.freq[tag] = 1  # Reset frequency for new tag
        self.freq.pop(evicted_tag, None)  # Remove evicted tag from frequency map


class Cache:
    def __init__(self, num_sets, associativity):
        # Initialize all cache sets
        self.sets = [CacheSet(associativity) for _ in range(num_sets)]
        self.num_sets = num_sets
        self.associativity = associativity
        self.hits = 0
        self.misses = 0

    def access(self, address, is_read):
        # Determine set index from address (using 3-bit block offset for 8B blocks)
        set_index = (address >> 3) % self.num_sets
        # Determine tag by shifting out set index and block offset
        tag = address >> (3 + self.num_sets.bit_length() - 1)
        # Access the cache set and update hit/miss counters
        if self.sets[set_index].access(tag, is_read):
            self.hits += 1
        else:
            self.misses += 1

    def report(self):
        # Report total hits, misses, and computed rates
        total = self.hits + self.misses
        hit_rate = self.hits / total if total else 0
        miss_rate = self.misses / total if total else 0  # or 1 - hit_rate
        print(f"Hits: {self.hits}, Misses: {self.misses}, "
              f"Hit Rate: {hit_rate:.2%}, Miss Rate: {miss_rate:.2%}")
