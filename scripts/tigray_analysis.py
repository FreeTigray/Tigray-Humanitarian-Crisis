"""
Tigray Humanitarian Crisis Analysis
===================================

Purpose
-------
Summarizes where displaced people are staying across Tigray's
administrative zones using IOM DTM site data. The ranked table and
bar chart produced here were used to check patterns before the zone-level
IDP map was built in QGIS.

Data and sources
----------------
- Displacement: IOM DTM Ethiopia Site Assessment Round 37 (July-August
  2024), via HDX. The 654 Tigray site records are stored in the
  IOM_R37_Tigray sheet of statistics/tableau/Tigray_Tableau_Data.xlsx,
  and this script totals them by zone. Western Tigray has no surveyed
  sites in this data, which does not mean zero displaced people there.
- Correction (December 2026): an earlier version used an IDP_Count
  column that mixed two measures. Western's figure counted people
  displaced FROM the zone, while the other zones counted people
  sheltering in them. That column and the IDPs-per-1,000 rate built on
  it were removed.
- Correction (December 2026): an earlier version also included zone
  indicators (population, food need, medical need, access constraints,
  health facility and market functionality). Those values could not be
  traced to a published source, so they were removed. The rebuilt zone
  indicators, from cited sources, are in
  statistics/Tigray_Zone_Indicators_Sourced.xlsx.

AI disclosure
-------------
AI tools provided guidance on Python code structure and debugging, and
on navigating QGIS.
The analyst selected the sources, produced all QGIS maps and spatial
analysis, and made the interpretation and conclusions.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

IOM_FILE = Path("statistics/tableau/Tigray_Tableau_Data.xlsx")
IOM_SHEET = "IOM_R37_Tigray"
CHART_DIR = Path("maps/charts")


# ---------------------------------------------------------------------------
# 1. Data
# ---------------------------------------------------------------------------
def load_iom_displacement() -> pd.DataFrame:
    """Total IOM DTM Round 37 site records by the zone where people are staying."""
    sites = pd.read_excel(IOM_FILE, sheet_name=IOM_SHEET)
    hosted = (
        sites.groupby("Zone", as_index=False)["IDPs (individuals)"]
        .sum()
        .rename(columns={"IDPs (individuals)": "IDPs_Hosted"})
        .sort_values("IDPs_Hosted", ascending=False)
    )
    total = hosted["IDPs_Hosted"].sum()
    hosted["Share_Pct"] = hosted["IDPs_Hosted"] / total * 100

    from_western = sites.loc[
        sites["Largest Group: Zone of Origin"] == "Western", "IDPs (individuals)"
    ].sum()

    print("\n--- IDPs HOSTED BY ZONE (IOM DTM ROUND 37, JULY-AUGUST 2024) ---")
    print(hosted.round(1))
    print(f"Total: {total:,} people in {len(sites)} sites")
    print(
        f"In sites where the largest group is from Western Tigray: "
        f"{from_western / total:.1%}"
    )
    return hosted


# ---------------------------------------------------------------------------
# 2. Chart
# ---------------------------------------------------------------------------
def make_chart(hosted: pd.DataFrame) -> None:
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    # Displacement: where people are staying (IOM DTM Round 37)
    ax = hosted.plot(x="Zone", y="IDPs_Hosted", kind="bar", color="#555555", legend=False)
    ax.set_title("IDPs Hosted by Zone (IOM DTM Round 37, July-August 2024)")
    ax.set_xlabel("Zone")
    ax.set_ylabel("Displaced people in surveyed sites")
    ax.figure.text(
        0.01, 0.01,
        "Source: IOM DTM Site Assessment Round 37. Western Tigray has no surveyed sites (not zero).",
        fontsize=7, color="gray",
    )
    plt.tight_layout()
    ax.figure.savefig(CHART_DIR / "idps_hosted_by_zone.png", dpi=200)
    plt.show()


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    hosted = load_iom_displacement()
    make_chart(hosted)
