
import os
import subprocess
from typing import Text 
from scripts.mean_current import read_pod5
from scripts.append_links import ont_pod5_weblinks

def main():
    """
    Wrapper script
    """
    URL_TXT_FILE = "urls.txt"
    SUBSET_DATA = "subset_raw_data"
    # Get the size of the urls.txt file
    urls_txt_size = os.path.getsize(URL_TXT_FILE)
    # Define the content size of the folder
    raw_data_content = os.listdir(SUBSET_DATA)
    if urls_txt_size == 0:
        # Save signal raw data (.pod5) in urls.txt file 
        pod5_links: Text = ont_pod5_weblinks() # type: ignore
        # Download data and save in subset_raw_data
        subprocess.call(['sh', 'scripts/download_data.sh'])
    elif urls_txt_size >=0 and raw_data_content==0:
        # Download data and save in subset_raw_data
        subprocess.call(['sh', 'scripts/download_data.sh'])
    else:
        print(f"\nThe {URL_TXT_FILE} has the corresponding urls and the {SUBSET_DATA} has the data.\n")
    
    read_pod5()
    

if __name__=="__main__":
    main()
