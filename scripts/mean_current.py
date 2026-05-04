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
    # # Define an empty Dict where pod5_name and mean_signal_pa will be stored
    # name_mean_signalpa: Dict = {}
    # # Define an empty Dict where raw signal will be stored
    # raw_signal: Dict = {}
    mean_signal_pa_list = []

    # Iterate over the files
    for files in pod5_files:
        # Define only the final path of the pod5 files
        pod5_names = Path(files).name
        # Open the file using pod5.Reader
        with p5.Reader(files) as reader:
            read = next(reader.reads())
            # Get the full signal for the read, calibrated in pico amps
            signal_pa: np.ndarray = read.signal_pa
            # print(f"Signal Pa{signal_pa}")
            # data_str = " ".join(map(str, signal_pa)) + "\n"
            # Check the ionic current number (raw signal while sequence passing the pore)
            ionic_current_num: int = len(signal_pa)
            # Get the mean signal of each pod5 file and append to a list
            mean_signal_pa: List[float] = np.mean(signal_pa) # type: ignore
            mean_signal_pa_list.append(float(mean_signal_pa)) #type: ignore
            # print(mean_signal_pa_list)
            # Calculate the optimized threshold
    optimized_threshold = sum(mean_signal for mean_signal in mean_signal_pa_list) / len(pod5_files)
    print(optimized_threshold);exit()        


    # print(opt_threshold)
    # exit()    
            # print(f"{pod5_names}\nFirst 5 Raw signals: {signal_pa[:5]}\nTotal number of ionic current: {ionic_current_num}\nRaw signal Mean: {mean_signal_pa}\n")   
            # Append to the dictionary
            # name_mean_signalpa[pod5_names]=mean_signal_pa
            # raw_signal[pod5_names]=signal_pa
    
            # # Split the full signal array into chunks
            # for i in range(0, len(signal_pa), chunk):
            #     proc_chunk=signal_pa[i:i + chunk]
            #     # print(proc_chunk)

            # yield {pod5_names: proc_chunk} # type: ignore
    return mean_signal_pa # type: ignore


if __name__ == "__main__":
    read_pod5() # type: ignore
