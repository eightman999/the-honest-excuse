import os
import pathlib

EXCUSE = "Honestly? I missed it because I finished the work on Thursday, then spent Friday 'polishing' it back into a draft, and Monday introducing myself to it like a stranger."

output_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(EXCUSE + "\n")
