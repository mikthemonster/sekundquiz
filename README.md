# Sekundquiz

Gæt sangen på færrest sekunder. En musikquiz til telefonen, hvor klippet starter på 1 sekund, og hvor det bliver sværere med benspænd som baglæns, under vandet eller skæv plade.

**Spil:** https://mikthemonster.github.io/sekundquiz/
**Lydlab:** https://mikthemonster.github.io/sekundquiz/lab.html

## Sådan er den bygget

En statisk side uden server, login og byggetrin. Lyden er Apples offentlige 30-sekunders smagsprøver, som telefonen selv henter og laver om med Web Audio.

| Sti | Indhold |
|---|---|
| `index.html` | Hele appen |
| `lab.html` | Lydlab, hvor effekterne kan prøves |
| `pools/` | Playlister som tekstfiler. `index.txt` bestemmer, hvilke der er med, og i hvilken rækkefølge |
| `lists/` | Færdige quizlister i samme format |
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
