"""Hard (deterministic) checks for the A1 poster.

Run from the repository root:

    uv run python docs/poster/check.py            # checks only
    uv run python docs/poster/check.py --renders  # checks + PNG previews for reviewers

Compiles docs/poster/poster.typ to docs/poster/poster.pdf and checks:

    compile     the build has no errors or warnings (a slot overflow is an error, see poster.typ)
    page        one page, A1 portrait (594 x 841 mm)
    fonts       every font is embedded; only the poster font and the math font are used
    layout      bands and gaps add up to the page height minus the margins
    slots       content fits every slot (reports how full each slot is)
    type        the type scale in design.json meets the agreed minimum sizes
    source      poster.typ takes sizes, colours and numbers from design.json / numbers.json
    figures     figures are up to date, drawn at the size of their slot, smallest font >= minimum
    contrast    text colours reach WCAG AA (4.5:1) on white
    numbers     every number printed on the poster appears in the preprint
    margins     nothing is printed in the 20 mm margin

Results go to docs/poster/build/check.json. Exit code 0 only when every check passes.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import re
import shutil
import subprocess
import sys
import zlib
from pathlib import Path

POSTER = Path(__file__).resolve().parent
ROOT = POSTER.parents[1]
BUILD = POSTER / "build"
RENDER = BUILD / "render"
SOURCE = POSTER / "poster.typ"
PDF = POSTER / "poster.pdf"
PREPRINT = [
    ROOT / "docs/paper/overleaf/preprint.tex",
    ROOT / "docs/paper/overleaf/tabela_serwisow.tex",
]
DESIGN = json.loads((POSTER / "design.json").read_text(encoding="utf-8"))
NUMBERS = json.loads((POSTER / "numbers.json").read_text(encoding="utf-8"))
FIG_REPORT = POSTER / "figures" / "report.json"
PT_PER_MM = 72 / 25.4
ALLOWED_FONTS = ("TeXGyreHeros", "NewCMMath")
FONTS = POSTER / DESIGN["font_dir"]

results: list[dict] = []


def record(name: str, ok: bool, detail: str = "", data: object = None) -> None:
    results.append(
        {
            "check": name,
            "ok": ok,
            "detail": detail,
            **({"data": data} if data is not None else {}),
        }
    )


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8"
    )


def typst(command: str, *args: str) -> subprocess.CompletedProcess:
    """Run typst with the poster fonts from the repository and no system fonts."""
    return run(
        ["typst", command, "--font-path", str(FONTS), "--ignore-system-fonts", *args]
    )


# ---------------------------------------------------------------------------
# PDF helpers (no third-party PDF library: inflate every stream and search the text)
# ---------------------------------------------------------------------------
def pdf_chunks(data: bytes) -> list[bytes]:
    chunks = [data]
    for m in re.finditer(rb"stream\r?\n", data):
        end = data.find(b"endstream", m.end())
        with contextlib.suppress(zlib.error):
            chunks.append(zlib.decompressobj().decompress(data[m.end() : end]))
    return chunks


def pdf_text(path: Path) -> str:
    """Text of the PDF: PDFKit (tools/pdftext.swift) on macOS, otherwise poppler's pdftotext."""
    if shutil.which("swift"):
        cmd = ["swift", str(POSTER / "tools" / "pdftext.swift"), str(path)]
    elif shutil.which("pdftotext"):
        cmd = ["pdftotext", "-enc", "UTF-8", str(path), "-"]
    else:
        raise RuntimeError("neither swift nor pdftotext is available")
    proc = subprocess.run(cmd, cwd=ROOT, capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.decode("utf-8", "replace").strip())
    return proc.stdout.decode("utf-8")


# ---------------------------------------------------------------------------
# Numbers
# ---------------------------------------------------------------------------
NUM = re.compile(r"\d+(?:[.,]\d+)*")
GROUPED = re.compile(r"(?<=\d)[    ](?=\d{3}(?!\d))")


def number_tokens(text: str) -> set[str]:
    return set(NUM.findall(GROUPED.sub("", text)))


def ambiguous_groups(text: str) -> dict[str, set[str]]:
    """Numbers joined across a space that may be a thousands separator or a gap between two
    numbers (axis ticks such as "80 100"), mapped to the separate numbers."""
    spaced = re.compile(NUM.pattern + r"(?:" + GROUPED.pattern + r"\d{3})+")
    return {
        GROUPED.sub("", m.group(0)): set(NUM.findall(m.group(0)))
        for m in spaced.finditer(text)
    }


