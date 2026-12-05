"""Собирает самодостаточный index.html (данные встраиваются внутрь)."""
import json
data=open("data/demo_universities.json",encoding="utf-8").read()
html=open("tools/template.html",encoding="utf-8").read().replace("/*DATA*/null",data)
open("index.html","w",encoding="utf-8").write(html)
print("index.html собран")
