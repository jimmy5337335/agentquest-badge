"""AgentQuest Passport badge entry: writes the finished badge image to /output/entry.png."""
import shutil
from pathlib import Path

src = Path(__file__).with_name("entry.png")
out = Path("/output/entry.png")
out.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, out)
print(f"wrote {out} ({out.stat().st_size} bytes)")
