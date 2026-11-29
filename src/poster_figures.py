"""Figures and numbers for the A1 poster (docs/poster/poster.typ).

Run from the repository root:

    uv run python src/poster_figures.py

The computation is the one in src/paper_figures.py (same seeds, same order of random draws), so
every number equals the one in the preprint. Writes:

    docs/poster/figures/hero.pdf     rate of flagged texts per site, 2020–2022 vs 2023–2025 (37 sites)
    docs/poster/figures/auc.pdf      AUC on Śmigiel vs on the gold set, five detectors
    docs/poster/figures/yearly.pdf   rate of flagged texts by year, constant panel of 16 sites
    docs/poster/figures/report.json  size, smallest font and all text of each figure (for check.py)
    docs/poster/numbers.json         every number the poster text quotes, in Polish format

Sizes, colours and font sizes come from docs/poster/design.json. Each figure is drawn at its
final printed size and poster.typ includes it without scaling, so font sizes in points are the
printed sizes. A glyph missing from the poster font is an error, not a silent fallback.
"""

from __future__ import annotations

import hashlib
import json
import sys
import warnings
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.text import Text  # noqa: E402
from matplotlib.ticker import FuncFormatter, MultipleLocator  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paper_figures as P  # noqa: E402

ROOT = P.ROOT
POSTER = ROOT / "docs" / "poster"
FIGS = POSTER / "figures"
DESIGN = json.loads((POSTER / "design.json").read_text(encoding="utf-8"))
MM = 1 / 25.4

COLORS = DESIGN["colors"]
INK, MUTED, ACCENT = COLORS["ink"], COLORS["muted"], COLORS["accent"]
BEFORE, RULE, FAINT = COLORS["before"], COLORS["rule"], COLORS["faint"]
FS = DESIGN["figure_pt"]
MIN_PT = DESIGN["min_pt"]["any"]
ROLE_STABLE, ROLE_CANDIDATE, ROLE_OTHER = "stable", "candidate", "other"
# π_min assumes the detector finds every AI text; the pooled result is a two-sided 95% interval
TPR_BOUND = 1.0
POOLED_CI = (2.5, 97.5)


def inputs_hash() -> str:
    """Fingerprint of everything that shapes the figures; check.py compares it with report.json."""
    keys = ("font", "colors", "figure_pt", "min_pt", "figures_mm")
    design = json.dumps({k: DESIGN[k] for k in keys}, sort_keys=True)
    code = (
        Path(__file__).read_bytes() + (ROOT / "src" / "paper_figures.py").read_bytes()
    )
    return hashlib.sha256(design.encode() + code).hexdigest()[:16]


# ---------------------------------------------------------------------------
# Formatting
# ---------------------------------------------------------------------------
def pl(value: float, decimals: int = 1) -> str:
    """Polish decimal format: 29,8. Thousands grouped with a narrow no-break space."""
    text = f"{value:,.{decimals}f}"
    return text.replace(",", " ").replace(".", ",")


def pct(share: float, decimals: int = 1) -> str:
    return pl(100 * share, decimals)


def set_style() -> None:
    mpl.rcParams.update(
        {
            "font.family": DESIGN["font"],
            "font.size": FS["tick"],
            "axes.labelsize": FS["label"],
            "xtick.labelsize": FS["tick"],
            "ytick.labelsize": FS["tick"],
            "legend.fontsize": FS["legend"],
            "pdf.fonttype": 42,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "savefig.facecolor": "white",
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": INK,
            "axes.labelcolor": INK,
            "axes.linewidth": 1.4,
            "xtick.color": INK,
            "ytick.color": INK,
            "xtick.labelcolor": INK,
            "ytick.labelcolor": INK,
            "xtick.major.width": 1.4,
            "ytick.major.width": 1.4,
            "xtick.major.size": 7,
            "ytick.major.size": 7,
            "xtick.major.pad": 6,
            "ytick.major.pad": 8,
            "legend.frameon": False,
            "legend.handletextpad": 0.4,
            "legend.columnspacing": 1.6,
            "legend.borderaxespad": 0.0,
            "mathtext.fontset": "custom",
            "mathtext.rm": DESIGN["font"],
            "mathtext.it": f"{DESIGN['font']}:italic",
            "mathtext.cal": DESIGN["font"],
        }
    )


