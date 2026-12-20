"""Provjera izvornog redoslijeda izvlačenja ili novo izvlačenje uz --novi."""

import csv
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
from selenium.webdriver.support.ui import WebDriverWait
from browser_setup import start

OUT = Path("ponavljanje")
OUT.mkdir(exist_ok=True)
GEN = "https://randomgenerate.io/random-website-generator"
CHECK = """
const forms=[], links=[];
function scan(root) {
  for (const e of root.querySelectorAll('*')) {
    if (e.shadowRoot) scan(e.shadowRoot);
    if(e.tagName==='FORM') forms.push(Array.from(e.elements).filter(x=>
      ['text','search','textarea'].includes(x.type) && !x.disabled &&
      !x.readOnly && x.getClientRects().length && getComputedStyle(x).visibility==='visible'
    ).length);
    if(e.tagName==='A' && /advanced.?search/i.test(e.innerText+' '+e.href))
      links.push(e.href);
  }
}
scan(document);
return [Math.max(0,...forms), [...new Set(links)]];
"""


def draws(d):
    if "--novi" not in sys.argv:
        for line in Path("dokazi/izbor.txt").read_text().splitlines():
            yield line.split()
        return
    home = d.current_window_handle
    d.get(GEN)
    WebDriverWait(d, 20).until(
        lambda b: b.find_elements("css selector", ".generate_btn")
    )
    time.sleep(3)
    d.execute_script("window.open=url=>{window.izbor=url}")
    d.switch_to.new_window("tab")
    target = d.current_window_handle
    while True:
        d.switch_to.window(home)
        url = d.execute_script(
            "window.izbor=null;document.querySelector('.generate_btn').click();return window.izbor"
        )
        if not url:
            raise RuntimeError("Generator nije vratio URL")
        stamp = datetime.now(timezone.utc).isoformat()
        print(stamp, url)
        with (OUT / "izbor.txt").open("a", encoding="utf-8") as log:
            print(stamp, url, file=log)
        if input("Prikladna javna stranica za pregled? [da/ne] ") != "da":
            continue
        d.switch_to.window(target)
        yield stamp, url


def domain(url):
    return (urlsplit(url).hostname or "").removeprefix("www.")


def check(d, writer, stamp, url):
    queue = [url]
    for address in queue:
        try:
            d.get(address)
            time.sleep(3)
            count, links = d.execute_script(CHECK)
            if address == url:
                queue.extend(
                    x
                    for x in links
                    if x.startswith("https://")
                    and domain(x) == domain(d.current_url)
                    and x != d.current_url
                    and "?" not in x
                )
            found = count >= 3
            writer.writerow(
                [
                    stamp,
                    url,
                    datetime.now(timezone.utc).isoformat(),
                    d.current_url,
                    d.title,
                    count,
                    "odabrano" if found else "bez potvrde",
                ]
            )
            if found:
                d.save_screenshot(str(OUT / "provjera.png"))
                return True
        except Exception as error:
            writer.writerow(
                [
                    stamp,
                    url,
                    datetime.now(timezone.utc).isoformat(),
                    address,
                    "",
                    "",
                    type(error).__name__,
                ]
            )
    return False


with (
    start() as driver,
    (OUT / "provjera.csv").open("w", newline="", encoding="utf-8") as f,
):
    driver.set_page_load_timeout(20)
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(
        [
            "Izvlačenje UTC",
            "Rezultat",
            "Provjera UTC",
            "Pregledani URL",
            "Naslov",
            "Najviše polja",
            "Status",
        ]
    )
    for stamp, url in draws(driver):
        found = check(driver, writer, stamp, url)
        f.flush()
        if found:
            break
