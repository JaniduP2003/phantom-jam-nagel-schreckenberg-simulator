"""Cut the full NGSIM export down to a small freeway sample.

Run once from the repo root:  python data/make_ngsim_sample.py
Output: data/ngsim_us101_sample.csv  (raw units: Local_Y in ft, v_Vel in ft/s)
"""
import glob
import os

import pandas as pd

SRC = glob.glob(os.path.expanduser(
    "~/Downloads/Next_Generation_Simulation_*20261126.csv"))[0]
OUT = "data/ngsim_us101_sample.csv"

STEP = 50          # keep every 50th frame = one snapshot per 5 s (0.1 s frames)
Y_MIN, Y_MAX = 200, 1500   # ft along the road; stays clear of the ramp merges
KEEP = ["Frame_ID", "Global_Time", "Lane_ID", "Local_Y", "v_Vel"]

parts = []
# ! file has ';' separators and '1,234.5' style numbers; both flags are needed
for ch in pd.read_csv(SRC, sep=";", thousands=",", chunksize=10**6,
                      usecols=KEEP + ["Location"]):
    ch = ch[(ch.Location == "us-101") & (ch.Lane_ID <= 5)   # main lanes only
            & (ch.Frame_ID % STEP == 0) & ch.Local_Y.between(Y_MIN, Y_MAX)]
    parts.append(ch[KEEP])

# * one row = one vehicle in one snapshot; density/flow are computed from these
out = pd.concat(parts).drop_duplicates().round({"Local_Y": 1, "v_Vel": 1})
out.to_csv(OUT, index=False)
print(f"{len(out)} rows -> {OUT}")