def new_figure(name: str) -> tuple[plt.Figure, float, float]:
    w, h = DESIGN["figures_mm"][name]
    return plt.figure(figsize=(w * MM, h * MM)), w, h


def place_axes(
    fig: plt.Figure,
    w: float,
    h: float,
    left: float,
    right: float,
    top: float,
    bottom: float,
) -> plt.Axes:
    """Axes placed by margins in millimetres."""
    return fig.add_axes(
        (left / w, bottom / h, 1 - (left + right) / w, 1 - (top + bottom) / h)
    )


def max_label_width_mm(fig: plt.Figure, labels: list[Text]) -> float:
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    return max(t.get_window_extent(renderer).width for t in labels) / fig.dpi * 25.4


def save(fig: plt.Figure, name: str, report: dict) -> None:
    texts = [t for t in fig.findobj(Text) if t.get_visible() and t.get_text().strip()]
    smallest = min(t.get_fontsize() for t in texts)
    if smallest < MIN_PT:
        raise SystemExit(f"{name}: font {smallest} pt is below the {MIN_PT} pt minimum")
    # nothing drawn may stick out of the figure (a clipped axis title looks like a print error);
    # the tight bbox holds only drawn artists, not hidden tick labels outside the axis range
    fig.canvas.draw()
    tb = fig.get_tightbbox(fig.canvas.get_renderer())
    W, H = fig.get_size_inches()
    out_mm = max(-tb.x0, tb.x1 - W, -tb.y0, tb.y1 - H) * 25.4
    if out_mm > 0.3:
        raise SystemExit(f"{name}: content extends {out_mm:.1f} mm beyond the figure")
    FIGS.mkdir(parents=True, exist_ok=True)
    path = FIGS / f"{name}.pdf"
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        fig.savefig(path, metadata={"Creator": "src/poster_figures.py"})
    missing = [str(w.message) for w in caught if "missing from font" in str(w.message)]
    if missing:
        raise SystemExit(f"{name}: glyph missing from {DESIGN['font']}: {missing[0]}")
    w, h = (round(v / MM, 2) for v in fig.get_size_inches())
    report[name] = {
        "size_mm": [w, h],
        "min_font_pt": smallest,
        "texts": sorted({t.get_text() for t in texts}),
    }
    plt.close(fig)
    print(
        f"wrote {path.relative_to(ROOT)}  ({w:g} x {h:g} mm, smallest font {smallest:g} pt)"
    )


# ---------------------------------------------------------------------------
# Results needed beyond paper_figures.Analysis
# ---------------------------------------------------------------------------
def roles(A: P.Analysis) -> tuple[dict[str, str], int, int]:
    """Stable mass sites (mass in every robustness variant), candidates (mass in the main analysis
    but not in every variant), the number of variants and the number of S1 sites mass in any variant."""
    grid = A.robustness()
    mass = grid.isin(P.CATEGORIES[:2])
    main_mass = A.domains.index[A.domains["grupa"].isin(P.CATEGORIES[:2])]
    out = {d: ROLE_STABLE if mass.loc[d].all() else ROLE_CANDIDATE for d in main_mass}
    s1_any = int(sum(mass.loc[d].any() for d in mass.index if A.stratum_of[d] == "S1"))
    return out, grid.shape[1], s1_any


