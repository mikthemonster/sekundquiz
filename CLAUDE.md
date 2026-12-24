# Sekundquiz

Se README.md for opbygning, lokal kørsel og udgivelse. Al tekst i appen er på dansk.

## Faste regler

- **Repositoriet er offentligt.** Ingen rigtige navne, mailadresser, nøgler eller lokale stier med personlige oplysninger i kode eller commits. Commits laves som `mikthemonster` med GitHubs noreply-adresse (sat i repoets git-config).
- **Lyd kommer kun fra Apples smagsprøver.** Der optages eller hentes ikke lyd fra Spotify, og lydfiler eller stems af sange lægges aldrig i repoet.
- **Push til `main` er en udgivelse.** Kør `git pull --rebase` først, og tjek bagefter på den rigtige adresse, at ændringen er slået igennem.
- `lokalt/` er gemt væk fra git: engangsscripts til import af playlister og deres rapporter over sange, der ikke blev fundet.

## Begreber

- **En playliste er kun sange.** Runder, benspænd og dobbelt point hører til spillet og vælges i opsætningen (`v-setup`), som alle otte spil deler (`GAMES`). De tre Små skridt-spil har nøglerne `free` (Frit slag), `round` (På skift) og `own` (Stjæl den). Nøglerne gemmes i indstillingerne og skal ikke omdøbes.
- `newDraw()` trækker sangene: ligeligt fra de valgte playlister, aldrig samme sang to gange (en sang kendes på kunstner og titel med en nøgle pr. kunstner, `songKeys()`, så samme sang på to playlister med forskellige id'er eller kunstnerne i anden rækkefølge regnes som én), og sange, der ikke er spillet før på telefonen, kommer først (`sekundquiz.played`).
- **Farver på knapper:** rød (`primary`) er kun den næste handling. Messingkant (`pt`) giver point, og fyldt med ✓ er givet. Alt, der giver point, skal kunne fortrydes.
- **Indløb før lyden:** alle klip, der regnes færdige (`wav(chs,LEAD)`), begynder med `LEAD` sekunders uhørlig støj, fordi iPhonen og Bluetooth-højttalere mister starten, mens lyden vågner. Quizzen spilles typisk på gæsternes Bluetooth-højttalere, hvor problemet er størst; med telefonens egen højttaler ses det næsten ikke, så test med en Bluetooth-højttaler, der har stået stille, før indløbet gøres kortere. Afspillerens tid er derfor `LEAD` foran sangen: Stop sangen regner point ud fra `sTime()`, og 4 på stribes grænser er flyttet med. Mod uret spiller Apples filer direkte og har intet indløb.
- **Quizmasteren starter selv lyden.** En knap, der skifter skærm, spiller ikke noget. Man skal kunne se den nye skærm, forklare og vente på ro, før man trykker Spil klippet. Kun en knap, hvis tekst siger, at den spiller, starter lyden (fx Spil klippet i Budrunden). Undtagelse: i Mod uret starter den næste sang selv, mens uret går.
- **Zapperen** (`zap`) har et benspænd pr. længde (`step.zaps`). `theme()` giver det, der gælder lige nu, og `baseTheme()` giver selve valget. Nyt benspænd i butikken trækker fra `SINGLE`.
- **Stop sangen** (`sg`, `v-spick`, `v-stop`) regner hele smagsprøven færdig med `renderClip()`, før den kan startes, og spiller den i lydelementet med pause og fortsæt. Pointene regnes ud fra `player.currentTime`. Faktorerne står i `STOP_CHOICES`. Ingen runder, ingen dobbelt point.
- **Budrunden** (`playmode` `bid`, `step.bid`, `v-bid`) bruger runderne og benspændene fra de andre quizspil. Budskærmen kommer før hver sang, og holdet med det laveste bud svarer på præcis den længde (`bidLock()` låser knapperne). Efter et forkert svar er sangen åben for de andre fra buddet + 1 sek. Ingen butik, joker, sabotage eller sats.
- **4 på stribe** (`rw`, `v-row`) går på skift mellem holdene eller spilles af alle på én gang (`opts.rowmode`, `rw.turn`). Den regner striben færdig som ét klip med `renderClip()`: `rw.n` sange, `rSecs(i)` sekunder af hver (et sekund mindre pr. runde med `opts.rowShrink`, aldrig under 1) og 1 sek. stilhed imellem. En runde er én stribe til hvert hold (`rRound()`). Den næste stribe hentes, mens den første spiller (`rw.loads`). Point: 1 pr. sang og `ROW_BONUS` for dem alle, sat med knapper, der kan trykkes af igen.
- **Mod uret** (`mn`, `v-min`) spiller smagsprøverne direkte fra Apple i lydelementet, uden `renderClip()` og uden benspænd, så den næste sang starter med det samme. Sangene slås op mange ad gangen i ét opslag (`lookup?id=1,2,3`), og køen fyldes op, før den løber tør (`mTop()`). Uret går kun, mens der er lyd (`mn.live`).
- Sabotage og sats findes kun i På skift og Stjæl den og kun i runder uden benspænd.
- **En omgang** i Stjæl den er én sang til hvert hold. Tilfældigt benspænd trækkes pr. omgang, ikke pr. sang, og halv eller dobbelt fart følger også omgangen. Starten går på skift.

## Godt at vide

- **Hent en playliste ind** (`v-import`): Spotify læses ikke automatisk, hverken via deres API (spil er forbudt) eller deres sider (vilkårene). Kun deres oEmbed bruges, til navn og billede. Brugeren henter listen hos Chosic eller Exportify; appen bruger kun kunstner og titel fra filen og søger hos Apple med 3,2 sekunder imellem (`impPick()` vælger som scripts i `lokalt/`).
- Den skal virke på en iPhone i Safari, cirka 375 px bred. Lyd kan kun startes af et tryk.
- **Ingen levende AudioContext i appen.** Den dør, når en iPhone låses, og kan ikke vækkes, heller ikke ved at lave en ny. Klippet regnes færdigt i et OfflineAudioContext, laves til wav og afspilles i et lydelement (`unlockPlayer()` skal kaldes direkte fra trykket). `lab.html` bruger stadig Web Audio og kan blive tavs efter låsning.
- Apples søgning tåler cirka 20 kald i minuttet, så scripts venter 3,2 sekunder mellem kald.
- Telefonen kan ikke selv læse Apples playlister (CORS). Derfor henter GitHub dem dagligt.
- Benspændenes nøgler i `THEMES` (`plain`, `rev`, `water` …) er gemt i brugernes rundeopsætning. Skift kun navnet, der vises, aldrig nøglen.
- Brugerens data ligger i `localStorage` under `sekundquiz.*`. Gamle data skal kunne læses efter en ændring.
