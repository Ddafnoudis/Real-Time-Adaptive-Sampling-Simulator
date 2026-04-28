# Real-Time Adaptive Sampling "Simulator"
​
## The Goal: 
Use your C++ skills to simulate "Read Until." This is ONT’s flagship feature where the software tells the pore to eject a strand if it’s not the target DNA.

## ​The Tech: 
C++ for the logic, Python for the visualization.

## ​The Task: 
Write a script that reads a POD5 file in "chunks" (simulating a live stream). Use a simple RawHash or DTW (Dynamic Time Warping) algorithm in C++ to compare the incoming squiggle to a reference genome.

## Data Used

https://42basepairs.com/download/s3/ont-open-data/modbase-validation_2024.10/subset

## Data download
To download the data, two scripts were used:

1) `append_links.py`
* It utilize a python package (Selenium) that uses a chosen Browser to navigate throught the webpage and locate an element (file or link) of interest.
* It then generates a txt file (urls.txt) where it stores the links from the Oxford Nanopote Technologies webpage.
2) `download_data.sh`
* Downloads data based on the links given from *append_links.py* script.
* Saves the respective data into the **subset_raw_data** folder.

## Read pod5 files
Calculating the mean current for the open pore and DNA translocation in Oxford Nanopore Technology (ONT) is essential for accurately detecting and identifying the molecules passing through the nanopore. 
This measurement helps distinguish between the baseline current and the current changes caused by the presence of DNA, allowing for effective sequencing and analysis.