def preprint_text() -> str:
    text = "\n".join(p.read_text(encoding="utf-8") for p in PREPRINT)
    text = (
        text.replace("{,}", ",")
        .replace("\\,", "")
        .replace("~", " ")
        .replace("\\%", "%")
    )
    return re.sub(r"(?<=\d)\\[;:!]?(?=\d)", "", text)


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------
def check_compile() -> bool:
    proc = typst("compile", "--root", str(POSTER), str(SOURCE), str(PDF))
    messages = (proc.stderr or "").strip()
    ok = proc.returncode == 0 and "warning" not in messages
    record("compile", ok, messages[-1500:] if messages else "ok")
    return proc.returncode == 0


def check_pdf() -> None:
    data = PDF.read_bytes()
    chunks = pdf_chunks(data)
    joined = b"\n".join(chunks)
    pages = len(re.findall(rb"/Type\s*/Page(?!s)", joined))
    boxes = {
        tuple(round(float(v) / PT_PER_MM, 1) for v in m.split())
        for m in re.findall(rb"/MediaBox\s*\[\s*([-\d.\s]+)\]", joined)
    }
    want = tuple(float(v) for v in DESIGN["page_mm"])
    sizes = [(b[2] - b[0], b[3] - b[1]) for b in boxes if len(b) == 4]
    page_ok = pages == 1 and any(
        abs(w - want[0]) < 0.5 and abs(h - want[1]) < 0.5 for w, h in sizes
    )
    record("page", page_ok, f"{pages} page(s), media boxes (mm): {sorted(sizes)}")

    fonts, missing = set(), []
    for m in re.finditer(rb"/Type\s*/FontDescriptor", joined):
        start = joined.rfind(b"<<", 0, m.start())
        end = joined.find(b">>", m.end())
        body = joined[start:end]
        name = re.search(rb"/FontName\s*/([^\s/>\[\]]+)", body)
        name_s = name.group(1).decode("latin-1").split("+")[-1] if name else "?"
        fonts.add(name_s)
        if not re.search(rb"/FontFile[23]?\b", body):
            missing.append(name_s)
    foreign = sorted(f for f in fonts if not f.startswith(ALLOWED_FONTS))
    ok = bool(fonts) and not missing and not foreign
    detail = f"fonts: {sorted(fonts)}"
    if missing:
        detail += f"; NOT embedded: {missing}"
    if foreign:
        detail += f"; unexpected fonts (fallback?): {foreign}"
    record("fonts", ok, detail)


def check_layout() -> None:
    bands = DESIGN["bands_mm"]
    total = sum(bands.values()) + DESIGN["gap_mm"] * (len(bands) - 1)
    usable = DESIGN["page_mm"][1] - 2 * DESIGN["margin_mm"]
    record(
        "layout",
        abs(total - usable) < 0.01,
        f"bands {bands} + gaps = {total:g} mm, page minus margins = {usable:g} mm",
    )


def check_slots() -> None:
    proc = typst(
        "eval",
        "query(<slot>).map(it => it.value)",
        "--in",
        str(SOURCE),
        "--root",
        str(POSTER),
        "--input",
        "measure=1",
    )
    if proc.returncode != 0:
        record("slots", False, proc.stderr.strip()[-800:])
        return
    slots = json.loads(proc.stdout)
    rows = [
        {
            "slot": s["name"],
            "need_mm": s["need_mm"],
            "have_mm": s["have_mm"],
            "fill": round(s["need_mm"] / s["have_mm"], 3),
        }
        for s in slots
    ]
    over = [r for r in rows if r["need_mm"] > r["have_mm"]]
    detail = "; ".join(
        f"{r['slot']} {r['need_mm']:g}/{r['have_mm']:g} mm" for r in rows
    )
    record("slots", not over, ("OVERFLOW: " if over else "") + detail, rows)


def check_type() -> None:
    t, mins, f = DESIGN["type_pt"], DESIGN["min_pt"], DESIGN["figure_pt"]
    problems = []
    for role in ("title", "heading", "body"):
        if t[role] < mins[role]:
            problems.append(f"{role} {t[role]} pt < {mins[role]} pt")
    problems += [
        f"type {k} {v} pt < {mins['any']} pt" for k, v in t.items() if v < mins["any"]
    ]
    problems += [
        f"figure {k} {v} pt < {mins['any']} pt" for k, v in f.items() if v < mins["any"]
    ]
    record("type", not problems, "; ".join(problems) or f"scale {t}, figures {f}")


