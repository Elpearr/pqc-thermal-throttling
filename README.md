# Thermal throttling and post-quantum cryptography

How does overheating change the speed and energy use of post-quantum algorithms on a small computer?

This is my project for the Stripe Young Scientist & Technology Exhibition 2027 (Senior Technology, stand 1305). I ran ML-KEM-768, ML-DSA-65, and SLH-DSA-SHAKE-128f on two Raspberry Pi 4B boards, in four heat setups and two locked-clock controls.

Callum Farrell, Stratford College

## What I found

- In the hottest setup, all three algorithms took 24–27% longer.
- Almost all of that came from the chip lowering its own clock speed.
- Locking the clock at 1500 MHz cut the algorithms' own energy by 15–16%, but the whole board used about 3% more.

![Slowdown in each setup](_graphs/readmePreview.png)

## Where to look

| Folder | What's in it |
|---|---|
| [`_graphs`](_graphs) | The four graphs on my poster |
| [`_data/results`](_data/results) | The summary tables the graphs are made from |
| [`_data/runs`](_data/runs) | The 16 benchmark runs |
| [`_data/memoryTest`](_data/memoryTest) | How often each algorithm had to go to RAM |
| [`_code`](_code) | All the code, numbered in the order it's used |

[`_data/README.md`](_data/README.md) explains the run names, files, and columns.

## The code

| Step | Folder | What it does | Who wrote it |
|---|---|---|---|
| 1 | `1_pi` | Runs on the Pi. `runScript.py` starts a run, `pqcbench.c` times the algorithms, `loggingv2.py` logs temperature and clock speed, and `hotPerf.sh` and `hotPerf2.sh` are the hot memory tests | `loggingv2.py`: me, with help from Claude. `runScript.py`: both of us. `pqcbench.c` and `hotPerf*.sh`: Claude |
| 2 | `2_meter` | Runs on the laptop. Logs the USB power meter | Both of us, using the protocol from [baryluk's logger](https://github.com/baryluk/fnirsi-usb-power-data-logger) |
| 3 | `3_prep` | Matches each run to its power log, and works out how far apart the two clocks were | Claude |
| 4 | `4_analysis` | Works out speed, energy, and slowdown | Me, with help from Claude |
| 5 | `5_graphs` | Draws the graphs | Claude |
| | `old` | Early versions, kept for the record | Me |

Claude is an AI tool made by Anthropic. My report book has the full declaration of how I used it.

## Remaking the graphs

You need Python with `pandas`, `numpy`, and `matplotlib`. From the main folder:

```
python _code/5_graphs/graphSlowdown.py
python _code/5_graphs/graphPrediction.py
python _code/5_graphs/graphClock.py
python _code/5_graphs/graphEnergy.py
```

`slowdown.py` and `prediction.py` in `_code/4_analysis` also work straight from this repo. `speed.py`, `energy.py`, and everything in `3_prep` need the full raw files, which are too big for GitHub.
