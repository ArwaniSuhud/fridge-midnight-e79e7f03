import os

line = (
    "At midnight I opened the fridge for a snack and found only raw "
    "ingredients\u2014basically being handed a job application when I asked "
    "for a paycheck."
)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
os.chmod(out_dir, 0o755)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(line)
os.chmod(path, 0o644)