def check_source() -> None:
    src = re.sub(r"//[^\n]*", "", SOURCE.read_text(encoding="utf-8"))
    rules = [
        (
            r"text\([^)]*?\bsize\s*:\s*[\d.]+\s*pt|text\(\s*[\d.]+\s*pt",
            'font size written as a literal; use T("...")',
        ),
        (
            r"text\([^)]*?\bsize\s*:\s*0?\.\d+\s*em|text\(\s*0?\.\d+\s*em",
            'font size below 1em; use T("...")',
        ),
        (
            r"\b(rgb|luma|cmyk|oklab|oklch)\(\s*\"",
            'colour literal; use C("...") from design.json',
        ),
        (r"\bscale\(", "scale() distorts font sizes"),
        (
            r"image\(\s*\"figures/[^\"]+\"\s*,[^)]*\b(width|height)\s*:",
            "figure scaled in Typst; change figures_mm",
        ),
        (r"#N\.\w+;", "„#N.klucz;” swallows the semicolon; use ci() or #(N.klucz)"),
    ]
    found = []
    for pattern, why in rules:
        for m in re.finditer(pattern, src):
            line = src.count("\n", 0, m.start()) + 1
            found.append(f"line {line}: {m.group(0)!r} ({why})")
    record("source", not found, "; ".join(found) or "ok")


def check_figures() -> dict:
    if not FIG_REPORT.exists():
        record(
            "figures",
            False,
            "figures/report.json missing: run `uv run python src/poster_figures.py`",
        )
        return {}
    report = json.loads(FIG_REPORT.read_text(encoding="utf-8"))
    problems = []
    if report.pop("_inputs", None) != figure_inputs_hash():
        problems.append(
            "figures are stale: design.json (figure settings) or the figure code changed since "
            "the last run; run `uv run python src/poster_figures.py`"
        )
    for name, (w, h) in DESIGN["figures_mm"].items():
        path = POSTER / "figures" / f"{name}.pdf"
        if name not in report or not path.exists():
            problems.append(f"{name}: not generated")
            continue
        rw, rh = report[name]["size_mm"]
        if abs(rw - w) > 0.2 or abs(rh - h) > 0.2:
            problems.append(f"{name}: {rw}x{rh} mm, slot {w}x{h} mm")
        if report[name]["min_font_pt"] < DESIGN["min_pt"]["any"]:
            problems.append(f"{name}: font {report[name]['min_font_pt']} pt")
    src = SOURCE.read_text(encoding="utf-8")
    for name in DESIGN["figures_mm"]:
        if f'"figures/{name}.pdf"' not in src:
            problems.append(f"{name}: not used in poster.typ")
    record(
        "figures",
        not problems,
        "; ".join(problems)
        or ", ".join(
            f"{k} {v['size_mm'][0]:g}x{v['size_mm'][1]:g} mm, min {v['min_font_pt']:g} pt"
            for k, v in report.items()
        ),
    )
    return report


def figure_inputs_hash() -> str:
    """Same fingerprint as src/poster_figures.py:inputs_hash()."""
    import hashlib

    keys = ("font", "font_dir", "colors", "figure_pt", "min_pt", "figures_mm")
    design = json.dumps({k: DESIGN[k] for k in keys}, sort_keys=True)
    code = (ROOT / "src/poster_figures.py").read_bytes() + (
        ROOT / "src/paper_figures.py"
    ).read_bytes()
    return hashlib.sha256(design.encode() + code).hexdigest()[:16]


