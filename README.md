# SF-LRU Cache Replacement Algorithm Simulation

This project replicates the "SF-LRU Cache Replacement Algorithm" experiment conducted by Alghazo et al. in 2004. It provides a trace-driven simulation framework to compare the SF-LRU cache replacement policy against traditional LRU (Least Recently Used) and LFU (Least Frequently Used) policies for both Instruction (I-cache) and Data (D-cache) caches. The simulations use memory access traces generated from the MiBench benchmark suite.

## Prerequisites

This project assumes a Unix-based environment with the following tools installed:

- **Python 3**: For running the cache simulation scripts.
- **Valgrind**: For generating memory access traces.
- **Git**: For cloning the MiBench benchmark suite.
- **Make**: For compiling MiBench applications.

Ensure the simulator scripts (`sf_lru`, `lru`, `lfu`) and the formatted trace files (`basicmath_small_trace.txt`, `bitcount_final_trace.txt`) are located in the appropriate simulation directories and are executable.

## Installation

1. **Install Valgrind** (required for trace generation):
   ```bash
   sudo apt install valgrind
   ```

2. **Clone the MiBench benchmark suite**:
   ```bash
   git clone https://github.com/pulp-platform/mibench.git
   ```

## I-Cache Simulation Setup

### Step 1: Generate Memory Access Trace for I-Cache

1. Navigate to the `basicmath_small` application directory:
   ```bash
   cd ~/mibench-embedded/automotive/basicmath
   ```

2. Compile the application:
   ```bash
   make
   ```

3. Run the application with Valgrind’s Lackey tool to generate a memory access trace:
   ```bash
   valgrind --tool=lackey --trace-mem=yes --log-file=trace.out ./basicmath_small > /dev/null
   ```

4. Extract instruction fetches and format as read traces:
   ```bash
   grep "^I" trace.out | awk -F '[ ,]+' '{print "R 0x"$2}' > basicmath_small_trace.txt
   ```

### Step 2: Run I-Cache Simulations

1. Navigate to the I-cache simulator directory:
   ```bash
   cd ~/Trace Driven Cache Simulator/I-Cache Simulation
   ```

2. Run the SF-LRU cache simulation:
   ```bash
   python3 sf_lru_I_cache_sim.py --trace basicmath_small_trace.txt --sets 16 --ways 4
   ```

3. Run the LRU cache simulation:
   ```bash
   python3 lru_I_cache_sim.py --trace basicmath_small_trace.txt --sets 16 --ways 4
   ```

4. Run the LFU cache simulation:
   ```bash
   python3 lfu_I_cache_sim.py --trace basicmath_small_trace.txt --sets 16 --ways 4
   ```

## D-Cache Simulation Setup

### Step 3: Generate Memory Access Trace for D-Cache

1. Navigate to the `bitcount` application directory:
   ```bash
   cd ~/mibench-embedded/automotive/bitcount
   ```

2. Compile the application:
   ```bash
   make
   ```

3. Run the application with Valgrind’s Lackey tool to generate a memory access trace:
   ```bash
   valgrind --tool=lackey --trace-mem=yes --log-file=trace.out ./bitcnt > /dev/null
   ```

4. Extract Load and Store operations and convert to Read/Write format:
   ```bash
   grep -E " L | S " trace.out | awk '{op = ($1 == "L") ? "R" : "W"; print op " " $2}' > bitcount_trace.txt
   ```

5. Reformat addresses to hexadecimal format:
   ```bash
   awk -F '[ ,]+' '{print $1 " 0x"$2}' bitcount_trace.txt > bitcount_final_trace.txt
   ```

### Step 4: Run D-Cache Simulations

1. Navigate to the D-cache simulator directory:
   ```bash
   cd ~/Trace Driven Cache Simulator/D-Cache Simulation
   ```

2. Run the SF-LRU cache simulation:
   ```bash
   python3 sf_lru_D_cache_sim.py --trace bitcount_final_trace.txt --sets 64 --ways 4
   ```

3. Run the LRU cache simulation:
   ```bash
   python3 lru_D_cache_sim.py --trace bitcount_final_trace.txt --sets 64 --ways 4
   ```

4. Run the LFU cache simulation:
   ```bash
   python3 lfu_D_cache_sim.py --trace bitcount_final_trace.txt --sets 64 --ways 4
   ```

## Project Structure

```
Trace-Driven-Cache-Simulator/
├── I-Cache-Simulation/
│   ├── basicmath_small_trace.txt
│   ├── cache_lfu.py
│   ├── cache_lru.py
│   ├── cache_sf_lru.py
│   ├── lfu_I_cache_sim.py
│   ├── lru_I_cache_sim.py
│   ├── sf_lru_I_cache_sim.py
│   ├── line.py
│   ├── memory.py
│   ├── util.py
├── D-Cache-Simulation/
│   ├── bitcount_final_trace.txt
│   ├── cache_lfu.py
│   ├── cache_lru.py
│   ├── cache_sf_lru.py
│   ├── lfu_D_cache_sim.py
│   ├── lru_D_cache_sim.py
│   ├── sf_lru_D_cache_sim.py
│   ├── line.py
│   ├── memory.py
│   ├── util.py
├── mibench-embedded/
│   ├── automotive/
│   │   ├── basicmath/
│   │   └── bitcount/
├── LICENSE
└── README.md
```

## Notes

- Ensure all paths in the commands are adjusted to match your local setup.
- The simulation scripts expect trace files to be formatted correctly (e.g., `R 0x<address>` or `W 0x<address>`).
- The cache parameters (`--sets` and `--ways`) can be modified to experiment with different cache configurations.
- For additional details on the SF-LRU algorithm, refer to the original paper by Alghazo et al. (2004).

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
