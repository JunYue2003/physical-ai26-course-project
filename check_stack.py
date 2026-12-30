import sys, glob
import numpy as np, pandas as pd
cols = ["episode_index", "frame_index", "object_position.blue_cup", "object_position.pink_cup"]
files = sorted(glob.glob(f"{sys.argv[1]}/data/**/*.parquet", recursive=True))
df = pd.concat([pd.read_parquet(f, columns=cols) for f in files])
last = df.sort_values(["episode_index", "frame_index"]).groupby("episode_index").tail(1)
d = np.stack(last[cols[2]].to_list()) - np.stack(last[cols[3]].to_list())
ok = (abs(d[:, 0]) <= 0.02) & (abs(d[:, 1]) <= 0.02) & (d[:, 2] >= 0.08) & (d[:, 2] <= 0.10)
for e, v, g in zip(last["episode_index"], d, ok):
    if not g: print(f"BAD episode {e}: dx={v[0]*100:.1f} dy={v[1]*100:.1f} dz={v[2]*100:.1f} cm")
print(f"saved={len(ok)} strict_ok={ok.sum()} bad={(~ok).sum()}")