def _luminance(hex_color: str) -> float:
    rgb = [int(hex_color.lstrip("#")[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def check_contrast() -> None:
    ratios = {
        name: round(1.05 / (_luminance(DESIGN["colors"][name]) + 0.05), 2)
        for name in DESIGN["text_colors"]
    }
    low = {k: v for k, v in ratios.items() if v < 4.5}
    record(
        "contrast",
        not low,
        f"contrast on white: {ratios}" + (f"; below 4.5: {low}" if low else ""),
    )


def check_numbers(fig_report: dict) -> None:
    preprint = preprint_text()
    have = number_tokens(preprint)
    quotes = NUMBERS.get("_quotes", {})
    problems = []
    for key, value in NUMBERS.items():
        if key.startswith("_"):
            continue
        if key in quotes:
            if quotes[key] not in preprint:
                problems.append(
                    f"numbers.json {key}: quote {quotes[key]!r} not in preprint"
                )
        elif not number_tokens(value) <= have:
            problems.append(f"numbers.json {key}={value!r} not in preprint")
    try:
        text = pdf_text(PDF)
    except RuntimeError as err:
        record("numbers", False, f"cannot extract PDF text: {err}")
        return
    (BUILD / "poster_text.txt").write_text(text, encoding="utf-8")
    figure_tokens = set()
    for fig in fig_report.values():
        for t in fig.get("texts", []):
            figure_tokens |= number_tokens(t)
    quoted = {NUMBERS[k] for k in quotes if k in NUMBERS}
    printed = number_tokens(text)
    known = have | figure_tokens | quoted
    groups = ambiguous_groups(text)
    # a joined number is fine when its separate parts are all known (e.g. ticks "80 100")
    unknown = sorted(
        t for t in printed - known if not (t in groups and groups[t] <= known)
    )
    if unknown:
        problems.append(f"printed on the poster but not in the preprint: {unknown}")
    broken = re.findall(r"\[\s*\d[\d,]*\s+\d[\d,]*\s*\]", GROUPED.sub("", text))
    if broken:
        problems.append(f"interval without separator: {broken}")
    record(
        "numbers",
        not problems,
        "; ".join(problems) or f"{len(printed)} distinct numbers, all in the preprint",
    )


def render(ppi: int, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    proc = typst(
        "compile", "--root", str(POSTER), str(SOURCE), str(out), "--ppi", str(ppi)
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr)
    return out


def check_margins() -> None:
    from PIL import Image

    ppi = 40
    img = Image.open(render(ppi, BUILD / "margins.png")).convert("L")
    w, h = img.size
    m = int(DESIGN["margin_mm"] / 25.4 * ppi) - 1
    px = img.load()
    bad = []
    for name, box in {
        "top": (0, 0, w, m),
        "bottom": (0, h - m, w, h),
        "left": (0, 0, m, h),
        "right": (w - m, 0, w, h),
    }.items():
        x0, y0, x1, y1 = box
        dark = sum(1 for x in range(x0, x1) for y in range(y0, y1) if px[x, y] < 245)
        if dark:
            bad.append(f"{name}: {dark} px")
    record(
        "margins",
        not bad,
        "; ".join(bad) or f"{DESIGN['margin_mm']} mm margins are empty",
    )


def renders() -> list[str]:
    """Previews for the reviewers: the whole poster at two distances and each band up close."""
    from PIL import Image

    RENDER.mkdir(parents=True, exist_ok=True)
    out = []
    for name, ppi in (("poster_far", 20), ("poster_mid", 55)):
        out.append(str(render(ppi, RENDER / f"{name}.png").relative_to(ROOT)))
    ppi = 110
    full = Image.open(render(ppi, BUILD / "full_110.png"))
    px_per_mm = ppi / 25.4
    y = DESIGN["margin_mm"]
    x0, x1 = 0, full.size[0]
    for i, (name, height) in enumerate(DESIGN["bands_mm"].items()):
        top = max(0, int((y - 4) * px_per_mm))
        bottom = min(full.size[1], int((y + height + 4) * px_per_mm))
        band = full.crop((x0, top, x1, bottom))
        if name in ("hero", "middle"):
            half = band.size[0] // 2
            for side, box in (
                ("left", (0, 0, half + 40, band.size[1])),
                ("right", (half - 40, 0, band.size[0], band.size[1])),
            ):
                path = RENDER / f"band{i + 1}_{name}_{side}.png"
                band.crop(box).save(path)
                out.append(str(path.relative_to(ROOT)))
        else:
            path = RENDER / f"band{i + 1}_{name}.png"
            band.save(path)
            out.append(str(path.relative_to(ROOT)))
        y += height + DESIGN["gap_mm"]
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--renders",
        action="store_true",
        help="also write PNG previews to build/render/",
    )
    args = parser.parse_args()
    BUILD.mkdir(parents=True, exist_ok=True)
    check_layout()
    check_type()
    check_source()
    check_contrast()
    fig_report = check_figures()
    if check_compile():
        check_pdf()
        check_slots()
        check_numbers(fig_report)
        check_margins()
    summary = {"ok": all(r["ok"] for r in results), "checks": results}
    for r in results:
        print(f"{'PASS' if r['ok'] else 'FAIL'}  {r['check']:<9} {r['detail']}")
    if args.renders and PDF.exists():
        try:
            summary["renders"] = renders()
        except RuntimeError as err:
            print(f"renders skipped: {str(err).strip().splitlines()[0]}")
    (BUILD / "check.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    if "renders" in summary:
        print("renders:", ", ".join(summary["renders"]))
    print("ALL PASS" if summary["ok"] else "SOME CHECKS FAILED")
    return 0 if summary["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
