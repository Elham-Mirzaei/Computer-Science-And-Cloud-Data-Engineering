# Day 34 — CPU Registers & Cache Memory

## 1. CPU Registers

Registers are tiny, extremely fast storage locations inside the CPU.

They hold values, addresses, and instructions that the CPU needs immediately.

Common register types:

| Register | Purpose |
|---|---|
| Program Counter (PC) | Holds the address of the next instruction to fetch |
| Instruction Register (IR) | Holds the current instruction |
| General-purpose registers | Hold data and intermediate results |
| Stack Pointer (SP) | Points to the current top of the stack |

## 2. CPU Cache

CPU cache is fast memory located on or very close to the CPU. It stores copies of data from RAM that the CPU may need again.

Cache reduces the need to repeatedly access slower RAM.

### Cache Hits and Misses

- **Cache hit:** Requested data is found at the cache level being checked.
- **Cache miss:** Requested data is not found at that level, so the CPU checks another level.

In a simplified cache hierarchy:

1. CPU checks L1.
2. If there is a miss, it checks L2.
3. If there is another miss, it checks L3.
4. If all cache levels miss, the data must be retrieved from RAM.

An L1 miss does not necessarily mean RAM access. The data may still be found in L2 or L3.

## 3. Cache Hit Rate

Cache hit rate measures how often requested data is found in a particular cache level.

Example:

An L1 hit rate of 95% means that 95 out of 100 memory requests are found in L1.

The remaining requests are L1 misses and must be checked at lower levels.

Overall performance also depends on L2 and L3 hit rates and the latency of accessing RAM.

## 4. Registers vs. CPU Cache

| | Registers | CPU Cache |
|---|---|---|
| Location | Inside CPU core | On or close to CPU |
| Stores | Immediate values and CPU state | Copies of RAM data |
| Size | Extremely small | Larger |
| Speed | Fastest | Very fast, but slower than registers |
| Managed by | CPU instructions and compiler | Hardware automatically |

**Mental model:**

- Registers are like the values the CPU is holding in its hands.
- Cache is like a nearby shelf containing data the CPU may need again.

## 5. Key Takeaway

Registers hold the values the CPU is working with immediately, while cache helps avoid repeated access to slower RAM.

**Status:** Completed
