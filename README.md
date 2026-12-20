# Zadaca3MirzaPupalovic

## Testiranje napredne pretrage na Internet Archiveu

[Izvještaj (PDF)](Izvjestaj.pdf) · [Testni slučajevi](UI.csv) · [Upute za pokretanje](README.txt)

| Provjera | Rezultat |
|---|---|
| [Pingdom](pingdom.png) | B 82/100, 1,78 s, 23 zahtjeva |
| [Locust](locustfile.py) | 582 zahtjeva na lokalnoj kopiji, 0 grešaka |
| Pairwise | 9 ručnih i 9 AllPairs kombinacija, 3 zajedničke |
| [Selenium](test_ui.py) | 15 od 15 provjera unosa prošlo |
| Loadster | Plan na stranici 3 izvještaja, bez izvršenja |

Generator je pokretan do izvlačenja Internet Archivea. [Zapis izbora](izbor.txt) sadrži vrijeme i redoslijed izvlačenja.

## Primjer izvršenja TC09

![Unos naslova, autora i opisa](TC09.png)
