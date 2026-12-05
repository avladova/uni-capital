import csv, io

def read_csv(path):
    """Читает CSV с разделителем ; или , (UTF-8, в том числе с BOM)."""
    raw = open(path, encoding="utf-8-sig").read()
    first = raw.splitlines()[0] if raw else ""
    delim = ";" if first.count(";") > first.count(",") else ","
    return list(csv.DictReader(io.StringIO(raw), delimiter=delim))

def write_csv(path, cols, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter=";", extrasaction="ignore")
        w.writeheader(); w.writerows(rows)
