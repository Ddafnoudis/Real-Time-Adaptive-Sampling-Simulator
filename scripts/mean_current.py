import pod5 as p5
import numpy as np
from pathlib import Path
from typing import List, Dict


def read_pod5(_5hmc_1, _5hmc_2, _5mc_1, _5mc_2,
              _6ma_1, _6ma_2, control_1, control_2):
    """
    Read pod5 files
    """
    # Define Pod5 files in a list
    pod5_files: List = [_5hmc_1, _5hmc_2, _5mc_1, _5mc_2,_6ma_1, _6ma_2, control_1, control_2]
    # Define an empty Dict where pod5_name and mean_signal_pa will be stored
    name_signalpa_dict: Dict = {}
    # Iterate over the files
    for files in pod5_files:
        pod5_names = Path(files).name
        # Open the file using pod5.Reader
        with p5.Reader(files) as reader:
            read = next(reader.reads())
            # exit()
            # Get the full signal for the read, calibrated in pico amps
            signal_pa: np.ndarray = read.signal_pa
            # print(signal_pa)
            mean_signal_pa: List[float] = np.mean(signal_pa).tolist() # type: ignore
            print(f"{files} --> Mean signal in picoamperes:\t{mean_signal_pa}\n")
            # Devided line
            print("-"*30)
            name_signalpa_dict[pod5_names]=mean_signal_pa
    
    print(name_signalpa_dict)
    
    

if __name__ == "__main__":
    read_pod5() # type: ignore
