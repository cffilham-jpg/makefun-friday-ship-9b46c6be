"""Write the Friday ship lie to the configured output directory.
The line turns weekend users into staging, making skipped testing feel useful.
"""

import os
from pathlib import Path


LINE = "Weekend users are my staging environment."

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 140:
    raise ValueError("The entry line must be at most 140 characters.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
