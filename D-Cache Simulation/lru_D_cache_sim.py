import argparse  # Module for parsing command-line arguments
from cache_lru import Cache  # Import the LRU cache implementation

# Function to parse the memory trace file
def parse_trace(trace_file):
    accesses = []  # List to store parsed memory accesses
    with open(trace_file, 'r') as f:  # Open the trace file
        for line in f:
            if line.strip():  # Skip empty lines
                op, addr = line.strip().split()  # Split operation and address
                address = int(addr, 16)  # Convert hex address string to integer
                is_read = (op == 'R')  # Determine if the operation is a read
                accesses.append((address, is_read))  # Append tuple to access list
    return accesses  # Return all parsed memory accesses

# Main function to run the cache simulation
def main():
    parser = argparse.ArgumentParser(description="SF-LRU Cache Simulator")  # Create argument parser
    parser.add_argument('--trace', type=str, required=True, help='Path to memory trace file')  # Trace file argument
    parser.add_argument('--sets', type=int, default=64, help='Number of cache sets')  # Number of sets
    parser.add_argument('--ways', type=int, default=4, help='Associativity (ways per set)')  # Associativity
    args = parser.parse_args()  # Parse command-line arguments

    cache = Cache(num_sets=args.sets, associativity=args.ways)  # Initialize cache with given configuration
    accesses = parse_trace(args.trace)  # Load trace data

    # Simulate each memory access
    for address, is_read in accesses:
        cache.access(address, is_read)  # Perform cache access

    cache.report()  # Output cache statistics

# Entry point for the script
if __name__ == '__main__':
    main()
