import shutil
from selenium import webdriver
from selenium.webdriver.chrome.service import Service


def start():
    o = webdriver.ChromeOptions()
    o.add_argument("--headless=new")
    o.add_argument("--window-size=1440,1050")
    o.page_load_strategy = "eager"
    return webdriver.Chrome(service=Service(shutil.which("chromedriver")), options=o)
