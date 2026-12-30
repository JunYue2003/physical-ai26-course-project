import shutil
from pathlib import Path
from PIL import Image
out = Path("/tmp/report_data")
shutil.rmtree(out, ignore_errors=True)
def put(p, name=None):
    d = out / (name or p)
    d.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(p, d)
for pat in ["train_act_v?.log", "verify_all.log", "compare_all.log", "outputs/*.log", "outputs/rollout/*.jsonl", "stores/*/figures/**/*.png"]:
    for p in Path(".").glob(pat):
        put(p)
for run in Path("outputs/sheets").iterdir():
    for kind in ("ok", "fail"):
        for p in sorted(run.glob(f"*_{kind}.png"))[:4]:
            d = out / "sheets" / run.name / (p.stem + ".jpg")
            d.parent.mkdir(parents=True, exist_ok=True)
            Image.open(p).convert("RGB").save(d, quality=88)
z = shutil.make_archive("report_data", "zip", out)
print("OK:", z, round(Path(z).stat().st_size / 1e6, 1), "MB,", sum(1 for p in out.rglob("*") if p.is_file()), "files")
