import argparse  # Module for parsing command-line arguments
from cache_sfu_lru import Cache  # Import the SF-LRU cache implementation

# Function to read and parse the memory access trace file
def parse_trace(trace_file):
    accesses = []  # List to store parsed memory accesses
    with open(trace_file, 'r') as f:
        for line in f:
            if line.strip():  # Skip empty lines
                op, addr = line.strip().split()  # Split line into operation and address
                address = int(addr, 16)  # Convert hex string to integer
                is_read = (op == 'R')  # Determine if operation is a read
                accesses.append((address, is_read))  # Append tuple to list
    return accesses  # Return the list of accesses

# Main simulation logic
def main():
    # Define and parse command-line arguments
    parser = argparse.ArgumentParser(description="SF-LRU Cache Simulator")
    parser.add_argument('--trace', type=str, required=True, help='Path to memory trace file')  # Input trace file
    parser.add_argument('--sets', type=int, default=64, help='Number of cache sets')  # Cache set count
    parser.add_argument('--ways', type=int, default=4, help='Associativity (ways per set)')  # Associativity
    args = parser.parse_args()  # Parse the arguments

    # Initialize SF-LRU cache with provided configuration
    cache = Cache(num_sets=args.sets, associativity=args.ways)

    # Load trace file data
    accesses = parse_trace(args.trace)

    # Perform cache accesses for each address in the trace
    for address, is_read in accesses:
        cache.access(address, is_read)

    # Print cache performance report
    cache.report()

# Run the simulation only if script is executed directly
if __name__ == '__main__':
    main()
