import os
import subprocess
from pathlib import Path
from scripts.append_links import ont_pod5_weblinks

def main():

    ont_pod5_weblinks()
    
    subprocess.call(['sh', 'scripts/download_data.sh'])



if __name__=="__main__":
    main()