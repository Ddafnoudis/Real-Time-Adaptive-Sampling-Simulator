from typing import List
import pod5 as p5
import numpy as np


HMC_REP1 = "subset_raw_data/6mA_rep1.pod5"
CONTROL_REP1 = "subset_raw_data/control_rep1.pod5"
files = [HMC_REP1, CONTROL_REP1]



def read_pod5():
    """
    Read pod5 files
    """
    # Iterate over the files
    for path in files:
        # Open the file using pod5.Reader
        with p5.Reader(path) as reader:
            read = next(reader.reads())
            # print(read)
            # Get the full signal for the read, calibrated in pico amps
            signal_pa: np.ndarray = read.signal_pa
            print(signal_pa)
            # exit()
            


if __name__ == "__main__":
    read_pod5()
