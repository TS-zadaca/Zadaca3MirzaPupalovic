# Zadaća 3 – Testiranje napredne pretrage Internet Archivea

[Izvještaj s analizom i obje pairwise matrice](Izvjestaj.pdf) · [Rezultati svih slučajeva](rezultati/UI.csv) · [Snimci ekrana](dokazi/)

Na [obrascu](https://archive.org/advancedsearch.php) provjereni su naslov, autor i opis. [Generator](dokazi/generator.png) je pokretan do pojave Internet Archivea na [desetom izvlačenju](dokazi/izbor.txt). Izbor je bio uslovljen.

| Provjera | Ishod |
|---|---|
| [Pingdom](dokazi/pingdom.png) | 1,78 s, 372,2 KB, 23 zahtjeva, B (82) |
| [Locust](locustfile.py) | 582 zahtjeva lokalnoj kopiji HTML-a, bez grešaka |
| [Loadster](loadster.spec.js) | Skripta provjerena lokalno u Playwrightu. Mjerenje u Loadsteru nije izvršeno. |
| Pairwise | Ručna matrica i AllPairs imaju po 9 redova i pokrivaju svih 27 parova. Tri reda su zajednička. |
| [Selenium](test_ui.py) | Svih 15 provjera unosa je prošlo. Obrazac se ne šalje. |

## Ponavljanje provjera

Koristiti Python 3.12, Chrome ili Chromium i odgovarajući ChromeDriver. Iz korijena repozitorija pokrenuti sljedeće naredbe u Bashu.

```bash
python -m pip install -r requirements.txt
python test_ui.py
bash load.sh
```

Novi rezultati idu u direktorij `ponavljanje/`. U CSV-u oznaka 1 znači pripadnost matrici, a tri cifre ABC predstavljaju nivoe iz tabele na stranici 4. Prazna ćelija označava prazan unos.

Za lokalnu provjeru Loadster skripte pokrenuti `python -m http.server 8791 --bind 127.0.0.1 --directory lokalno`. U drugom terminalu uz instaliran Node.js pokrenuti `npm install --no-save @playwright/test` pa `npx playwright test loadster.spec.js`. Za opterećenje u Loadsteru potreban je privatni Engine koji može pristupiti istom lokalnom serveru. Postavke su na stranici 3.
