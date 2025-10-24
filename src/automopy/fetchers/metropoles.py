from pathlib import Path
from typing import Optional
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

METROPOLES_URL = "https://www.metropoles.com/"

def _make_driver(headless: bool = True, keep_open: bool = False) -> webdriver.Chrome:
    opts = Options()
    if headless:
        opts.add_argument("--headless=new")
    else:
        # útil para depurar: mantém a janela aberta mesmo após o script acabar
        opts.add_experimental_option("detach", True)
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--window-size=1366,768")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--lang=pt-BR")
    return webdriver.Chrome(options=opts)

def go_home(headless: bool = True, screenshot_path: Optional[str] = None, timeout: int = 20) -> dict:
    driver = _make_driver(headless=headless)
    try:
        driver.get(METROPOLES_URL)
        WebDriverWait(driver, timeout).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        if screenshot_path:
            p = Path(screenshot_path)
            p.parent.mkdir(parents=True, exist_ok=True)
            driver.save_screenshot(str(p))
        return {"ok": True, "title": driver.title, "url": METROPOLES_URL, "screenshot": screenshot_path}
    finally:
        # com detach=True a janela fica aberta mesmo com quit()
        driver.quit()

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--show", action="store_true", help="abre o navegador (headless=False)")
    ap.add_argument("--screenshot", default="data/out/metropoles_home.png")
    args = ap.parse_args()
    print(go_home(headless=not args.show, screenshot_path=args.screenshot))
