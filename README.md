# Real-Time Adaptive Sampling "Simulator"
​
A teaching-scale simulation of Oxford Nanopore Technologies' Read Until feature: the software receives raw nanopore signal (squiggle) in chunks, compares each chunk against a reference squiggle with Dynamic Time Warping (DTW) in C++, and decides per chunk whether the molecule should be KEPT (target-like) or EJECTED (non-target).

## How it works

**Workflow**:

```
42basepairs.com  ──Selenium──▶  subset_raw_data/urls.txt
                                     │
                                     ▼  wget (download_data.sh)
                        subset_raw_data/*.pod5  (8 files)
                                     │
                                     ▼  main.py  → read_pod5() (pod5 + numpy)
                     mean signal per POD5 file (pA)
                                     │
                                     ▼  streaming.py  → subprocess pipe
                    signal chunks (500 pA samples per line)
                                     │
                                     ▼
                       bin/signal_processor  (C++ DTW logic)
                     "mean=… dtw=… decision=KEEP|EJECT"
```

## System Requirements and Installation 

#### System requirements

* g++ (C++17 support) for building the C++ binary
* Google Chrome (used by Selenium in append_links.py)
* wget, dos2unix (used by download_data.sh)

#### 1. Clone and enter the reporository

Clone the repository url in the terminal and navigate to the folder.

```
git clone <https://github.com/Ddafnoudis/Real-Time-Adaptive-Sampling-Simulator.git>
```

```
cd Real-Time-Adaptive-Sampling-Simulator
```

#### 2. Create the env (conda)

Execute the following commands using the terminal.

```
conda env create -f env.yml
```
Activate the environment when is created

```
conda activate nanopore
```


### Commands workflow and execution

1. **Build the C++ binary**. 
> Note: Require the /bin folder to be created already

If the bin folder is not created run the following command

```bash
mkdir -p bin
```

```bash
g++ -O2 -std=c++17 -o bin/signal_processor scripts/signal_processor.cpp
```

2. **Download data and compute mean currents**.

Execute the command below to download the .pod5 files and compute the optimized threshold plus the mean signal.

```bash
python main.py
```

3. **Run the Read Until simulation**.

Run as a module from the repository root:

```bash
python -m scripts.streaming --threshold 0.65 --chunk-size 500 --max-reads 20
```

e.g float_number = 0.65.

## Data Used

https://42basepairs.com/download/s3/ont-open-data/modbase-validation_2024.10/subset


## Author

Dimitrios Dafnoudis



