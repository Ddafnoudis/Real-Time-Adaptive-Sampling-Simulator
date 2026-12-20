import os
import subprocess
from typing import Text
from scripts.mean_current import read_pod5
from scripts.transf_yaml import parse_config
from scripts.append_links import ont_pod5_weblinks

def main():
    """
    Wrapper script
    """
    # Define configuaration file variables
    config = parse_config("config.yaml")

    url_txt_file=config["URL_TXT_FILE"]
    subset_data=config["SUBSET_DATA"]
    _5hmc_1: str =config["5HMC_1"]
    _5hmc_2: str =config["5HMC_2"]
    _5mc_1: str =config["5MC_1"]
    _5mc_2: str =config["5MC_2"] 
    _6ma_1: str =config["6MA_1"]
    _6ma_2: str =config["6MA_2"]
    control_1: str =config["CONTROL_1"]
    control_2: str =config["CONTROL_2"]
    signal_processor: str = config["SIGNAL_PROCESSOR"]
    chunk: int = config["CHUNK"] # type: ignore
        
    # Get the size of the urls.txt file
    urls_txt_size = os.path.getsize(url_txt_file)
    # Define the content size of the folder
    # Define the content of the folder and keep only the pod5 files
    raw_data_content = [f for f in os.listdir(subset_data) if f.endswith(".pod5")]

    if urls_txt_size == 0:
        # Save signal raw data (.pod5) in urls.txt file 
        pod5_links: Text = ont_pod5_weblinks() # type: ignore
        # Download data and save in subset_raw_data
        subprocess.call(['sh', 'scripts/download_data.sh'])
    
    # if empty raw data folder execute command below
    elif urls_txt_size > 0 and len(raw_data_content) == 0:
        # Download data and save in subset_raw_data
        subprocess.call(['sh', 'scripts/download_data.sh'])
    
    # Everything settled
    else:
        print(f"\nThe {url_txt_file} has the corresponding urls and the {subset_data} has the data.\n")
   
    # Read pod5 files
    name_mean_signalpa  = read_pod5(
        _5hmc_1=_5hmc_1, 
        _5hmc_2=_5hmc_2,
        _5mc_1=_5mc_1, 
        _5mc_2=_5mc_2,
        _6ma_1=_6ma_1, 
        _6ma_2=_6ma_2, 
        control_1=control_1, 
        control_2=control_2,
        chunk=chunk
    )

    # Print the mean signal of each pod5 file
    for pod5_name, mean_signal_pa in name_mean_signalpa.items():
        print(f"{pod5_name}: {mean_signal_pa:.2f} pA")


if __name__=="__main__":
    main()
