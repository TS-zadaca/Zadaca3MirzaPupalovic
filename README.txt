Python 3.12, Chromium 156 i odgovarajući chromedriver na PATH.
U novoj radnoj mapi s kopijom priloga pokrenuti
python -m pip install selenium==4.55.0 allpairspy==2.5.1 locust==2.48.0
python test_ui.py
bash load.sh
Ponovno pokretanje prepisuje rezultate. UI zahtijeva pristup internetu.
izbor.py i ping.py su zasebni zapisi postupka, nisu dio redovnog testa.
Izbor je slučajan i daje drugi redoslijed pri ponavljanju.
Za izolovano izvršavanje u Cloud kontejneru korištene su opcije --no-sandbox
i accept_insecure_certs zbog greške certifikata. U priloženoj verziji
uklonjene su radi standardnog lokalnog pokretanja.
Lokalni HTML služi samo kao HTTP sadržaj za Locust. Ne otvarati ga kao aplikaciju.
