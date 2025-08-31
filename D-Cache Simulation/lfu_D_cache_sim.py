import argparse  # For parsing command-line arguments
from cache_lfu import Cache  # Import the LFU cache implementation

# Function to parse a memory trace file into a list of (address, is_read) tuples
def parse_trace(trace_file):
    accesses = []
    with open(trace_file, 'r') as f:
        for line in f:
            if line.strip():  # Skip empty lines
                op, addr = line.strip().split()  # Split operation and address
                address = int(addr, 16)  # Convert hex address to integer
                is_read = (op == 'R')  # Determine if the operation is a read
                accesses.append((address, is_read))  # Append to access list
    return accesses  # Return parsed memory accesses

# Main simulation function
def main():
    parser = argparse.ArgumentParser(description="SF-LRU Cache Simulator")
    parser.add_argument('--trace', type=str, required=True, help='Path to memory trace file')
    parser.add_argument('--sets', type=int, default=64, help='Number of cache sets')
    parser.add_argument('--ways', type=int, default=4, help='Associativity (ways per set)')
    args = parser.parse_args()  # Parse command-line arguments

    # Initialize cache with specified configuration
    cache = Cache(num_sets=args.sets, associativity=args.ways)

    # Load memory accesses from the trace file
    accesses = parse_trace(args.trace)

    # Simulate each memory access
    for address, is_read in accesses:
        cache.access(address, is_read)

    # Print simulation results
    cache.report()

# Entry point for script execution
if __name__ == '__main__':
    main()
