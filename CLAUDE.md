# Sekundquiz

Se README.md for opbygning, lokal kørsel og udgivelse. Al tekst i appen er på dansk.

## Faste regler

- **Repositoriet er offentligt.** Ingen rigtige navne, mailadresser, nøgler eller lokale stier med personlige oplysninger i kode eller commits. Commits laves som `mikthemonster` med GitHubs noreply-adresse (sat i repoets git-config).
- **Lyd kommer kun fra Apples smagsprøver.** Der optages eller hentes ikke lyd fra Spotify, og lydfiler eller stems af sange lægges aldrig i repoet.
- **Push til `main` er en udgivelse.** Kør `git pull --rebase` først, og tjek bagefter på den rigtige adresse, at ændringen er slået igennem.
- `lokalt/` er gemt væk fra git: engangsscripts til import af playlister og deres rapporter over sange, der ikke blev fundet.

## Godt at vide

- Den skal virke på en iPhone i Safari, cirka 375 px bred. Lyd kan kun startes af et tryk.
- Apples søgning tåler cirka 20 kald i minuttet, så scripts venter 3,2 sekunder mellem kald.
- Telefonen kan ikke selv læse Apples playlister (CORS). Derfor henter GitHub dem dagligt.
- Benspændenes nøgler i `THEMES` (`plain`, `rev`, `water` …) bruges i lister og links. Skift kun navnet, der vises, aldrig nøglen.
- Brugerens data ligger i `localStorage` under `sekundquiz.*`. Gamle data skal kunne læses efter en ændring.
