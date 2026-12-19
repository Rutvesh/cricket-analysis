import pandas as pd
import requests, urllib.parse, re, time
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0"}

def get_first_profile_url(player_name: str) -> str | None:
    search_url = "https://www.espncricinfo.com/search?q=" + urllib.parse.quote(player_name)
    r = requests.get(search_url, headers=HEADERS, timeout=30)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    for a in soup.select("a[href]"):
        href = a["href"]
        if "/cricketers/" in href:
            return "https://www.espncricinfo.com" + href if href.startswith("/") else href
    return None

def parse_styles(profile_url: str) -> tuple[str|None, str|None]:
    r = requests.get(profile_url, headers=HEADERS, timeout=30)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    txt = soup.get_text(" ", strip=True)
    # Works on most Cricinfo profiles
    bat = None
    bowl = None
    m = re.search(r"Batting Style\s*([A-Za-z ]+?Bat)", txt)
    if m: bat = m.group(1).strip()
    m = re.search(r"Bowling Style\s*([A-Za-z0-9\- ]+?)(?:Playing Role|$)", txt)
    if m: bowl = m.group(1).strip()
    return bat, bowl

df = pd.read_csv("t20_wc_2024_players_with_img_urls.csv").rename(columns={"Name":"Player"})
df["Player"] = df["Player"].astype(str).str.strip()

bat_styles=[]
bowl_styles=[]
profile_urls=[]

for i, name in enumerate(df["Player"]):
    try:
        url = get_first_profile_url(name)
        profile_urls.append(url)
        if url:
            bat, bowl = parse_styles(url)
        else:
            bat, bowl = None, None
        bat_styles.append(bat)
        bowl_styles.append(bowl)
        print(i+1, "/", len(df), name, bat, bowl)
        time.sleep(0.7)  # be polite
    except Exception as e:
        profile_urls.append(None)
        bat_styles.append(None)
        bowl_styles.append(None)
        print("ERR:", name, e)

df["Cricinfo_Profile"] = profile_urls
df["Batting_Style"] = bat_styles
df["Bowling_Style"] = bowl_styles

df.to_csv("t20_wc_2024_players_with_styles_filled.csv", index=False)
print("Saved: t20_wc_2024_players_with_styles_filled.csv")
