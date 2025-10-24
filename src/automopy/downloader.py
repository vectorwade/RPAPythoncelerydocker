# src/automopy/downloader.py
import requests
from pathlib import Path
from typing import Optional

def download_file(url: str, dest: Optional[str] = None, timeout: int = 20) -> str:
    r = requests.get(url, timeout=timeout)
    r.raise_for_status()
    if dest:
        Path(dest).parent.mkdir(parents=True, exist_ok=True)
        with open(dest, "wb") as f:
            f.write(r.content)
    return "File downloaded successfully"
    