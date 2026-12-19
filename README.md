# T20 World Cup 2024 — Cricket Analysis Dashboard

Power BI analysis of the ICC Men's T20 World Cup 2024, built from player, batting and bowling data.

![T20 Dashboard](screenshots/t20-dashboard.png)

## Contents

| Path | Description |
|---|---|
| `T20-dashboard.pbix` | Main Power BI dashboard (T20 World Cup 2024) |
| `screenshots/t20-dashboard.png` | Dashboard screenshot (Finishers view) |
| `screenshots/t20-openers.png` | Openers view screenshot |
| `screenshots/t20-middle-order.png` | Middle-order view screenshot |
| `screenshots/t20-all-rounders.png` | ALL-ROUNDERS view screenshot |
| `screenshots/t20-bowlers.png` | Bowlers view screenshot |
| `ex-1.pbix` | Power BI exercise file |
| `food.pbix` | Power BI exercise file |
| `script_files/script.py` | Builds `t20_wc_2024_all_players_positions.csv` (player, team, runs, batting position, role) |
| `script_files/bowling.py` | Builds `t20_wc_2024_bowling_stats.csv` (bowling figures, type, batting position) |
| `script_files/fill_styles_from_cricinfo_FIXED.py` | Scrapes ESPNcricinfo player profiles for batting/bowling styles |
| `dash-board_theme.json` | Power BI dashboard theme (Dark Blue Orange) |
| `backup/T20-dashboard-autosave-2026-02-20.pbix` | Earlier Power BI autosave copy of the dashboard |
| `source_data/` | Raw T20 World Cup 2024 source data (CSVs, JSON, preprocessing notebook, scraping scripts) |
| `T20_2024-records_csvfiles/` | Supporting record workbooks (see below) |
| `T20_2024-records_csvfiles/match_summary_2026-01-17.xlsx` | Match summary records |
| `T20_2024-records_csvfiles/t20_wc_2024_all_players_positions.xlsx` | All players with positions |
| `T20_2024-records_csvfiles/t20_wc_2024_bowling_stats.xlsx` | Bowling stats |
| `T20_2024-records_csvfiles/t20_wc_players.xlsx` | Player list |
| `t20_wc_2024_bowling_stats1.xlsx` | Bowling stats workbook |

## Requirements

- Python 3.10+
- `pandas`, `requests`, `beautifulsoup4`, `openpyxl` (for the scripts)
- Power BI Desktop (to open the `.pbix` files)

## Usage

```bash
pip install pandas requests beautifulsoup4 openpyxl
cd script_files
python script.py
python bowling.py
```

`fill_styles_from_cricinfo_FIXED.py` expects `t20_wc_2024_players_with_img_urls.csv` in the same directory and writes `t20_wc_2024_players_with_styles_filled.csv`.

Open `T20-dashboard.pbix` in Power BI Desktop to view the dashboard.
