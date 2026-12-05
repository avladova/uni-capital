"""Генератор СИНТЕТИЧЕСКИХ демо-данных (схема v2: только агрегаты, без персональных данных).
Вузы условные. Для реальных данных подготовьте JSON той же структуры (см. README)."""
import json, random
random.seed(11)

TECH = ["Курс знакомит с нейронными сетями и методами машинного обучения на Python.",
        "Рассматриваются большие данные, облачные платформы и MLOps-практики.",
        "Студенты разворачивают генеративные модели и LLM-сервисы в облаке.",
        "Изучаются кибербезопасность, блокчейн и защита данных.",
        "Раздел посвящён робототехнике и компьютерному зрению."]
PRACT = ["Практикум построен на реальных кейсах индустриальных партнёров.",
         "Студенты выполняют командный проект и защищают его перед работодателями.",
         "Лабораторные работы проводятся на реальных данных."]
STRUCT = ["Цель курса: сформировать профессиональные компетенции.",
          "Результаты обучения оцениваются по рубрикам и итоговому проекту.",
          "Приведён список литературы и тематический план.",
          "Тема занятия связана с предыдущим модулем."]
GEN = ["Дисциплина входит в базовую часть программы.", "Лекции проводятся еженедельно в аудитории.",
       "Студенты изучают основные понятия предмета.", "Материалы доступны на портале кафедры."]
LEGACY = ["Рассматривается ручной подсчёт на логарифмической линейке.",
          "Изучается делопроизводство на бумажных носителях и перфокартах."]
TAX = ["Python","SQL","машинное обучение","анализ данных","статистика","облачные технологии","кибербезопасность",
 "проектное управление","командная работа","финансовое моделирование","английский язык","визуализация данных",
 "работа с большими данными","критическое мышление","публичные выступления","DevOps","разработка веб-приложений",
 "эконометрика","оптимизация","нейронные сети","обработка текстов","управление рисками","юридическая грамотность",
 "предпринимательство","этика данных","математическое моделирование","бизнес-аналитика","лидерство",
 "тестирование ПО","UX-исследования"]
TECHS = ["Python / ML-стек","Облачная платформа","LLM / генеративный ИИ","Системы MLOps","Платформа больших данных","Киберполигон"]
ETYPES = [("договор с индустрией",.9),("репозиторий",.8),("публикация",.7),("РПД",.6),("самодекларация",.2)]
FIELDS = ["Прикладная информатика","Экономика","Менеджмент","Юриспруденция","Педагогическое образование","Бизнес-информатика"]
names = ["Университет А","Университет Б","Университет В","Университет Г","Университет Д",
         "Университет Е","Университет Ж","Университет З","Университет И","Университет К"]
prof = [(.9,.8,.85,.85),(.8,.7,.9,.7),(.7,.85,.6,.8),(.6,.5,.7,.6),(.5,.6,.5,.55),
        (.45,.3,.6,.4),(.35,.45,.3,.5),(.25,.2,.4,.3),(.2,.35,.2,.25),(.1,.1,.15,.2)]
