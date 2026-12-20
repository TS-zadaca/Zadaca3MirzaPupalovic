# Zadaća 3 – Testiranje napredne pretrage Internet Archivea

[Izvještaj s analizom i obje pairwise matrice](Izvjestaj.pdf) · [Rezultati svih slučajeva](rezultati/UI.csv) · [Snimci ekrana](dokazi/)

Na [obrascu](https://archive.org/advancedsearch.php) provjereni su naslov, autor i opis. [Generator](dokazi/generator.png) je pokretan do pojave Internet Archivea na [desetom izvlačenju](dokazi/izbor.txt). Prvobitni izbor je bio uslovljen. [Naknadna provjera](dokazi/provjera.csv) bez zadane domene potvrdila je prvi odgovarajući obrazac na desetoj adresi, sa 11 tekstualnih polja. Status „bez potvrde“ znači da skripta nije našla tri dostupna polja u istom obrascu na pregledanoj stranici. To uključuje nepotpuno učitane stranice.

| Provjera | Ishod |
|---|---|
| [Pingdom](dokazi/pingdom.png) | 1,78 s, 372,2 KB, 23 zahtjeva, B (82) |
| [Locust](locustfile.py) | 582 zahtjeva lokalnoj kopiji HTML-a, bez grešaka |
| [Loadster](loadster.spec.js) | [134 iteracije bez grešaka](dokazi/loadster.jpg), 3 bota, izdvojena polja bez HTTP zahtjeva. |
| Pairwise | Ručna matrica i AllPairs imaju po 9 redova i pokrivaju svih 27 parova. Tri reda su zajednička. |
| [Selenium](test_ui.py) | Svih 15 provjera unosa je prošlo. Obrazac se ne šalje. |

## Ponavljanje provjera

Koristiti Python 3.12, Chrome ili Chromium i odgovarajući ChromeDriver. Iz korijena repozitorija pokrenuti sljedeće naredbe u Bashu.

```bash
python -m pip install -r requirements.txt
python test_ui.py
bash load.sh
```

Novi rezultati idu u direktorij `ponavljanje/`. U CSV-u oznaka 1 znači pripadnost matrici, a tri cifre ABC predstavljaju nivoe iz tabele na stranici 5. Prazna ćelija označava prazan unos.

### Loadster

U Loadsteru odabrati Playwright, učitati [skriptu TC09](loadster.spec.js) i pokrenuti Play Script. Nakon uspješne provjere odabrati Load Test i jednu grupu u US West. Postaviti 3 bota do kraja prve minute, 3 do kraja druge i 0 do kraja treće. [Snimak nakon 61 sekunde](dokazi/loadster-tok.jpg) prikazuje sva tri aktivna bota.

Skripta pomoću `page.setContent` kreira izdvojena polja u svakom pregledniku. Nema HTTP zahtjeva prema Internet Archiveu. Za jednu lokalnu provjeru bez Loadstera koristiti Node.js i sljedeće naredbe.

```bash
npm install --no-save @playwright/test
npx playwright install chromium
npx playwright test loadster.spec.js
```

Za ponovnu provjeru zapisanih adresa pokrenuti `python izbor.py`. Za novo izvlačenje pokrenuti `python izbor.py --novi`. Prije otvaranja potvrditi prikladnost adrese. Skripta provjerava početnu stranicu i direktne interne poveznice za naprednu pretragu.
