import os
import tempfile
import subprocess
import pod5 as p5
import numpy as np
from pathlib import Path
from subprocess import Popen, PIPE
# from signal_processor import 
from typing import List, Dict, Tuple


def read_pod5(_5hmc_1, _5hmc_2, 
              _5mc_1, _5mc_2,
              _6ma_1, _6ma_2,
              control_1, control_2,
              chunk)-> Dict[str, float]:# type: ignore
    """
    Read pod5 files.
    Store the mean signal in pico picoampere 
    """
    # Define Pod5 files in a list
    pod5_files: List = [_5hmc_1, _5hmc_2, _5mc_1, _5mc_2,_6ma_1, _6ma_2, control_1, control_2]
    # Define an empty Dict where pod5_name and mean_signal_pa will be stored
    name_mean_signalpa: Dict[str, float] = {}
    # Define an empty List where the mean signal of each pod5 file will be stored
    mean_signal_pa_list: List[float] = []

    # Iterate over the files
    for files in pod5_files:
        # Define only the final path of the pod5 files
        pod5_names = Path(files).name
        # Open the file using pod5.Reader
        with p5.Reader(files) as reader:
            read = next(reader.reads())
            # Get the full signal for the read, calibrated in pico amps
            signal_pa: np.ndarray = read.signal_pa
            # Check the ionic current number (raw signal while sequence passing the pore)
            ionic_current_num: int = len(signal_pa)
            # Get the mean signal of each pod5 file
            mean_signal_pa: float = float(np.mean(signal_pa))
            # Append the mean signal of this pod5 file to the list
            mean_signal_pa_list.append(mean_signal_pa)
            # Store the mean signal in the Dict (pod5 name -> mean signal in pA)
            name_mean_signalpa[pod5_names] = mean_signal_pa
            # print(f"{pod5_names}\nIonic current number: {ionic_current_num}\nMean: {mean_signal_pa:.2f} pA")

    # Calculate the optimized threshold (average of all the mean signals)
    optimized_threshold = sum(mean_signal for mean_signal in mean_signal_pa_list) / len(mean_signal_pa_list)
    print(f"Optimized threshold: {optimized_threshold:.2f} pA")

    # Return the dictionary with the mean signal of each pod5 file
    return name_mean_signalpa


if __name__ == "__main__":
    read_pod5() # type: ignore