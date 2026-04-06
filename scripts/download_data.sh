#!/bin/bash

RAW_DATA="subset_raw_data"
# Create a directory
mkdir -p $RAW_DATA .

# Check raw data folder availability
if [ -d "$RAW_DATA" ]; then
    echo ""
    echo "$RAW_DATA exist";
fi

if [ ! -d "$RAW_DATA" ]; then
    echo ""
    echo "$RAW_DATA does not exist"
    mkdir -p $RAW_DATA .
fi

# Convert file to Unix line endings
dos2unix urls.txt

# Prevent trimming/splitting on spaces and treat backslashes literally
while IFS= read -r url; do wget "$url" && mv *.pod5 subset_raw_data; done < urls.txt 