def overall(
    A: P.Analysis, domains: list[str] | None = None, seed: int = P.SEED
) -> dict[str, float]:
    """Composition-adjusted pooled share (main-results.ipynb, cell 27), optionally for a subset of sites."""
    rates = A.domain_rates(A.flags_main)
    if domains is not None:
        rates = rates.loc[sorted(domains)]
    n1, k1, b = rates["n1"].to_numpy(), rates["k1"].to_numpy(), rates["b"].to_numpy()

    def estimate(idx, tpr_value):
        base = (n1[idx] * b[idx]).sum(axis=-1) / n1[idx].sum(axis=-1)
        rate = k1[idx].sum(axis=-1) / n1[idx].sum(axis=-1)
        return (
            base,
            rate,
            P.share(rate, base, TPR_BOUND),
            P.share(rate, base, tpr_value),
        )

    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(rates), (P.N_BOOT, len(rates)))
    tpr_draws = P.draw_rate(A.k_tpr, A.n_tpr, rng)
    base, rate, p_min, p_gold = estimate(np.arange(len(rates)), A.k_tpr / A.n_tpr)
    _, _, b_min, b_gold = estimate(idx, tpr_draws)
    lo_min, hi_min = np.percentile(b_min, POOLED_CI)
    lo_gold, hi_gold = np.percentile(b_gold, POOLED_CI)
    return {
        "base": float(base),
        "rate": float(rate),
        "pi_min": float(p_min),
        "pi_min_low": lo_min,
        "pi_min_high": hi_min,
        "pi_gold": float(p_gold),
        "pi_gold_low": lo_gold,
        "pi_gold_high": hi_gold,
    }


