import pod5 as p5


HMC_REP1 = "subset_raw_data/5hmC_rep1.pod5"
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
            # Enumerate from 1 to 10 the UUID reads
            for i, read_record in enumerate(reader.reads(), start=1):
                # Print reads
                print(read_record.read_id)
                # If reads reach 10 break
                if i >= 10:
                    break


if __name__ == "__main__":
    read_pod5()
