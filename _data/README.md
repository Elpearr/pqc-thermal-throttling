# The data

## Run names

`pqcb_C3L_r2` means board **pqcb**, setup **C3L**, repeat **2**.

| Setup | What it was |
|---|---|
| C1 | Open air, no extra load. The baseline |
| C1L | Open air, with extra load on the other three cores |
| C2L | Sealed box, with the load |
| C3L | Sealed box inside a shoe box and blanket, with the load |
| LK1500 | Open air, clock locked at 1500 MHz, no load |
| LK1500L | Open air, clock locked at 1500 MHz, with the load |

Each run is 40 minutes. pqca did each setup once. pqcb did C1, C1L, C2L, and C3L twice, and the two locked-clock setups once.

## Files in each run

| File | What's in it | On GitHub? |
|---|---|---|
| `meta.txt` | The settings for that run | Yes |
| `bench_blocks.csv` | One row for each 5-second block, saying which algorithm ran and when. `IDLE` rows are the 10-second rests | Yes |
| `bench_stdout.txt` | The benchmark's own summary | Yes |
| `*.out` | What `runScript.py` printed on screen, where I kept it | Yes |
| `log_pqc-*.csv` | Temperature, clock speed, and throttle flags, once a second | Yes |
| `bench_ops.csv` | The time of every single operation | No, about 100 MB each |
| `log_FNB58_*.csv` | Voltage and current, 100 times a second | No, 13 to 206 MB each |

In `bench_ops.csv` and the results tables, `op1` is making the keys, `op2` is encapsulating or signing, and `op3` is decapsulating or verifying.

## Results tables

| File | Made by | What's in it |
|---|---|---|
| `runIndex.csv` | `matchFnb58.py` | Which power log goes with which run |
| `clockOffsets.csv` | `clockOffset.py` | Seconds between the Pi's clock and the laptop's clock |
| `clockOffsetsCheck.txt` | `checkClockOffset.py` | A second check of those offsets |
| `speedSummary.csv` | `speed.py` | Median and mean time for each operation, in microseconds |
| `energySummary.csv` | `energy.py` | Energy per iteration in millijoules (`algMj` and `boardMj`), and average clock speed |
| `slowdown.csv` | `slowdown.py` | How much slower each operation was than C1 |
| `prediction.csv` | `prediction.py` | The slowdown expected from clock speed, next to the slowdown measured |

`algMj` is only reliable when the clock is steady (C1, LK1500, and LK1500L). In throttled runs the chip speeds up during the rests, which makes the algorithms look like they use less energy than they do. For those runs, use `boardMj`.

## Memory test

Done on pqca on 29 December 2026 with `perf stat`, using liboqs's own speed tests. Each result is five repeats of about 9 seconds.

| Files | Setup |
|---|---|
| `kem.txt`, `dsa.txt`, `slh.txt` | Open air, no load |
| `*Load.txt` | Open air, with the load |
| `*Hot.txt` | Open air, with the load, after a 20-minute warm-up. Only throttled a little |
| `*Hot2.txt` | Box and blanket, with the load, after a 20-minute warm-up. Properly throttled |
| `memHeavy.txt` | A program built to use a lot of memory, for comparison |

`r08` counts instructions, and `r17` counts trips to RAM (L2 cache misses). `r04` and `r03` are L1 cache uses and misses, and `r16` is L2 cache uses.