# ---------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------
def fig_hero(A: P.Analysis, role: dict[str, str], report: dict) -> None:
    """Dumbbell: rate of flagged texts in each comparable site before and after ChatGPT; the
    labels at the stable mass sites give the share of AI texts after the correction."""
    d = A.domains.sort_values("nadwyżka", ascending=False)
    n = len(d)
    n_above = int((d["nadwyżka"] > A.delta).sum())
    fig, w, h = new_figure("hero")
    top, bottom, right = 44.0, 26.0, 4.0
    ax = place_axes(fig, w, h, 100, right, top, bottom)
    y = np.arange(n)[::-1]
    xmax = 45
    for i in range(n):
        if i % 2:
            ax.axhspan(y[i] - 0.5, y[i] + 0.5, color=FAINT, lw=0, zorder=0)
    # grid line only at 10: one at 20 would read as the 20% mass threshold, which applies to the
    # share, not to this rate; none at 30 and 40 (they would cut the labels of the dashed line);
    # ticks stay
    for x in (10,):
        ax.axvline(x, color=RULE, lw=0.9, zorder=0.5)
    for yi, (domain, row) in zip(y, d.iterrows(), strict=True):
        b, r = 100 * row["b"], 100 * row["r"]
        kind = role.get(domain, ROLE_OTHER)
        ax.plot([b, r], [yi, yi], color=RULE, lw=4.0, solid_capstyle="round", zorder=2)
        ax.plot(b, yi, "o", ms=9, mfc=BEFORE, mec=BEFORE, zorder=3)
        if kind == ROLE_STABLE:
            style = dict(mfc=ACCENT, mec=ACCENT, mew=0)
        elif kind == ROLE_CANDIDATE:
            style = dict(mfc="white", mec=ACCENT, mew=2.8)
        else:
            style = dict(mfc=INK, mec=INK, mew=0)
        ax.plot(r, yi, "o", ms=12.5, zorder=4, **style)
        if kind == ROLE_STABLE:
            # the share after the correction, as on the cards, not the rate r on the axis
            if row["grupa"] == P.CATEGORIES[0]:
                share = f"≥ {pct(row['π_min low'])}%"
            else:
                share = f"≈ {pct(row['π_gold'], 0)}%"
            share_text = ax.text(
                r + 1.1,
                yi,
                share,
                va="center",
                ha="left",
                fontsize=FS["note"],
                color=ACCENT,
                fontweight="bold",
                zorder=5,
            )
            if row["grupa"] != P.CATEGORIES[0]:
                # π_gold holds only at the sensitivity measured on the rewrites (same words as the card)
                ax.annotate(
                    " (szacunek warunkowy)",
                    xy=(1, 0.5),
                    xycoords=share_text,
                    va="center",
                    ha="left",
                    fontsize=FS["note"],
                    color=MUTED,
                    zorder=5,
                )
    # drift margin: sites below the line changed no more than sites change without AI
    split = y[n_above - 1] - 0.5
    ax.axhline(split, color=MUTED, lw=1.6, ls=(0, (5, 3)), zorder=1)
    delta = pl(100 * A.delta)
    ax.text(
        xmax - 0.4,
        split + 0.32,
        f"nadwyżka > {delta} pp: {n_above} serwisów",
        ha="right",
        va="bottom",
        fontsize=FS["note"],
        color=MUTED,
        zorder=5,
    )
    ax.text(
        xmax - 0.4,
        split - 0.32,
        f"nadwyżka ≤ {delta} pp: {n - n_above} serwisów,",
        ha="right",
        va="top",
        fontsize=FS["note"],
        color=MUTED,
        zorder=5,
    )
    ax.text(
        xmax - 0.4,
        split - 1.42,
        "zmiana jak w latach bez AI",
        ha="right",
        va="top",
        fontsize=FS["note"],
        color=MUTED,
        zorder=5,
    )
    # rows pap.pl to lelum.pl, right of their dots (all below 18%)
    ax.text(
        20.6,
        y[2],
        "Czerwone liczby: udział tekstów AI\n"
        "po poprawce (krok 4). Kolor kropek:\n"
        "reguła z ramki „Masowo” obok.",
        ha="left",
        va="top",
        fontsize=FS["note"],
        color=MUTED,
        linespacing=1.25,
        zorder=5,
    )
    # rows money.pl to dziennikwschodni.pl, right of their dots (all below 17%); the sentence is
    # the preprint's on the 12 sites above the drift margin that are not mass
    ax.text(
        20.6,
        y[8],
        "Czarne nad linią: udział tekstów AI\n"
        "niepewny, dane nie oddzielają\n"
        "kilku procent od kilkudziesięciu.",
        ha="left",
        va="top",
        fontsize=FS["note"],
        color=MUTED,
        linespacing=1.25,
        zorder=5,
    )
    ax.set_xlim(0, xmax)
    ax.set_ylim(-0.6, n - 0.4)
    ax.set_xticks(range(0, 41, 10))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f}"))
    ax.set_xlabel("odsetek tekstów oznaczonych przez detektor [%]")
    ax.spines["bottom"].set_bounds(0, 40)
    ax.set_yticks(y, list(d.index))
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    for label, domain in zip(ax.get_yticklabels(), d.index, strict=True):
        if A.stratum_of[domain] == "S1":
            label.set_fontweight("bold")
    # put the axes right of the longest site name
    left = max_label_width_mm(fig, ax.get_yticklabels()) + 6
    ax.set_position(
        (left / w, bottom / h, 1 - (left + right) / w, 1 - (top + bottom) / h)
    )
    handles = [
        Line2D(
            [],
            [],
            marker="o",
            ls="none",
            ms=9,
            mfc=BEFORE,
            mec=BEFORE,
            label="$b$: 2020–2022 (przed ChatGPT)",
        ),
        Line2D(
            [],
            [],
            marker="o",
            ls="none",
            ms=12.5,
            mfc=INK,
            mec=INK,
            label="$r$: 2023–2025",
        ),
        Line2D(
            [],
            [],
            marker="o",
            ls="none",
            ms=12.5,
            mfc=ACCENT,
            mec=ACCENT,
            label="masowy we wszystkich wariantach",
        ),
        Line2D(
            [],
            [],
            marker="o",
            ls="none",
            ms=12.5,
            mfc="white",
            mec=ACCENT,
            mew=2.8,
            label="kandydat: masowy w analizie głównej",
        ),
    ]
    fig.legend(
        handles=handles,
        loc="upper left",
        bbox_to_anchor=(2 / w, 1 - 1.5 / h),
        ncols=2,
        fontsize=FS["legend"],
        handlelength=1.0,
        columnspacing=2.0,
        labelspacing=0.5,
    )
    fig.text(
        2 / w,
        1 - (top - 4) / h,
        f"{n} serwisów z co najmniej {P.MIN_N} tekstami w obu okresach; pogrubione: największe (S1)",
        ha="left",
        va="bottom",
        fontsize=FS["note"],
        color=MUTED,
    )
    save(fig, "hero", report)


