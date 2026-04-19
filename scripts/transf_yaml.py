import yaml
from typing import Dict
from pathlib import Path

def parse_config(fname="config.yaml")-> Dict[str, str]:
    """
    Define variables from the configuration file
    """
    # Load config file
    with open(fname) as stream:
        config = yaml.safe_load(stream)
        # print(config)
    
    config["URL_TXT_FILE"]=Path(config["URL_TXT_FILE"]) # type: ignore
    config["SUBSET_DATA"]=Path(config["SUBSET_DATA"])# type: ignore
    config["5HMC_1"]=Path(config["5HMC_1"])# type: ignore
    config["5HMC_2"]=Path(config["5HMC_2"])# type: ignore
    config["5MC_1"]=Path(config["5MC_1"])# type: ignore
    config["5MC_2"]=Path(config["5MC_2"])# type: ignore
    config["6MA_1"]=Path(config["6MA_1"])# type: ignore
    config["6MA_2"]=Path(config["6MA_2"])# type: ignore
    config["CONTROL_1"]=Path(config["CONTROL_1"])# type: ignore
    config["CONTROL_2"]=Path(config["CONTROL_2"])# type: ignore
    config["SIGNAL_PROCESSOR"]=Path(config["SIGNAL_PROCESSOR"])# type: ignore
    config["CHUNK"]=int(config["CHUNK"])# type: ignore

    return config # type: ignore

if __name__ == "__main__":
    parse_config()
