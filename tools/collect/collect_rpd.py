"""Скачивает тексты рабочих программ дисциплин по списку ссылок -> courses.csv (слой 2).
Вход rpd_urls.csv: university;field;title;url;year. Поддерживаются HTML и PDF.
Скрипт читает robots.txt, делает паузы и не обходит защиту. Проверьте условия использования сайта."""
import argparse, io, time, urllib.robotparser, urllib.parse, requests
from bs4 import BeautifulSoup
from common import read_csv, write_csv

UA = "IC-Ranking-Demo/1.0 (research; open course programs)"
MAXC = 20000

def allowed(url, cache):
    p = urllib.parse.urlparse(url); base = f"{p.scheme}://{p.netloc}"
    if base not in cache:
        rp = urllib.robotparser.RobotFileParser(); rp.set_url(base + "/robots.txt")
        try: rp.read()
        except Exception: rp = None
        cache[base] = rp
    rp = cache[base]
    return True if rp is None else rp.can_fetch(UA, url)

def extract(resp):
    ctype = resp.headers.get("content-type", "").lower()
    if "pdf" in ctype or resp.url.lower().endswith(".pdf"):
        from pdfminer.high_level import extract_text
        return extract_text(io.BytesIO(resp.content))
    soup = BeautifulSoup(resp.content, "html.parser")
    for t in soup(["script", "style", "nav", "header", "footer"]): t.decompose()
    return soup.get_text(" ", strip=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--urls", required=True); ap.add_argument("--out", default="courses.csv")
    ap.add_argument("--delay", type=float, default=1.5)
    a = ap.parse_args(); cache = {}; out = []
    for r in read_csv(a.urls):
        url = (r.get("url") or "").strip()
        if not url.startswith("http"): continue
        if not allowed(url, cache): print("запрещено robots.txt:", url); continue
        try:
            resp = requests.get(url, headers={"User-Agent": UA}, timeout=40); resp.raise_for_status()
            text = " ".join(extract(resp).split())[:MAXC]
            out.append({"university": r["university"], "field": r.get("field", ""), "title": r.get("title", ""),
                        "text": text, "source": url, "year": r.get("year", "")})
            print("ok", len(text), url)
        except Exception as e:
            print("ошибка", url, e)
        time.sleep(a.delay)
    write_csv(a.out, ["university", "field", "title", "text", "source", "year"], out)
    print("записано", len(out), "->", a.out, "| проверьте, что в текстах нет ФИО и персональных данных")

if __name__ == "__main__":
    main()
