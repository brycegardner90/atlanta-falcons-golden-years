# 🏈 Atlanta Falcons: The Golden Years (2008–2016)

**Personal Fan Project | Tools: Python · SQLite · Tableau**

---

## The Story

I'm not really a football fan. I'm a Falcons fan. There's a difference.

Between 2008 and 2016, the Falcons went from a franchise coming off a dog-fighting scandal and a rookie quarterback nobody was sure about, to five playoff appearances, an MVP season, and one of the most gut-punch endings the NFL has ever produced. That nine-year stretch — the Matt Ryan era, more or less — is the version of this team I actually grew up watching. So I pulled the box scores and built the dashboard I wish existed back then.

There was only ever one place this project could end: **28-3.** Up 28-3 in the third quarter of Super Bowl LI, the Falcons let the Patriots score 25 unanswered points and lose in overtime — the largest blown lead in Super Bowl history. Everything else in this project — the win totals, the point differentials, the playoff heartbreaks that came before it — is context for how that team got there, and why it hurt so much when it fell apart.

---

## The Data Angle

This is a team-level analysis, not a player stat dump. I wanted the shape of the era — the rise, the playoff near-misses, the collapse, the rebuild, the peak — not a spreadsheet of individual box scores.

Data sources:
- **Wikipedia season pages** — win/loss records, points for/against, division rank, and playoff results for each season from 2008 to 2016
- **Manually verified game logs** — final scores for all eight playoff games the Falcons played in this window, cross-checked against final results
- **Super Bowl LI quarter-by-quarter scoring** — cumulative points for both teams by quarter, built specifically to visualize the collapse

Pro Football Reference blocks automated access, and the usual NFL data libraries (nfl_data_py, nflverse) were unreachable from my environment, so I built this on Wikipedia's season articles instead — cross-checked against known results before loading into SQLite. A `01_pull_wikipedia_standings.py` script is included that scrapes standings tables directly, though I treat it as a starting point rather than a drop-in replacement for the curated CSV — Wikipedia's table formatting has shifted before and could again.

**A note on the 28-3 chart:** the source data captures cumulative score at the end of each quarter, not the exact in-game moment. The Falcons' actual 28-3 lead happened with 8:31 left in the third quarter — by the time the quarter ended, New England had already answered with a field goal, making it 28-9. The dashboard includes an annotation calling this out directly so the chart doesn't imply something it can't show.

---

## Database Structure

Three tables built in SQLite (`falcons_golden_years.db`):

| Table | Rows | Description |
|-------|------|-------------|
| `seasons` | 9 | Win/loss record, PF/PA, point differential, head coach, playoff result, and era phase for each season 2008–2016 |
| `key_games` | 8 | Every playoff game in the window — date, round, opponent, score, result |
| `superbowl_li_quarters` | 5 | Cumulative Falcons/Patriots score by quarter (Q1–Q4, OT) for the Super Bowl LI collapse |

Each season is tagged with an **era phase** — Foundation (2008–09), Ascension (2010–11), Heartbreak I (2012), Freefall (2013–14), Rebuild (2015), and Golden Year (2016) — used to color the season-by-season chart and group the arc into chapters.

---

## Dashboard

**[View on Tableau Public](https://public.tableau.com/app/profile/bryce.gardner/viz/atlanta-falcons-golden-years/Dashboard1)**

One dashboard, three charts, stacked to tell the story top to bottom.

### 28-3
![28-3](screenshots/28-3_dashboard.png)

Cumulative score by quarter for Super Bowl LI. The Falcons line shoots up early and then goes flat — that plateau at 28 points *is* the collapse. New England's line keeps climbing until it crosses over in overtime. An annotation on the chart calls out the real 28-3 moment versus what the quarter-end data shows.

### The Arc
![The Arc](screenshots/the_arc_dashboard.png)

Point differential by season, colored by era phase. Eighty-five wins and fifty-nine losses across nine seasons, with two distinct peaks (2010 at +126, 2016 at +134) bracketing the 2013–14 Freefall (a combined –126). The 2016 bar is the tallest on the chart — the best point differential of the entire era, in the same season it all fell apart in February.

### Playoff Heartbreaks
![Playoff Heartbreaks](screenshots/playoff_heartbreaks_dashboard.png)

All eight playoff games from 2008–2016, margin of victory or defeat. Three losses in the negative double digits (including a 48–21 blowout in the 2010 Divisional round), followed by three straight wins to close out 2016 before the Super Bowl loss on the far right — shown in dark grey to set it apart from the red-and-grey win/loss pattern everywhere else.

---

## Key Numbers

- **Overall record (2008–2016):** 85–59, five playoff appearances
- **Best point differential:** +134 in 2016 (the Golden Year)
- **Worst point differential:** –90 in 2013 (the Freefall)
- **Playoff record:** 3–5, including three straight wins to open the 2016 postseason
- **The collapse:** Falcons led 28-3 with 8:31 left in the third quarter of Super Bowl LI; Patriots scored 25 unanswered points and won 34–28 in overtime — the largest blown lead in Super Bowl history

---

## Files in This Repository

| File | Description |
|------|--------------|
| `falcons_golden_years.db` | SQLite database — all 3 tables |
| `py/01_pull_wikipedia_standings.py` | Scrapes Wikipedia season pages for standings data (starting point, not authoritative) |
| `py/02_build_sqlite.py` | Builds the SQLite database from the curated CSVs |
| `csv/falcons_seasons_2008_2016.csv` | Season-level records, 2008–2016 |
| `csv/falcons_key_games.csv` | All 8 playoff games in the window |
| `csv/superbowl_li_quarters.csv` | Quarter-by-quarter cumulative score, Super Bowl LI |
| `atlanta-falcons-golden-years.twb` | Tableau workbook (3 sheets + 1 dashboard) |
| `screenshots/` | Dashboard screenshots |

---

## About This Project

This one's a departure from the business-data side of my portfolio — no company to analyze, no ROI to calculate. Just a fan who wanted to see nine years of a team he loves laid out in one place, data pulled and cleaned the same way I'd approach any other dataset. For the rest of my portfolio, including business analysis deep dives and other personal-hobby projects, visit my GitHub.

---

*Built by Bryce Gardner · [LinkedIn](https://linkedin.com/in/bryce-gardner-16a889183) · [GitHub](https://github.com/brycegardner90)*
