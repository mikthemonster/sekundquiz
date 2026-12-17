# Sekundquiz

Gæt sangen på færrest sekunder. En musikquiz til telefonen, hvor klippet starter på 1 sekund, og hvor det bliver sværere med benspænd som baglæns, under vandet eller skæv plade.

**Spil:** https://mikthemonster.github.io/sekundquiz/
**Lydlab:** https://mikthemonster.github.io/sekundquiz/lab.html

## De otte spil

- **Små skridt – Frit slag:** alle gætter på samme sang, og den hurtigste får pointene.
- **Små skridt – På skift:** holdene skiftes til at svare på samme sang.
- **Små skridt – Stjæl den:** hvert hold får sin egen sang, og de andre må stjæle. Alle hold får samme benspænd i en omgang, og et nyt hold begynder hver omgang.
- **Budrunden:** holdene byder ned, hvor få sekunder de skal bruge. Det laveste bud får sangen og har ét gæt. Forkert svar koster det halve, og så må de andre gætte på et længere klip.
- **Stop sangen:** sangen spiller, og pointene falder. Det første hold, der råber stop, må gætte. Holdene vælger på skift benspænd, og sværere benspænd ganger pointene op.
- **4 på stribe:** nogle sange lige efter hinanden (fire, hvis man ikke vælger andet) med et par sekunder af hver. Holdene skiftes til at få en stribe, eller alle hører samme stribe og skriver svarene ned. 1 point pr. rigtig sang og 2 ekstra for dem alle. Antal sange og sekunder vælges i opsætningen, og hver runde kan blive et sekund kortere.
- **Mod uret:** ét hold ad gangen har et minut (eller den tid, der er valgt) til at gætte så mange sange som muligt. Rigtigt eller pas starter den næste sang med det samme.
- **Jeopardy:** et bræt med benspænd og længder.

I de tre Små skridt-spil starter klippet på 1 sekund og bliver et sekund længere ad gangen.

Alle spil startes fra samme opsætning: hold, playlister og (i de fire første spil) runder. Sangene trækkes tilfældigt, når spillet starter.

## Egne playlister

Under Playlister kan man lave sine egne eller hente en ind. En Spotify-playliste hentes ud som fil hos [Chosic](https://www.chosic.com/spotify-playlist-exporter/) (uden login) eller Exportify, og appen finder sangene hos Apple. Man kan også sætte "Kunstner - Titel" ind som tekst.

## Sådan er den bygget

En statisk side uden server, login og byggetrin. Lyden er Apples offentlige 30-sekunders smagsprøver, som telefonen selv henter og laver om med Web Audio.

| Sti | Indhold |
|---|---|
| `index.html` | Hele appen |
| `lab.html` | Lydlab, hvor effekterne kan prøves |
| `pools/` | Playlister som tekstfiler. `index.txt` bestemmer, hvilke der er med, og i hvilken rækkefølge |
| `tools/puljer.py` | Henter playlister fra Apple Music |
| `.github/workflows/live-puljer.yml` | Opdaterer de dynamiske playlister hver dag |

## Kør den lokalt

```
python -m http.server 8765 --bind 127.0.0.1
```

Åbn derefter http://127.0.0.1:8765/

## Udgiv

Et push til `main` udgiver siden efter cirka et minut. Hent altid først med `git pull --rebase`, for robotten laver også ændringer.

## Playlister

```
navn: 80'erne
gruppe: Standard
380907765 a-ha - Take On Me
```

Tallet er sangens id hos Apple. `gruppe` er `Live` (Dynamiske), `Standard` (Årtier og temaer) eller `Mine` (Fra DJ-pulten).

```
python tools/puljer.py live     # de dynamiske
python tools/puljer.py faste    # udvider årtier og temaer
```