unis=[]; latent={}; comp_={}; sizes={}
for idx,(n,(t,p,f,g)) in enumerate(zip(names,prof)):
    L=chr(1040+idx); progs=[]; size=random.uniform(.3,3.0)
    for fi,field in enumerate(random.sample(FIELDS,random.choice([2,3]))):
        courses=[]
        for c in range(2):
            s=[]
            for pool,pr in ((TECH,t),(PRACT,p),(STRUCT,p*.6+.3),(GEN,.7),(LEGACY,max(0,.5-t))):
                for x in pool:
                    if random.random()<pr*.55: s.append(x)
            random.shuffle(s)
            courses.append({"title":f"Дисциплина {c+1}","text":" ".join(s) or random.choice(GEN),
                            "source":f"synthetic://rpd/{L}/{fi}/{c}","year":2025})
        progs.append({"field":field,"graduates_per_year":int(random.randint(40,350)*size),"courses":courses})
    total=sum(x["graduates_per_year"] for x in progs)
    n_assessed = 6 if n=="Университет К" else int(total*random.uniform(.35,.8))
    comp={c:round(min(1,max(0,random.gauss(.15+.7*g,.15))),2) for c in random.sample(TAX,int(8+20*g))}
    ev=[]
    for tech in random.sample(TECHS,max(1,int(1+5*t))):
        et=random.choices(ETYPES,weights=[1+3*t,1+3*t,2,3,2+3*(1-t)])[0]
        ev.append({"tech":tech,"evidence_type":et[0],"source":f"synthetic://evidence/{L}/{tech[:4]}","year":random.choice([2024,2025]),
                   "verified": et[0]!="самодекларация" and random.random()<.85})
    staff_n=int(random.randint(25,120)*size)
    fac={"staff_n":staff_n,"pubs_per_staff":round(max(0,random.gauss(3+22*f,3)),1),
         "tech_topic_share":round(min(1,max(0,random.gauss(f,.1))),2),
         "source":"агрегат по аффилиации (напр. OpenAlex), без персональных профилей"}
    unis.append({"name":n+" (демо)","region":f"Регион {1+idx%4}","programs":progs,
        "graduates":{"n_assessed":n_assessed,"competency_share":comp,
                     "source":"агрегированные результаты итогового оценивания и опросов работодателей (демо)"},
        "faculty":fac,"tech_evidence":ev})
    latent[n+" (демо)"]=.3*t+.25*g+.2*f+.25*p; comp_[n+" (демо)"]=(t,g,f,p); sizes[n+" (демо)"]=size
ROLES=["работодатель (HR)","работодатель (технический руководитель)","методист в области качества образования",
       "исследователь образования","независимый эксперт EdTech"]
experts=[]
for role in ROLES:
    sc={k:v+random.gauss(0,.05) for k,v in latent.items()}
    order=sorted(sc,key=lambda k:-sc[k])
    experts.append({"role":role,"ranking":{k:i+1 for i,k in enumerate(order)}})
def make_rank(score,noise,cover):
    names_=random.sample(list(score),cover)
    sc={k:score[k]+random.gauss(0,noise) for k in names_}
    order=sorted(sc,key=lambda k:-sc[k]); return {k:i+1 for i,k in enumerate(order)}
ext=[
 {"name":"Рейтинг-эталон 1 (демо): технологии и качество подготовки","year":2025,"expected":"высокая",
  "note":"измеряет близкое: качество подготовки и технологическую повестку","ranks":make_rank(latent,.06,9)},
 {"name":"Рейтинг-эталон 2 (демо): научная результативность","year":2025,"expected":"высокая",
  "note":"измеряет близкое: публикации, наука","ranks":make_rank({k:v[2] for k,v in comp_.items()},.08,8)},
 {"name":"Рейтинг-эталон 3 (демо): масштаб и узнаваемость","year":2025,"expected":"слабая",
  "note":"зависит от размера и репутации; сильная связь означала бы, что новый рейтинг дублирует размер","ranks":make_rank(sizes,.25,10)},
]
# история: синтетические оценки критериев 0-100 по годам (в реальных данных - снимки прошлых расчётов)
YEARS=[2022,2023,2024]
drift={n:random.uniform(-.05,.07) for n in comp_}
allv=[v for c in comp_.values() for v in c]; lo,hi=min(allv),max(allv)
for u in unis:
    t,g_,f,p=comp_[u["name"]]; h=[]
    for y in YEARS:
        d=drift[u["name"]]*(2025-y)
        sc=lambda v:round(max(0,min(100,((v-d-lo)/(hi-lo))*100+random.gauss(0,3))),1)
        h.append({"year":y,"nov":sc(t),"grad":sc(g_),"fac":sc(f),"qual":sc(p)})
    u["history"]=h
json.dump({"synthetic":True,"schema":3,"current_year":2025,"universities":unis,"experts":experts,
  "external_rankings":ext,
  "expert_protocol":"Слепая оценка по единой анкете, ранжирование вузов каждым экспертом независимо; эксперт не оценивает свой вуз."},
  open("data/demo_universities.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("ok")
