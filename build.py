#!/usr/bin/env python3
"""Rebuild index.html from src/ (text in data.js, layout in warm.src.html)."""
import base64, pathlib
root = pathlib.Path(__file__).parent
src = root / "src"
data = (src / "data.js").read_text(encoding="utf-8")
photo = "data:image/jpeg;base64," + base64.b64encode((src / "photo.jpg").read_bytes()).decode()
html = (src / "warm.src.html").read_text(encoding="utf-8").replace("/*DATA*/", data).replace("__PHOTO__", photo)
(root / "index.html").write_text(html, encoding="utf-8")
print("built index.html")
