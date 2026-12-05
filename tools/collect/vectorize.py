"""Векторизация учебных материалов -> vectors.json (загружается на вкладке «Загрузка данных»).
Считает сходство корпуса текстов каждого вуза с эталонным технологическим профилем.
Без --model: TF-IDF (scikit-learn). С --model (например intfloat/multilingual-e5-small): смысловые эмбеддинги."""
import argparse, json, re
from collections import defaultdict
from common import read_csv

REF = ("Искусственный интеллект, машинное обучение, нейронные сети, анализ данных, большие данные, облачные технологии, "
       "кибербезопасность, программирование на Python, робототехника, компьютерное зрение, обработка естественного языка, "
       "генеративные модели, MLOps, цифровые платформы.")

def tokens(t):
    return [w[:6] for w in re.findall(r"[a-zа-яё0-9\-]+", t.lower()) if len(w) > 3]

def tfidf(corpora, ref):
    import numpy as np
    from sklearn.feature_extraction.text import TfidfVectorizer
    names = list(corpora)
    vec = TfidfVectorizer(analyzer=tokens, sublinear_tf=True)
    X = vec.fit_transform([corpora[n] for n in names] + [ref])
    terms = np.array(vec.get_feature_names_out()); r = X[-1].toarray()[0]; res = {}
    for i, n in enumerate(names):
        v = X[i].toarray()[0]; contrib = v * r          # строки TfidfVectorizer уже L2-нормированы
        top = [terms[j] for j in contrib.argsort()[::-1][:8] if contrib[j] > 0]
        res[n] = {"tech_similarity": float(contrib.sum()), "top_terms": top}
    return "tf-idf (python)", res

def embeddings(corpora, ref, model):
    import numpy as np
    from sentence_transformers import SentenceTransformer
    m = SentenceTransformer(model)
    def emb(texts, prefix):
        return m.encode([prefix + t for t in texts], normalize_embeddings=True)
    rv = emb([ref], "query: ")[0]; res = {}
    for n, text in corpora.items():
        w = text.split(); chunks = [" ".join(w[i:i + 200]) for i in range(0, len(w), 200)] or [""]
        e = emb(chunks, "passage: ").mean(axis=0); e = e / (np.linalg.norm(e) or 1)
        res[n] = {"tech_similarity": float(e @ rv), "top_terms": []}
    return f"embeddings ({model})", res

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--courses", required=True); ap.add_argument("--out", default="vectors.json")
    ap.add_argument("--model"); ap.add_argument("--reference-file")
    a = ap.parse_args()
    ref = open(a.reference_file, encoding="utf-8").read() if a.reference_file else REF
    corpora = defaultdict(str)
    for r in read_csv(a.courses): corpora[r["university"]] += " " + (r.get("text") or "")
    method, res = embeddings(corpora, ref, a.model) if a.model else tfidf(corpora, ref)
    json.dump({"method": method, "reference": ref, "universities": res}, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("готово:", method, len(res), "вузов ->", a.out)

if __name__ == "__main__":
    main()
