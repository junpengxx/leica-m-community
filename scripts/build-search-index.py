#!/usr/bin/env python3
"""Build assets/search-index.json for the Leica M Community Archive homepage.

Scans every .md file in the repository (excluding firmware-files/),
extracts title / path / language / model tag, and writes a JSON index
consumed by the trilingual homepage search box. No external packages.

Usage:  python3 scripts/build-search-index.py
Re-runnable: output is fully regenerated from the current tree.
"""

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "search-index.json"
EXCLUDE_DIRS = {"firmware-files", ".git", "scripts", "assets", "_layouts"}

# Model tokens, longest first so M240/M10/M11 win over shorter matches.
MODEL_PATTERNS = [
    ("m240", re.compile(r"(?<![A-Za-z0-9])M240(?![0-9])", re.IGNORECASE)),
    ("m10", re.compile(r"(?<![A-Za-z0-9])M10(?![0-9])", re.IGNORECASE)),
    ("m11", re.compile(r"(?<![A-Za-z0-9])M11(?![0-9])", re.IGNORECASE)),
    ("m8", re.compile(r"(?<![A-Za-z0-9])M8(?![0-9])", re.IGNORECASE)),
    ("m9", re.compile(r"(?<![A-Za-z0-9])M9(?![0-9])", re.IGNORECASE)),
]
# M9-family variants that carry no "M9" token of their own.
M9_FAMILY = re.compile(r"M[\s\-]?Monochrom|(?<![A-Za-z0-9])M-E(?![A-Za-z0-9])",
                       re.IGNORECASE)

# Pages that apply across the digital M line rather than to one model.
CROSS_MODEL_HINTS = (
    "镜头", "lens", "objetivo", "6bit", "6-bit", "sd卡", "sd-cards",
    "tarjetas-sd", "传感器清洁", "sensor-cleaning", "limpieza-sensor",
    "dng", "曝光与测光", "exposure-metering", "exposicion-medicion",
    "二手验机", "used-buying", "inspeccion-segunda-mano",
    "维修渠道", "repair-service", "servicio-reparacion",
    "编号查询", "serial-number", "numero-de-serie",
    "长期存放", "storage-humidity", "almacenamiento-humedad",
    "contributing", "声明", "disclaimer", "aviso",
    "常见问题", "faq", "preguntas-frecuentes",
    "资料与链接", "05-links", "05-enlaces",
    "cornerfix", "fixbadpixels", "libgphoto2", "uncoded",
    "五机型", "five-ccd", "comparativa-cinco",
    "机型/README", "models/README", "modelos/README",
    "跨机型", "models/common", "modelos/comun",
)


def extract_title(path: Path) -> str:
    """First '# ' heading, else first <h1>, else the file name."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return path.stem
    # Skip YAML front matter if present.
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            text = text[end + 4:]
    for line in text.splitlines():
        m = re.match(r"#\s+(.+?)\s*#*\s*$", line)
        if m:
            return clean_title(m.group(1))
    m = re.search(r"<h1[^>]*>(.*?)</h1>", text, re.IGNORECASE | re.DOTALL)
    if m:
        return clean_title(re.sub(r"<[^>]+>", "", m.group(1)))
    return path.stem


def clean_title(title: str) -> str:
    title = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", title)   # images
    title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)    # links
    title = title.replace("**", "").replace("`", "").strip()
    return re.sub(r"\s+", " ", title)


def language_of(rel: Path) -> str:
    parts = rel.parts
    if parts and parts[0] == "en":
        return "en"
    if parts and parts[0] == "es":
        return "es"
    return "zh"


def model_of(rel: Path, title: str) -> str:
    """Infer the model tag from path + title.

    One model mentioned -> that model; several -> 'all' (cross-model);
    none -> 'all' for known cross-model topics, else 'm9' (the existing
    archive is M9-family content by default).
    """
    haystack = f"{rel.as_posix()} {title}"
    found = {name for name, pat in MODEL_PATTERNS if pat.search(haystack)}
    if M9_FAMILY.search(haystack):
        found.add("m9")
    if len(found) == 1:
        return found.pop()
    if len(found) > 1:
        return "all"
    lowered = haystack.lower()
    if any(hint.lower() in lowered for hint in CROSS_MODEL_HINTS):
        return "all"
    return "m9"


TYPE_DIRS = {
    "01-固件": "firmware", "01-firmware": "firmware",
    "02-工具与修复": "tools", "02-tools-repair": "tools", "02-herramientas-reparacion": "tools",
    "03-指南与自查": "guides", "03-guides-troubleshooting": "guides", "03-guias-diagnostico": "guides",
    "04-研究与逆向": "research", "04-research": "research", "04-investigacion": "research",
    "05-资料与链接": "links", "05-links": "links", "05-enlaces": "links",
}

def type_of(rel: Path) -> str:
    for part in rel.parts:
        if part in TYPE_DIRS:
            return TYPE_DIRS[part]
    return "guides" if rel.name in ("全项目索引.md", "all-projects.md", "todos-los-proyectos.md") else "other"

def main() -> None:
    entries = []
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT)
        if any(part in EXCLUDE_DIRS for part in rel.parts):
            continue
        if path.read_text(encoding="utf-8", errors="replace").startswith("<!-- redirect -->"):
            continue
        title = extract_title(path)
        entries.append({
            "title": title,
            "path": rel.as_posix(),
            "lang": language_of(rel),
            "model": model_of(rel, title),
            "type": type_of(rel),
        })
    entries.sort(key=lambda e: (e["lang"], e["path"]))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        json.dumps(entries, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote {OUTPUT.relative_to(ROOT)}: {len(entries)} entries")
    print("by lang :", dict(Counter(e["lang"] for e in entries)))
    print("by model:", dict(Counter(e["model"] for e in entries)))
    print("by type :", dict(Counter(e["type"] for e in entries)))


if __name__ == "__main__":
    main()
