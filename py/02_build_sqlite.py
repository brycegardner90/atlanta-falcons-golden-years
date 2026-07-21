"""
02_build_sqlite.py

Builds falcons_golden_years.db from the curated CSVs in csv/:
    - falcons_seasons_2008_2016.csv   (season-level record, PF/PA, era phase)
    - falcons_key_games.csv           (playoff games across the era)
    - superbowl_li_quarters.csv       (quarter-by-quarter score progression
                                        for the Super Bowl LI collapse)

Run from the project root:
    python py/02_build_sqlite.py

Rebuilds are destructive - existing tables are dropped and recreated each run.
"""

import csv
import sqlite3
from pathlib import Path

DB_PATH = Path("falcons_golden_years.db")
CSV_DIR = Path("csv")

SEASONS_SCHEMA = """
CREATE TABLE seasons (
    season INTEGER PRIMARY KEY,
    wins INTEGER,
    losses INTEGER,
    ties INTEGER,
    division_rank TEXT,
    points_for INTEGER,
    points_against INTEGER,
    point_diff INTEGER,
    head_coach TEXT,
    playoff_result TEXT,
    notable_awards TEXT,
    era_phase TEXT
)
"""

KEY_GAMES_SCHEMA = """
CREATE TABLE key_games (
    game_date TEXT,
    season INTEGER,
    round TEXT,
    opponent TEXT,
    team_score INTEGER,
    opponent_score INTEGER,
    result TEXT,
    notes TEXT
)
"""

SB_QUARTERS_SCHEMA = """
CREATE TABLE superbowl_li_quarters (
    quarter TEXT,
    falcons_points INTEGER,
    patriots_points INTEGER,
    falcons_cumulative INTEGER,
    patriots_cumulative INTEGER
)
"""

TABLES = {
    "seasons": (SEASONS_SCHEMA, "falcons_seasons_2008_2016.csv",
                ["season", "wins", "losses", "ties", "division_rank", "points_for",
                 "points_against", "point_diff", "head_coach", "playoff_result",
                 "notable_awards", "era_phase"]),
    "key_games": (KEY_GAMES_SCHEMA, "falcons_key_games.csv",
                  ["game_date", "season", "round", "opponent", "team_score",
                   "opponent_score", "result", "notes"]),
    "superbowl_li_quarters": (SB_QUARTERS_SCHEMA, "superbowl_li_quarters.csv",
                               ["quarter", "falcons_points", "patriots_points",
                                "falcons_cumulative", "patriots_cumulative"]),
}


def load_csv_rows(path: Path, cols: list[str]) -> list[tuple]:
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return [tuple(row[c] for c in cols) for row in reader]


def main():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    for table_name, (schema, csv_name, cols) in TABLES.items():
        cur.execute(f"DROP TABLE IF EXISTS {table_name}")
        cur.execute(schema)

        rows = load_csv_rows(CSV_DIR / csv_name, cols)
        placeholders = ",".join(["?"] * len(cols))
        cur.executemany(f"INSERT INTO {table_name} VALUES ({placeholders})", rows)
        print(f"Loaded {len(rows)} rows into {table_name}")

    conn.commit()

    # quick sanity check
    print("\n--- seasons ---")
    for row in cur.execute("SELECT season, wins, losses, point_diff, era_phase FROM seasons ORDER BY season"):
        print(row)

    conn.close()
    print(f"\nBuilt {DB_PATH}")


if __name__ == "__main__":
    main()
