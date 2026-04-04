# Real-Time Adaptive Sampling "Simulator"
​
## The Goal: 
Use your C++ skills to simulate "Read Until." This is ONT’s flagship feature where the software tells the pore to eject a strand if it’s not the target DNA.

## ​The Tech: 
C++ for the logic, Python for the visualization.

## ​The Task: 
Write a script that reads a POD5 file in "chunks" (simulating a live stream). Use a simple RawHash or DTW (Dynamic Time Warping) algorithm in C++ to compare the incoming squiggle to a reference genome.

## Data Used

https://42basepairs.com/browse/s3/ont-open-data/modbase-validation_2024.10
