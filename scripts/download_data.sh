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
dos2unix $RAW_DATA/urls.txt

# Prevent trimming/splitting on spaces and treat backslashes
while IFS= read -r url; do wget "$url" -P subset_raw_data; done < subset_raw_data/urls.txt