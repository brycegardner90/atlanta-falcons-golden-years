"""
01_pull_wikipedia_standings.py

Scrapes team-level season standings (W-L-T, PF, PA, division rank) for the
Atlanta Falcons "Golden Years" (2008-2016) from Wikipedia season articles.

Each season's Wikipedia page includes an NFC South standings table with a
row for the Falcons formatted roughly as:
    Team | W | L | T | PCT | DIV | CONF | PF | PA | STK

This script pulls that row for each season and writes a clean CSV to
csv/seasons_scraped.csv. Cross-check the output against
csv/falcons_seasons_2008_2016.csv (the curated/verified version used
in the actual database) before trusting a rebuild off this file alone -
Wikipedia table formatting has changed before and may again.

Requires: requests, beautifulsoup4, pandas
    pip install requests beautifulsoup4 pandas
"""

import time
import pandas as pd
import requests

SEASONS = list(range(2008, 2017))
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; FalconsGoldenYearsProject/1.0)"}


def fetch_season_row(season: int) -> dict:
    """Pull the Falcons' row out of the NFC South standings table for a given season."""
    url = f"https://en.wikipedia.org/wiki/{season}_Atlanta_Falcons_season"
    resp = requests.get(url, headers=HEADERS, timeout=15)
    resp.raise_for_status()

    tables = pd.read_html(resp.text)

    for table in tables:
        # Flatten multi-index columns if present
        cols = [str(c) for c in table.columns]
        table.columns = cols

        # Look for a standings-shaped table that contains an Atlanta Falcons row
        falcons_rows = table[table.apply(
            lambda row: row.astype(str).str.contains("Atlanta Falcons").any(), axis=1
        )]

        if not falcons_rows.empty and any("PF" in c or "PCT" in c for c in cols):
            row = falcons_rows.iloc[0]
            return {
                "season": season,
                "raw_row": row.to_dict(),
            }

    print(f"  [!] Could not confidently locate standings row for {season}")
    return {"season": season, "raw_row": None}


def main():
    results = []
    for season in SEASONS:
        print(f"Fetching {season} season standings...")
        results.append(fetch_season_row(season))
        time.sleep(1)  # be polite to Wikipedia

    # This writes the raw matched rows for manual inspection/cleanup -
    # standings table column layout isn't fully consistent year to year,
    # so treat this as a starting point rather than a drop-in replacement
    # for csv/falcons_seasons_2008_2016.csv.
    out_df = pd.DataFrame(results)
    out_df.to_csv("csv/seasons_scraped_raw.csv", index=False)
    print("\nWrote csv/seasons_scraped_raw.csv - review and reconcile against "
          "csv/falcons_seasons_2008_2016.csv before using downstream.")


if __name__ == "__main__":
    main()
