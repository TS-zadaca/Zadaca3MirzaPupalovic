# Zadaća 3 – Testiranje napredne pretrage Internet Archivea

[Izvještaj s analizom i obje pairwise matrice](Izvjestaj.pdf) · [Rezultati svih slučajeva](rezultati/UI.csv) · [Snimci ekrana](dokazi/)

Na [obrascu](https://archive.org/advancedsearch.php) provjereni su naslov, autor i opis. [Generator](dokazi/generator.png) je pokretan do pojave Internet Archivea na [desetom izvlačenju](dokazi/izbor.txt). Prvobitni izbor je bio uslovljen. [Naknadna provjera](dokazi/provjera.csv) bez zadane domene potvrdila je prvi odgovarajući obrazac na desetoj adresi, sa 11 tekstualnih polja. Status „bez potvrde“ znači da skripta nije našla tri dostupna polja u istom obrascu na pregledanoj stranici. To uključuje nepotpuno učitane stranice.

| Provjera | Ishod |
|---|---|
| [Pingdom](dokazi/pingdom.png) | 1,78 s, 372,2 KB, 23 zahtjeva, B (82) |
| [Locust](locustfile.py) | 582 lokalna zahtjeva i 120 u Docker mreži, bez grešaka |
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

### HTTP test u privatnoj mreži

[Locust rezultati](rezultati/locust_docker.csv) i [zapisnik HTTP servera](rezultati/server.log) potvrđuju 120 odgovora HTTP 200 bez grešaka za 60 sekundi. Za ponavljanje iz korijena projekta koristiti Docker u dva terminala. Prve dvije naredbe pokrenuti u prvom, treću u drugom.

```bash
docker network create zadaca3-test
docker run --rm --name obrazac --network zadaca3-test -v "$PWD/lokalno:/srv:ro" python:3.12-alpine python -m http.server 8791 --directory /srv
docker run --rm --network zadaca3-test -v "$PWD/locust_docker.py:/mnt/test.py:ro" locustio/locust:2.48.0 -f /mnt/test.py --headless
```

Za isti URL u Loadsteru je spremljena [HTTP skripta](https://loadster.com/dashboard/projects/x8FHYPn/scripts/TGxYxBSnW) s pauzom od 1 s. Privatni Engine nije uspostavio upravljačku vezu. Za ponavljanje treba spojiti novi privatni Engine na mrežu zadaca3-test i odabrati ga u scenariju. Rezultat od 134 iteracije odnosi se isključivo na zasebnu provjeru polja.
