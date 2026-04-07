import subprocess
from typing import Text 
from scripts.mean_current import read_pod5
from scripts.append_links import ont_pod5_weblinks

def main():
    """
    Wrapper script
    """
    # # Save signal raw data (.pod5) in urls.txt file 
    # pod5_links: Text = ont_pod5_weblinks() # type: ignore
    # # Download data and save in subset_raw_data
    # subprocess.call(['sh', 'scripts/download_data.sh'])

    read_pod5()
    

if __name__=="__main__":
    main()
