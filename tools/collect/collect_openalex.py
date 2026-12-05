"""Агрегаты публикаций вузов из OpenAlex -> faculty.csv (слой 4).
Собираются только агрегаты по организации, без профилей авторов.
Пример: python collect_openalex.py --universities universities.csv --staff staff.csv --out faculty.csv
staff.csv (необязательно): колонки university;staff_n (число НПР из сведений вуза)."""
import argparse, time, datetime, requests
from common import read_csv, write_csv

API = "https://api.openalex.org"
CS_FIELD = "17"   # поле Computer Science в классификации OpenAlex

def count(params):
    r = requests.get(f"{API}/works", params=params, timeout=30); r.raise_for_status()
    return r.json()["meta"]["count"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--universities", required=True)
    ap.add_argument("--staff"); ap.add_argument("--out", default="faculty.csv")
    ap.add_argument("--email", help="e-mail для вежливого пула OpenAlex (необязательно)")
    a = ap.parse_args()
    y2 = datetime.date.today().year - 1; y1 = y2 - 4
    names = sorted({r["university"] for r in read_csv(a.universities) if r.get("university")})
    staff = {r["university"]: float(r["staff_n"].replace(",", ".")) for r in read_csv(a.staff)} if a.staff else {}
    mail = {"mailto": a.email} if a.email else {}
    out = []
    for n in names:
        try:
            s = requests.get(f"{API}/institutions", params={"search": n, "per-page": 3, **mail}, timeout=30).json()
            if not s["results"]: print("не найден:", n); continue
            inst = s["results"][0]; iid = inst["id"].split("/")[-1]
            print(f"{n} -> {inst['display_name']} ({inst.get('country_code')}) {iid}  [ПРОВЕРЬТЕ СООТВЕТСТВИЕ]")
            flt = f"institutions.id:{iid},publication_year:{y1}-{y2}"
            total = count({"filter": flt, "per-page": 1, **mail})
            tech = count({"filter": flt + f",primary_topic.field.id:{CS_FIELD}", "per-page": 1, **mail})
            sn = staff.get(n, 0)
            out.append({"university": n, "staff_n": int(sn) if sn else "",
                        "pubs_per_staff": round(total / (y2 - y1 + 1) / sn, 2) if sn else "",
                        "tech_topic_share": round(tech / total, 3) if total else 0,
                        "source": f"OpenAlex, агрегат по организации «{inst['display_name']}» ({iid}), {y1}-{y2}"})
        except Exception as e:
            print("ошибка", n, e)
        time.sleep(0.3)
    write_csv(a.out, ["university", "staff_n", "pubs_per_staff", "tech_topic_share", "source"], out)
    print("записано", len(out), "->", a.out, "| заполните staff_n, если колонка пуста")

if __name__ == "__main__":
    main()