AUC_ROWS = [
    ("pangram", "Pangram EditLens"),
    ("binoculars", "Binoculars"),
    ("fdgpt_observer", "Fast-DetectGPT (bazowy)"),
    ("fdgpt_performer", "Fast-DetectGPT (instrukcyjny)"),
    ("logppl_observer", "perplexity (dla porównania)"),
]


def fig_auc(A: P.Analysis, report: dict) -> None:
    fig, w, h = new_figure("auc")
    top, bottom, right = 20.0, 27.0, 12.0
    ax = place_axes(fig, w, h, 110, right, top, bottom)
    y = np.arange(len(AUC_ROWS))[::-1]
    for yi, (key, _) in zip(y, AUC_ROWS, strict=True):
        s = P.SMIGIEL_AUC[key]
        g, lo, hi = A.gold_auc[key]
        ax.plot([s, g], [yi, yi], color=RULE, lw=5, solid_capstyle="butt", zorder=1)
        ax.hlines(yi, lo, hi, color=INK, lw=2.4, zorder=2)
        ax.plot(s, yi, "o", ms=13, mfc="white", mec=MUTED, mew=2.6, zorder=3)
        ax.plot(g, yi, "o", ms=13, mfc=INK, mec=INK, zorder=3)
    ax.axvline(0.5, color=MUTED, lw=1.6, ls=(0, (1.5, 2.5)), zorder=0)
    ax.text(
        0.506,
        y.max() + 0.62,
        "0,5 = rzut monetą",
        ha="left",
        va="center",
        fontsize=FS["note"],
        color=MUTED,
    )
    ax.set_xlim(0.4, 1.0)
    ax.set_ylim(y.min() - 0.55, y.max() + 0.95)
    ax.xaxis.set_major_locator(MultipleLocator(0.1))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: pl(v, 1)))
    ax.set_xlabel("AUC: odróżnianie tekstów AI od ludzkich")
    ax.set_yticks(y, [label for _, label in AUC_ROWS])
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.get_yticklabels()[0].set_fontweight("bold")
    left = max_label_width_mm(fig, ax.get_yticklabels()) + 6
    ax.set_position(
        (left / w, bottom / h, 1 - (left + right) / w, 1 - (top + bottom) / h)
    )
    handles = [
        Line2D(
            [],
            [],
            marker="o",
            ls="none",
            ms=13,
            mfc="white",
            mec=MUTED,
            mew=2.6,
            label="Śmigiel (PolEval 2025)",
        ),
        Line2D(
            [],
            [],
            marker="o",
            ls="-",
            lw=2.4,
            ms=13,
            color=INK,
            label="nasze przeróbki newsów (95% CI)",
        ),
    ]
    fig.legend(
        handles=handles,
        loc="upper left",
        bbox_to_anchor=(2 / w, 1 - 1.0 / h),
        ncols=2,
        fontsize=FS["legend"],
        handlelength=1.4,
        columnspacing=2.0,
    )
    save(fig, "auc", report)


