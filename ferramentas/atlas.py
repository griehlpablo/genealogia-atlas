"""Genealogia Atlas: triagem local de registros CSV. Sem rede ou dependências."""
import argparse
import csv
import difflib
import json
import re
import unicodedata
from urllib.parse import urlencode

FIELDS = ("nome", "pai", "mae", "conjuge", "local", "ano")

def normalize(value):
    value = (value or "").casefold().replace("ł", "l").replace("đ", "d")
    value = unicodedata.normalize("NFKD", value)
    value = "".join(c for c in value if not unicodedata.combining(c))
    return " ".join(re.findall(r"[^\W_]+", value, re.UNICODE))

def similarity(a, b):
    a, b = normalize(a), normalize(b)
    return difflib.SequenceMatcher(None, a, b).ratio() if a and b else None

def compare(target, record):
    matches, differences, missing = [], [], []
    for field in FIELDS:
        a, b = target.get(field), record.get(field)
        if not a or not b:
            missing.append(field)
            continue
        if field == "ano":
            try:
                delta = abs(int(a) - int(b))
                (matches if delta <= 2 else differences).append(f"ano: diferença de {delta}")
            except (ValueError, TypeError):
                missing.append(field)
        else:
            s = similarity(a, b)
            if s is not None and s >= .85:
                matches.append(f"{field}: similaridade textual {s:.2f}")
            else:
                differences.append(f"{field}: grafias divergentes")
    return {"registro": record, "concordancias": matches, "divergencias": differences,
            "ausentes": missing, "prioridade": len(matches)-2*len(differences),
            "status": "revisao_manual"}

def search_csv(path, target):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    return sorted((compare(target, row) for row in rows),
                  key=lambda row: row["prioridade"], reverse=True)

def query_plan(name, variants, place, year):
    terms = list(dict.fromkeys([name, *variants]))
    base = " ".join(x for x in (place, year) if x)
    return [{"variante": n, "consulta": f'"{n}" {base}'.strip(),
             "url_busca": "https://www.google.com/search?" + urlencode({"q": f'"{n}" {base}'.strip()})}
            for n in terms if n.strip()]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("consultas")
    q.add_argument("--nome", required=True)
    q.add_argument("--variante", action="append", default=[])
    q.add_argument("--local", default="")
    q.add_argument("--ano", default="")
    s = sub.add_parser("triagem")
    s.add_argument("csv")
    for field in FIELDS:
        s.add_argument("--" + field, default="")
    args = p.parse_args()
    out = (query_plan(args.nome,args.variante,args.local,args.ano) if args.cmd=="consultas"
           else search_csv(args.csv, {f:getattr(args,f) for f in FIELDS}))
    print(json.dumps(out, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
