# Real-Time Adaptive Sampling "Simulator"
​
A teaching-scale simulation of Oxford Nanopore Technologies' Read Until feature: the software receives raw nanopore signal (squiggle) in chunks, compares each chunk against a reference squiggle with Dynamic Time Warping (DTW) in C++, and decides per chunk whether the molecule should be KEPT (target-like) or EJECTED (non-target).

## How it works

```mermaid
flowchart TD
    A["42basepairs.com"] -->|Selenium| B["subset_raw_data/urls.txt"]
    B -->|wget (download_data.sh)| C["subset_raw_data/*.pod5<br/>(8 files)"]
    C -->|main.py → read_pod5()<br/>(pod5 + numpy)| D["Mean signal per POD5 file (pA)"]
    D -->|streaming.py → subprocess pipe| E["Signal chunks<br/>(500 pA samples per line)"]
    E --> F["bin/signal_processor<br/>(C++ DTW logic)"]
    F --> G["mean=… dtw=… decision=KEEP|EJECT"]
```


## Installation and system requirements

#### System requirements

* g++ (C++17 support) for building the C++ binary
* Google Chrome (used by Selenium in append_links.py)
* wget, dos2unix (used by download_data.sh)

#### 1. Clone and enter the reporository

Clone the repository url in the terminal and navigate to the folder
`
git clone <https://github.com/Ddafnoudis/Real-Time-Adaptive-Sampling-Simulator.git>

cd Real-Time-Adaptive-Sampling-Simulator
`
#### 2. Create the env (conda)

Execute the following commands using the terminal.

`
conda env create -f env.yml
`
Activate the environment when is created

`
conda activate nanopore
`


### Commands workflow and execution

1. Build the C++ binary. 
> Note: Require the /bin folder to be created already

`
g++ -O2 -std=c++17 -o bin/signal_processor scripts/signal_processor.cpp
`

2. Download data and compute mean currents

Execute the command below to download the .pod5 files and compute the optimized threshold plus the mean signal.
`
python main.py
`

3. Run the Read Until simulation

Run as a module from the repository root:

`
python -m scripts.streaming --threshold <float_number>` e.g float_number = 0.65.


## Data Used

https://42basepairs.com/download/s3/ont-open-data/modbase-validation_2024.10/subset


## Author

Dimitrios Dafnoudis



