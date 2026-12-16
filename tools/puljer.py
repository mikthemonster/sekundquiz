"""Henter sangpuljer fra Apple Musics offentlige playlister.

python tools/puljer.py live    overskriver de puljer, der følger en liste, som Apple opdaterer (køres dagligt af GitHub)
python tools/puljer.py faste   udvider de faste puljer; sange, der allerede står der, bliver stående
"""
import json, os, re, sys, time, urllib.request

APPLE = "https://music.apple.com/dk/playlist/x/pl."
HER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pools")
MINDST = 25   # en live-pulje med færre sange gemmes ikke, så den gamle bliver stående

# fil, navn, playliste, uden julesange (den danske top 100 er næsten kun jul i december)
LIVE = [
    ("live-danmark.txt", "Top 100 Danmark lige nu", "d08496850bc840a4874e877177a69f9f", False),
    ("live-hits.txt", "Nye hits lige nu", "f4d106fed2bd41149aaacabb233eb5eb", True),
    ("live-verden.txt", "Top 100 i verden lige nu", "d25f5d1181894928af76c85c967f8f31", True),
]
# fil, navn, playliste, højst så mange sange fra listens top
FASTE = [
    ("70erne.txt", "70'erne", "1745c21b5f084936ad637b4cd5cbd99a", 100),
    ("80erne.txt", "80'erne", "af4d982795c6472ea48579eb147cd726", 100),
    ("90erne.txt", "90'erne", "0d70b7c9be8e4e0b95ebbf5578aaf7a2", 100),
    ("00erne.txt", "00'erne", "e50ccee7318043eaaf8e8e28a2a55114", 100),
    ("10erne.txt", "10'erne", "ae0eed8c417d4be1bd7d3e9a7f6ce355", 100),
    ("danske.txt", "Danske hits", "5c66ebf0e8e345728edeebff4ef17f2a", 200),
    ("jul.txt", "Julesange", "6ea68024aeae49ca9e81eaac6ef929cf", 100),
    ("dansk-80erne.txt", "Dansk 80'er", "ba6d1d3624ec45d8a8155dfc0c3f2a59", 200),
    ("dansk-90erne.txt", "Dansk 90'er", "7094fb5242a8463095d4e168d0addffd", 200),
    ("dansk-00erne.txt", "Dansk 00'er", "2e3c5fe142364c24ab13482d696e7d1c", 200),
    ("one-hit-wonders.txt", "One-hit wonders", "a61de6c089304cb69ff8682ec2de6592", 100),
    ("aarets-hits.txt", "Årets hits i Danmark 2026", "cfa0f048f47d44fb9040a0f9bbeb892c", 100),
]
DAARLIG = re.compile(r"karaoke|tribute|instrumental|tainted dub|orchestral|acoustic cover|[(\[][^)\]]*\blive\b|- live\b", re.I)
JUL = re.compile(r"\bjul|christmas|xmas|santa|jingle|mistletoe|snowman|nisse|let love be love", re.I)


def hent(url):
    for forsoeg in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            return urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")
        except Exception:
            if forsoeg == 3:
                raise
            time.sleep(8)


def noegle(kunstner, titel):
    def ren(s):
        s = re.sub(r"[(\[].*", "", s.lower()) or s.lower()
        return re.sub(r"[\W_]+", "", re.split(r" - | feat\.? ", s)[0])
    return ren(re.split(r" & |, | feat", kunstner)[0]) + "|" + ren(titel)


def playliste(pl, hoejst, uden_jul=False):
    ids = list(dict.fromkeys(re.findall(r'/song/[^"\\ ]*?/(\d{6,})', hent(APPLE + pl))))[:hoejst]
    fund = {}
    for i in range(0, len(ids), 100):
        svar = json.loads(hent("https://itunes.apple.com/lookup?country=dk&id=" + ",".join(ids[i:i + 100])))
        fund.update((str(x.get("trackId")), x) for x in svar["results"])
        time.sleep(3.2)
    ud = []
    for i in ids:
        x = fund.get(i)
        if not x or not x.get("previewUrl") or DAARLIG.search(x["trackName"]):
            continue
        if uden_jul and (JUL.search(x["trackName"] + " " + x.get("collectionName", ""))
                         or re.search("christmas|holiday|jul", x.get("primaryGenreName", ""), re.I)):
            continue
        ud.append((i, x["artistName"], x["trackName"]))
    return ud


def gem(fil, navn, sange, gruppe="Standard"):
    set_, linjer = set(), []
    for i, k, t in sange:
        n = noegle(k, t)
        if n not in set_:
            set_.add(n)
            linjer.append(f"{i} {k} - {t}")
    with open(os.path.join(HER, fil), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"navn: {navn}\ngruppe: {gruppe}\n" + "\n".join(linjer) + "\n")
    return len(linjer)


def gamle(fil):
    sti = os.path.join(HER, fil)
    if not os.path.exists(sti):
        return []
    ms = (re.match(r"(\d+) (.+?) - (.+)", l.strip()) for l in open(sti, encoding="utf-8"))
    return [m.groups() for m in ms if m]


if __name__ == "__main__":
    fejl = 0
    if sys.argv[1:] == ["live"]:
        for fil, navn, pl, uden_jul in LIVE:
            try:
                s = playliste(pl, 100, uden_jul)
                if len(s) < MINDST:
                    raise ValueError(f"kun {len(s)} sange")
                print(navn, gem(fil, navn, s, "Live"))
            except Exception as e:
                fejl = 1
                print("FEJL, den gamle pulje beholdes:", navn, e)
    elif sys.argv[1:] == ["faste"]:
        for fil, navn, pl, hoejst in FASTE:
            if not pl:
                print("mangler playliste-id:", navn); fejl = 1; continue
            foer = gamle(fil)
            print(navn, len(foer), "->", gem(fil, navn, foer + playliste(pl, hoejst)))
    else:
        sys.exit(__doc__)
    sys.exit(fejl)
