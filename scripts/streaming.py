#!/usr/bin/env python3
# streaming.py — feed chunks to the C++ processor like a live stream
import yaml
import argparse
import subprocess
import pod5 as p5
import numpy as np
from pathlib import Path
from typing import Dict, Iterator, List

def parse_config(fname: str = "config.yaml") -> Dict[str, object]:
    """
    Define variables from the configuration file
    """
    # Load config file
    with open(fname) as stream:
        config = yaml.safe_load(stream)
    # Convert path strings to pathlib.Path
    for key in ("URL_TXT_FILE", "SUBSET_DATA", "BIN", "5HMC_1", "5HMC_2", "5MC_1",
                "5MC_2", "6MA_1", "6MA_2", "CONTROL_1", "CONTROL_2",
                "SIGNAL_PROCESSOR"):
        config[key] = Path(config[key])
    # Chunk number as int
    config["CHUNK"] = int(config["CHUNK"])
    return config


def iter_pod5_chunks(pod5_path, chunk: int, max_reads: int) -> Iterator[np.ndarray]:
    """
    Yield successive signal_pa chunks from the first max_reads reads of a pod5 file
    """
    # Open the file using pod5.Reader
    with p5.Reader(str(pod5_path)) as reader:
        # Limit the number of reads streamed from this file
        for i, read in enumerate(reader.reads()):
            if i >= max_reads:
                break
            # Get the full signal for the read, calibrated in pico amps
            signal_pa: np.ndarray = read.signal_pa
             # Split the full signal array into chunks
            for i in range(0, len(signal_pa), chunk):
                proc_chunk = signal_pa[i:i + chunk]
                # Skip short end-of-read chunks (not comparable to the reference)
                if len(proc_chunk) < chunk:
                    continue
                # Yield one chunk of the raw signal
                yield proc_chunk

class SignalProcessor:
    """
    Runs the C++ binary as a subprocess and streams chunks to it
    """

    def __init__(self, binary: Path, threshold: float = 0.35, band: int = 50):
        # Start the C++ process (argv[1] = threshold, argv[2] = band)
        self.proc = subprocess.Popen(
            [str(binary), str(threshold), str(band)],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL, text=True, bufsize=1
        )

    def send_reference(self, chunk: np.ndarray) -> None:
        """
        Send the first chunk = reference squiggle, the C++ answers reference_mean=
        """
        # Send one chunk per line, space-separated
        self.proc.stdin.write(" ".join(map(str, chunk)) + "\n")
        self.proc.stdin.flush()
        # Read the ack line from the C++ process
        print(f"[cpp] {self.proc.stdout.readline().strip()}")

    def send_chunk(self, chunk: np.ndarray) -> Dict[str, str]:
        """
        Send one chunk and return its reply {mean, dtw, decision}
        """
        # Send one chunk per line, space-separated
        self.proc.stdin.write(" ".join(map(str, chunk)) + "\n")
        self.proc.stdin.flush()
        # Read the decision line: mean=... dtw=... decision=KEEP|EJECT
        reply = self.proc.stdout.readline().split()
        if not reply:
            raise RuntimeError("C++ process died — check band/threshold args.")
        # Parse key=value pairs into a Dict
        return dict(kv.split("=", 1) for kv in reply)

    def close(self) -> None:
        """
        Close the pipe so the C++ process finishes
        """
        # Close stdin (EOF) and wait for the C++ process to exit
        self.proc.stdin.close()
        self.proc.wait()


def main():
    """
    Wrapper script: stream pod5 chunks to the C++ Read Until simulator
    """
    # Parse the terminal arguments
    parser = argparse.ArgumentParser(description="Read Until simulator driver")
    parser.add_argument("--threshold", type=float, default=0.35,
                        help="DTW distance above which a chunk is ejected")
    parser.add_argument("--band", type=int, default=50,
                        help="Sakoe-Chiba band width (-1 disables)")
    parser.add_argument("--chunk-size", type=int, default=None,
                        help="Samples per chunk (default: config CHUNK)")
    parser.add_argument("--max-reads", type=int, default=5,
                        help="Max reads per pod5 file to stream")
    args = parser.parse_args()

    # Define configuration file variables
    config = parse_config("config.yaml")
    # Use the terminal chunk size, or the one from the config file
    chunk: int = args.chunk_size or config["CHUNK"]

    # Define Pod5 files in a list (targets first, control last)
    pod5_files: List[Path] = [
        config["6MA_1"], config["6MA_2"],
        config["5HMC_1"], config["5HMC_2"],
        config["5MC_1"], config["5MC_2"],
        config["CONTROL_1"], config["CONTROL_2"]
    ]

    # Check that all the pod5 files exist
    missing = [p for p in pod5_files if not p.exists()]
    if missing:
        raise FileNotFoundError(f"Missing pod5 files: {missing}")

    # Define the compiled C++ binary from the config
    binary: Path = config["SIGNAL_PROCESSOR"]
    if not binary.exists():
        raise FileNotFoundError(
            f"C++ binary not found at '{binary}'.\n"
            f"Build it:\n  g++ -O2 -std=c++17 -o {binary} scripts/signal_processor.cpp")

    # Start the C++ process
    processor = SignalProcessor(binary, args.threshold, args.band)
    # Define an empty Dict where the KEEP/EJECT counts will be stored
    totals: Dict[str, int] = {"KEEP": 0, "EJECT": 0}

    # First chunk of control_rep1 becomes the reference squiggle
    ref_stream = iter_pod5_chunks(config["CONTROL_1"], chunk, 1)
    reference = next(ref_stream, None)
    if reference is None:
        raise ValueError(f"No reads found in {config['CONTROL_1']}")
    print(f"\nReference: {config['CONTROL_1'].name} ({len(reference)} samples)\n" + "-" * 60)
    processor.send_reference(reference)

    # Iterate over the files and stream every chunk to the C++ process
    for files in pod5_files:
        # Define only the final path of the pod5 files
        pod5_names = Path(files).name
        print(f"\n=== {pod5_names} ===")
        # Split the full signal into chunks and send them one by one
        for n, proc_chunk in enumerate(iter_pod5_chunks(files, chunk, args.max_reads), 1):
            # Get the decision of the C++ Read Until simulator
            d = processor.send_chunk(proc_chunk)
            # Count the decisions
            totals[d["decision"]] += 1
            # Print the decision of this chunk
            print(f"  chunk {n:3d}: mean={float(d['mean']):8.2f} pA  "
                  f"dtw={float(d['dtw']):.4f}  ->  {d['decision']}")

    # Close the pipe so the C++ process finishes
    processor.close()

    # Print the final KEEP/EJECT tally
    print("\n" + "=" * 60)
    print(f"Chunks kept (target-like): {totals['KEEP']}")
    print(f"Chunks ejected (non-target): {totals['EJECT']}")


if __name__ == "__main__":
    main()