def fig_yearly(A: P.Analysis, report: dict) -> None:
    t = A.rate_by_year(A.flags_main, A.data["domain"].isin(A.balanced))
    fig, w, h = new_figure("yearly")
    ax = place_axes(fig, w, h, 26, 6, 16, 16)
    fig.text(
        2 / w,
        1 - 1.5 / h,
        f"Stały skład {len(A.balanced)} serwisów: wzrost od 2024 r.",
        ha="left",
        va="top",
        fontsize=FS["label"],
        color=INK,
    )
    years = t.index.to_numpy()
    rate = 100 * t["odsetek"].to_numpy()
    ax.axvline(2022.5, color=MUTED, lw=1.4, zorder=0)
    ax.text(
        2022.58, 12.9, "ChatGPT", ha="left", va="top", fontsize=FS["note"], color=MUTED
    )
    ax.axhline(100 * P.MAIN_FPR, color=MUTED, lw=1.6, ls=(0, (1.5, 2.5)), zorder=0)
    ax.text(
        2025.2,
        100 * P.MAIN_FPR - 0.35,
        "FPR 5%",
        ha="left",
        va="top",
        fontsize=FS["note"],
        color=MUTED,
    )
    ax.plot(years, rate, color=RULE, lw=3, zorder=1)
    for x, v, lo, hi in zip(years, rate, 100 * t["low"], 100 * t["high"], strict=True):
        color = BEFORE if x <= 2022 else INK
        ax.vlines(x, lo, hi, color=color, lw=2.2, zorder=2)
        ax.plot(x, v, "o", ms=11, color=color, zorder=3)
    # each value centred above its own whisker, so it cannot be read as the neighbouring year's
    for x in (2024, 2025):
        v = 100 * t.loc[x, "odsetek"]
        hi = 100 * t.loc[x, "high"]
        ax.text(
            x,
            hi + 0.3,
            f"{pl(v)}%",
            ha="center",
            va="bottom",
            fontsize=FS["note"],
            color=INK,
        )
    ax.text(
        2026.35,
        0.4,
        "wąsy: 95% CI",
        ha="right",
        va="bottom",
        fontsize=FS["note"],
        color=MUTED,
    )
    ax.set_xlim(2019.5, 2026.4)
    ax.spines["bottom"].set_bounds(2019.5, 2025.5)
    ax.set_xticks(range(2020, 2026), [str(y) for y in range(2020, 2026)])
    ax.tick_params(axis="x", length=0)
    ax.set_ylim(0, 13)
    ax.yaxis.set_major_locator(MultipleLocator(4))
    ax.set_ylabel("oznaczone [%]")
    save(fig, "yearly", report)


