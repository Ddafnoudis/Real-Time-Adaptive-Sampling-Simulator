import pod5 as p5
import numpy as np


def read_pod5(_5hmc_1, _5hmc_2, _5mc_1, _5mc_2,
              _6ma_1, _6ma_2, control_1, control_2):
    """
    Read pod5 files
    """
    pod5_files = [_5hmc_1, _5hmc_2, _5mc_1, _5mc_2,_6ma_1, _6ma_2, control_1, control_2]
    # Iterate over the files
    for files in pod5_files:
        # Open the file using pod5.Reader
        with p5.Reader(files) as reader:
            read = next(reader.reads())
            print(read)
            # exit()
            # Get the full signal for the read, calibrated in pico amps
            signal_pa: np.ndarray = read.signal_pa
            # print(signal_pa)
            mean_signal_pa: float = np.mean(signal_pa) # type: ignore
            print(f"{files} --> Mean signal in picoamperes:\t{mean_signal_pa}\n")
            # Devided line
            print("-"*30)


if __name__ == "__main__":
    read_pod5() # type: ignore
