import os
import pathlib

EXCUSE = "I missed the deadline because I spent Monday confidently doing the wrong task beautifully."

output_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(EXCUSE + "\n")