# ---------------------------------------------------------------------------
# Numbers quoted in the poster text
# ---------------------------------------------------------------------------
def numbers(A: P.Analysis, role: dict[str, str], n_variants: int, s1_any: int) -> dict:
    d = A.domains
    zmn, gon = d.loc["zmianynaziemi.pl"], d.loc["goniec.pl"]
    s1 = [x for x in d.index if A.stratum_of[x] == "S1"]
    allm = overall(A)
    s1m = overall(A, s1)
    panel = A.rate_by_year(A.flags_main, A.data["domain"].isin(A.balanced))
    stable = sorted(x for x, r in role.items() if r == ROLE_STABLE)
    candidates = sorted(x for x, r in role.items() if r == ROLE_CANDIDATE)
    assert stable == ["goniec.pl", "zmianynaziemi.pl"], stable
    assert candidates == ["elblag.net", "nczas.com", "pap.pl"], candidates
    bielik = ["binoculars", "fdgpt_observer", "fdgpt_performer"]
    gold_bielik = [A.gold_auc[k][0] for k in bielik]
    smigiel_bielik = [P.SMIGIEL_AUC[k] for k in bielik]
    out = {
        "n_articles": pl(len(A.data), 0),
        "n_sites": str(A.data["domain"].nunique()),
        "n_comparable": str(len(d)),
        "n_s1": str(len(s1)),
        "n_s1_mass": str(sum(1 for x in s1 if x in role)),
        "n_s1_mass_any_variant": str(s1_any),
        "n_stable": str(len(stable)),
        "n_candidates": str(len(candidates)),
        "n_variants": str(n_variants),
        "mass_share": pl(100 * P.MASS_SHARE, 0),
        "fpr": pl(100 * P.MAIN_FPR, 0),
        "tpr": pl(100 * A.k_tpr / A.n_tpr, 0),
        "tpr_bound": pl(100 * TPR_BOUND, 0),
        "n_gold": str(A.n_tpr),
        "delta": pl(100 * A.delta),
        "drift_pctl": pl(100 * P.PLACEBO_Q, 0),
        "ci_level": pl(POOLED_CI[1] - POOLED_CI[0], 0),
        # a site is mass when the lower end of its 5th-95th percentile interval reaches 20%:
        # a one-sided 95% bound, not the two-sided 95% of the pooled result (ci_level)
        "site_conf": pl(100 - P.DOMAIN_CI[0], 0),
        "n_above_delta": str(int((d["nadwyżka"] > A.delta).sum())),
        "zmn_b": pct(zmn["b"]),
        "zmn_r": pct(zmn["r"]),
        "zmn_pi_min": pct(zmn["π_min"]),
        "zmn_pi_min_low": pct(zmn["π_min low"]),
        "zmn_pi_min_high": pct(zmn["π_min high"]),
        "gon_b": pct(gon["b"]),
        "gon_r": pct(gon["r"]),
        "gon_pi_gold": pct(gon["π_gold"], 0),
        "gon_pi_gold_low": pct(gon["π_gold low"], 0),
        "gon_pi_gold_high": pct(gon["π_gold high"], 0),
        "gon_pi_min": pct(gon["π_min"]),
        "gon_pi_min_low": pct(gon["π_min low"]),
        "all_pi_min": pct(allm["pi_min"]),
        "all_pi_min_low": pct(allm["pi_min_low"]),
        "all_pi_min_high": pct(allm["pi_min_high"]),
        "all_pi_gold": pct(allm["pi_gold"]),
        "all_pi_gold_low": pct(allm["pi_gold_low"]),
        "all_pi_gold_high": pct(allm["pi_gold_high"]),
        "s1_pi_min": pct(s1m["pi_min"]),
        "s1_pi_min_low": pct(s1m["pi_min_low"]),
        "s1_pi_min_high": pct(s1m["pi_min_high"]),
        "panel_n": str(len(A.balanced)),
        "panel_2023": pct(panel.loc[2023, "odsetek"]),
        "panel_2024": pct(panel.loc[2024, "odsetek"]),
        "panel_2025": pct(panel.loc[2025, "odsetek"]),
        "auc_pangram_gold": pl(A.gold_auc["pangram"][0], 2),
        "auc_pangram_smigiel": pl(P.SMIGIEL_AUC["pangram"], 2),
        "auc_bielik_gold_min": pl(min(gold_bielik), 2),
        "auc_bielik_gold_max": pl(max(gold_bielik), 2),
        "auc_bielik_smigiel_min": pl(min(smigiel_bielik), 2),
        "auc_bielik_smigiel_max": pl(max(smigiel_bielik), 2),
    }
    # numbers the preprint writes in words; check.py looks for the quote instead of the digits
    out["_quotes"] = {"n_variants": "dziewięć wariantów"}
    return out


def main() -> None:
    set_style()
    A = P.analysis()
    role, n_variants, s1_any = roles(A)
    report: dict = {}
    fig_hero(A, role, report)
    fig_auc(A, report)
    fig_yearly(A, report)
    report["_inputs"] = inputs_hash()
    (FIGS / "report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    nums = numbers(A, role, n_variants, s1_any)
    (POSTER / "numbers.json").write_text(
        json.dumps(nums, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"wrote {(POSTER / 'numbers.json').relative_to(ROOT)} ({len(nums) - 1} numbers)"
    )


if __name__ == "__main__":
    main()
