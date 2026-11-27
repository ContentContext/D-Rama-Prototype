"""Synthetic, fictional dataset for the Datarama-style mapping tool prototype.

Every name is generated. Any resemblance to a real person or company is coincidental.
Output: data.json  {meta, e:[[id,type,name,native,country,status,flag,net,extra]], r:[[src,tgt,type,label,source,detail]]}
"""
import json, random, itertools, datetime

R = random.Random(2016)

COUNTRIES = {
    "China": "cn", "Hong Kong": "hk", "Malaysia": "my", "Indonesia": "id",
    "Singapore": "sg", "Thailand": "th", "Philippines": "ph",
}
# conglomerate home countries, weighted like the design (clusters by country)
HOMES = ["China"] * 4 + ["Hong Kong"] * 4 + ["Malaysia"] * 3 + ["Indonesia"] * 3 + ["Singapore"] * 2 + ["Thailand"]

CN_SUR = [("Chong", "钟"), ("Wong", "黄"), ("Lam", "林"), ("Tan", "陈"), ("Lau", "刘"), ("Ho", "何"),
          ("Kwok", "郭"), ("Leung", "梁"), ("Yip", "叶"), ("Cheung", "张"), ("Mak", "麦"), ("Fung", "冯"),
          ("Tse", "谢"), ("Lo", "罗"), ("Siu", "萧"), ("Kong", "江"), ("Tang", "邓"), ("Hui", "许")]
CN_GIV = [("Wai", "伟"), ("Ming", "明"), ("Kin", "建"), ("Hei", "熙"), ("Yan", "欣"), ("Chun", "俊"),
          ("Ling", "玲"), ("Fai", "辉"), ("Mei", "美"), ("Hong", "宏"), ("Kit", "杰"), ("Sum", "森"),
          ("Wing", "荣"), ("Tak", "德"), ("Lok", "乐"), ("Shan", "珊"), ("Bo", "宝"), ("Yee", "仪")]
EN_GIV = ["David", "John", "Michael", "Grace", "Vivian", "Henry", "Raymond", "Alice", "Peter", "Stella",
          "Kenneth", "Irene", "Edmund", "Joyce", "Victor", "Cindy", "Felix", "Doris", "Samuel", "Helen"]
MY_GIV = ["Ahmad", "Siti", "Faizal", "Nurul", "Hafiz", "Aisyah", "Rizal", "Zainab", "Iskandar", "Farah"]
MY_SUR = ["bin Rahman", "binti Osman", "bin Ismail", "binti Yusof", "bin Hashim", "binti Salleh"]
ID_GIV = ["Budi", "Sri", "Agus", "Dewi", "Hendra", "Ratna", "Joko", "Indah", "Teguh", "Wulan", "Arif", "Lestari"]
ID_SUR = ["Santoso", "Wijaya", "Halim", "Gunawan", "Susanto", "Kusuma", "Tanoto", "Hartono", "Salim", "Setiadi"]
TH_GIV = ["Somchai", "Niran", "Kanya", "Prasert", "Malee", "Anan", "Suda", "Wichai"]
TH_SUR = ["Chaiyaporn", "Srisuk", "Rattanakul", "Wongsakul", "Boonmee", "Thongchai"]

ROOTS = [("Kinmara", None), ("Jadeport", "玉港"), ("Sunwell", "日泉"), ("Harbourline", "港线"), ("Goldreed", "金苇"),
         ("Pearlbridge", "珠桥"), ("Redcliff", "赤崖"), ("Tidewater", "潮水"), ("Silverpine", "银松"), ("Lotusgate", "莲门"),
         ("Eastmere", "东湖"), ("Crestmont", "峰岭"), ("Monsoon", None), ("Orchidvale", "兰谷"), ("Ironbay", "铁湾"),
         ("Bluepeak", "蓝峰"), ("Cinnabar", "朱砂"), ("Halcyon", None), ("Meridian", None), ("Verdant", None),
         ("Sapphire", "蓝宝"), ("Kestrel", None), ("Amberline", "琥珀"), ("Northgate", "北门"), ("Palmshore", None)]
SECTORS = [("Industrial", "实业"), ("Properties", "置业"), ("Logistics", "物流"), ("Shipping", "航运"), ("Energy", "能源"),
           ("Finance", "金融"), ("Resources", "资源"), ("Plantations", None), ("Retail", "零售"), ("Holdings", "控股"),
           ("Construction", "建设"), ("Capital", "资本"), ("Telecom", "电讯"), ("Mining", "矿业"), ("Hotels", "酒店"),
           ("Foods", "食品"), ("Pharma", "医药"), ("Trading", "贸易"), ("Ventures", "创投"), ("Textiles", "纺织")]
SUFFIX = {"China": "Co. Ltd", "Hong Kong": "Ltd", "Malaysia": "Sdn Bhd", "Indonesia": "PT", "Singapore": "Pte Ltd",
          "Thailand": "Public Co.", "Philippines": "Inc."}

GOV = {
    "China": [("National People's Congress (fictional delegation)", "legislature"), ("Provincial Political Consultative Committee", "advisory body")],
    "Hong Kong": [("Legislative Council functional constituency", "legislature"), ("Hong Kong Trade Advisory Board", "advisory body")],
    "Malaysia": [("State Assembly of Selangor (fictional seat)", "legislature"), ("United Progress Front", "political party")],
    "Indonesia": [("People's Consultative Assembly (fictional seat)", "legislature"), ("Nusantara Unity Party", "political party")],
    "Singapore": [("Economic Strategies Council", "advisory body")],
    "Thailand": [("National Reform Assembly (fictional seat)", "legislature"), ("Siam Prosperity Party", "political party")],
    "Philippines": [("House Committee on Trade (fictional)", "legislature")],
}
ORGS = [("Pacific Rim Business Club", "Hong Kong", "business club"), ("Straits Chinese Chamber of Commerce", "Singapore", "chamber"),
        ("Jakarta Alumni Society of Commerce", "Indonesia", "alumni network"), ("Lion City Rotary Circle", "Singapore", "business club"),
        ("South China Trade Federation", "China", "chamber"), ("Penang Merchants Guild", "Malaysia", "guild"),
        ("Bangkok Industrialists Forum", "Thailand", "business club"), ("Asean Family Business Institute", "Singapore", "educational"),
        ("Kowloon Charitable Foundation", "Hong Kong", "charity"), ("Shanghai Overseas Returnees Association", "China", "alumni network"),
        ("Manila Polo Circle", "Philippines", "business club"), ("Kuala Lumpur Golf Fellowship", "Malaysia", "business club")]

PERSONAL = ["son", "daughter", "spouse", "brother", "sister", "cousin", "nephew", "son-in-law", "close associate"]
PERS_DETAIL = {"son": ["potential successor", ""], "daughter": ["potential successor", ""], "close associate": ["reported", ""]}
PROF = ["CEO", "chairman", "director", "CFO", "non-executive director", "company secretary", "legal representative", "COO"]
POLI = ["member", "delegate", "adviser", "former member", "donor"]
COMM = ["major supplier", "major customer", "joint venture partner", "distribution partner", "lender"]
SOURCES = ["official"] * 72 + ["media"] * 14 + ["unconfirmed"] * 9 + ["leaked"] * 5

ents, rels = [], []
relkey = set()


def add_e(t, name, native, country, status="active", flag=0, net=-1, extra=None):
    ents.append([len(ents), t, name, native, country, status, flag, net, extra or {}])
    return len(ents) - 1


def add_r(a, b, t, label, src=None, detail=""):
    k = (min(a, b), max(a, b), t)
    if a == b or k in relkey:
        return
    relkey.add(k)
    rels.append([a, b, t, label, src or R.choice(SOURCES), detail])


def person(country, sur=None):
    if country in ("China", "Hong Kong") or (country in ("Malaysia", "Singapore", "Indonesia", "Thailand") and R.random() < .45):
        s = sur or R.choice(CN_SUR)
        g1, g2 = R.sample(CN_GIV, 2)
        if R.random() < .45 and country != "China":
            return f"{R.choice(EN_GIV)} {s[0]} {g1[0]}{g2[0].lower()}", s[1] + g1[1] + g2[1], s
        return f"{s[0]} {g1[0]}{g2[0].lower()}", s[1] + g1[1] + g2[1], s
    if country == "Malaysia":
        return f"{R.choice(MY_GIV)} {R.choice(MY_SUR)}", "", None
    if country == "Indonesia":
        return f"{R.choice(ID_GIV)} {R.choice(ID_SUR)}", "", None
    if country == "Thailand":
        return f"{R.choice(TH_GIV)} {R.choice(TH_SUR)}", "", None
    return f"{R.choice(EN_GIV)} {R.choice(['Reyes', 'Santos', 'Cruz', 'Lim', 'Go', 'Sy'])}", "", None


used_names = set()


def cname(root, country):
    for _ in range(50):
        sec = R.choice(SECTORS)
        nm = f"{root[0]} {sec[0]} {SUFFIX[country]}" if country != "Indonesia" else f"PT {root[0]} {sec[0]}"
        if nm not in used_names:
            used_names.add(nm)
            native = (root[1] + sec[1] + "有限公司") if (root[1] and sec[1] and country in ("China", "Hong Kong")) else ""
            return nm, native
    return nm + " II", ""


# government & organisation groups
gov_ids = {c: [add_e("government", n, "", c, "active", 0, -1, {"type": t}) for n, t in v] for c, v in GOV.items()}
org_ids = [add_e("organisation", n, "", c, "active", 0, -1, {"type": t}) for n, c, t in ORGS]

roots = R.sample(ROOTS, 17)
cong_ids, net_people, net_companies = [], {}, {}
for ni, (root, home) in enumerate(zip(roots, HOMES)):
    sur = R.choice(CN_SUR) if home in ("China", "Hong Kong", "Singapore") or R.random() < .5 else None
    # family group + head of family
    head_name, head_native, s = person(home, sur)
    fam_name = (f"{s[0]} family" if s else head_name.split()[-1] + " family")
    fam = add_e("family", fam_name, (s[1] + "氏家族") if s else "", home, "active", 0, ni)
    head = add_e("individual", head_name, head_native, home, "deceased" if R.random() < .25 else "active", 0, ni,
                 {"nationality": {"China": "Chinese", "Hong Kong": "Chinese (Hong Kong)", "Malaysia": "Malaysian", "Indonesia": "Indonesian",
                                  "Singapore": "Singaporean", "Thailand": "Thai"}[home], "pep": R.random() < .6})
    ents[fam][8]["head"] = head
    cname_ = f"{root[0].upper()} {R.choice(['INTERNATIONAL', 'GROUP', 'HOLDINGS', 'CORPORATION'])}"
    cong = add_e("conglomerate", cname_, (root[1] + "集团") if root[1] else "", home, "active", 0, ni, {"family": fam})
    ents[fam][8]["conglomerate"] = cong
    ents[head][8]["family"] = fam
    cong_ids.append(cong)
    add_r(head, fam, "personal", "head of family", "official")
    add_r(fam, cong, "shareholder", "ultimate beneficial owner", "official", f"{R.randint(38, 78)}%")
    add_r(head, cong, "professional", "founder", "official")

    # family members
    people = [head]
    for _ in range(R.randint(4, 9)):
        nm, nat, _s = person(home, sur)
        p = add_e("individual", nm, nat, home, R.choice(["active"] * 9 + ["deceased"]), 0, ni,
                  {"nationality": ents[head][8]["nationality"], "pep": R.random() < .3, "family": fam})
        rel = R.choice(PERSONAL[:-1])
        add_r(head, p, "personal", rel, R.choice(["official"] * 6 + ["media", "unconfirmed"]), R.choice(PERS_DETAIL.get(rel, [""])))
        add_r(p, fam, "personal", "family member", "official")
        people.append(p)
    # executives / associates
    for _ in range(R.randint(30, 60)):
        c = home if R.random() < .75 else R.choice(list(COUNTRIES))
        nm, nat, _s = person(c)
        p = add_e("individual", nm, nat, c, "active", 1 if R.random() < .012 else 0, ni,
                  {"nationality": {"China": "Chinese", "Hong Kong": "Chinese (Hong Kong)", "Malaysia": "Malaysian", "Indonesia": "Indonesian",
                                   "Singapore": "Singaporean", "Thailand": "Thai", "Philippines": "Filipino"}[c], "pep": R.random() < .12})
        people.append(p)

    # companies in a subsidiary tree
    comps = []
    n_comp = R.randint(35, 80)
    frontier = [cong]
    for i in range(n_comp):
        c = home if R.random() < .7 else R.choice(list(COUNTRIES)[:6])
        nm, nat = cname(root if R.random() < .7 else R.choice(ROOTS), c)
        st = R.choice(["active"] * 14 + ["inactive", "dissolved"])
        co = add_e("company", nm, nat, c, st, 1 if R.random() < .015 else 0, ni,
                   {"type": R.choice(["private"] * 3 + ["public"]), "family": fam})
        parent = R.choice(frontier[-12:])
        pct = R.choice([100, 100, 100, 75, 60, 51, 49, 35])
        add_r(parent, co, "subsidiary", "direct ownership" if pct >= 50 else "minority stake", "official", f"{pct}%")
        frontier.append(co)
        comps.append(co)
    # professional roles
    for p in people:
        for co in R.sample(comps, R.randint(1, 4)):
            add_r(p, co, "professional", R.choice(PROF), R.choice(["official"] * 8 + ["media"]))
    # family shareholdings
    for p in people[: 1 + len(people) // 6]:
        for co in R.sample(comps, R.randint(1, 3)):
            add_r(p, co, "shareholder", R.choice(["shareholder", "ultimate beneficial owner", "nominee shareholder"]),
                  R.choice(SOURCES), f"{R.randint(3, 55)}%")
    # political ties
    for p in R.sample(people, max(2, len(people) // 8)):
        c = ents[p][4]
        g = R.choice(gov_ids.get(c) or gov_ids["Singapore"])
        y0 = R.randint(1975, 2012)
        lbl = R.choice(POLI)
        add_r(p, g, "political", lbl, R.choice(SOURCES), f"{y0} – {y0 + R.randint(2, 14) if lbl == 'former member' or R.random() < .4 else 'present'}")
        ents[p][8]["pep"] = True
    for p in R.sample(people, max(1, len(people) // 10)):
        add_r(p, R.choice(org_ids), "political", R.choice(["member", "board member", "patron"]), R.choice(SOURCES))
    net_people[ni], net_companies[ni] = people, comps

# extra standalone family groups (smaller business families)
for _ in range(14):
    home = R.choice(list(COUNTRIES)[:6])
    ni = R.randrange(17)
    nm, nat, s = person(home)
    fam = add_e("family", (f"{s[0]} family" if s else nm.split()[-1] + " family"), (s[1] + "氏家族") if s else "", home, "active", 0, ni)
    head = add_e("individual", nm, nat, home, "active", 0, ni, {"nationality": "", "pep": False, "family": fam})
    ents[fam][8]["head"] = head
    ents[head][8]["family"] = fam
    add_r(head, fam, "personal", "head of family", "official")
    for co in R.sample(net_companies[ni], 3):
        add_r(fam, co, "shareholder", "shareholder", R.choice(SOURCES), f"{R.randint(5, 30)}%")
    for _ in range(3):
        nm2, nat2, _ = person(home, s)
        p = add_e("individual", nm2, nat2, home, "active", 0, ni, {"nationality": "", "pep": R.random() < .2, "family": fam})
        add_r(head, p, "personal", R.choice(PERSONAL[:-1]), "official")
        net_people[ni].append(p)

# cross-network links: commercial, litigation, professional interlocks, personal ties
pairs = list(itertools.combinations(range(17), 2))
affinity = {pr: R.random() ** 2.2 for pr in pairs}
for (a, b), w in affinity.items():
    same = ents[cong_ids[a]][4] == ents[cong_ids[b]][4]
    n = int(w * (90 if same else 55))
    for _ in range(n):
        k = R.random()
        if k < .45:
            add_r(R.choice(net_companies[a]), R.choice(net_companies[b]), "commercial", R.choice(COMM), R.choice(SOURCES))
        elif k < .6:
            add_r(R.choice(net_companies[a]), R.choice(net_companies[b]), "litigation", "lawsuit", R.choice(["official"] * 3 + ["media"]),
                  f"#{R.randint(10**8, 10**9 - 1)} · {R.choice(['contract dispute', 'shareholder dispute', 'unpaid debts', 'IP infringement', 'winding-up petition'])}, filed {R.randint(2004, 2017)}")
        elif k < .85:
            add_r(R.choice(net_people[a]), R.choice(net_companies[b]), "professional", R.choice(["non-executive director", "director", "adviser"]), R.choice(SOURCES))
        else:
            add_r(R.choice(net_people[a]), R.choice(net_people[b]), "personal", R.choice(["spouse", "cousin", "close associate", "brother-in-law"]),
                  R.choice(["official", "media", "unconfirmed"]))
# conglomerate-level shareholdings
for (a, b), w in affinity.items():
    if w > .55:
        add_r(cong_ids[a], cong_ids[b], "shareholder", "cross-shareholding", "official", f"{R.randint(2, 19)}%")

meta = {
    "title": "Synthetic network for the Datarama mapping tool prototype",
    "generated": datetime.date(2026, 11, 27).isoformat(),
    "seed": 2016,
    "note": "All entities, names and relationships are fictional and generated by gen.py.",
}
out = {"meta": meta, "e": ents, "r": rels}
json.dump(out, open("data.json", "w"), ensure_ascii=False, separators=(",", ":"))
from collections import Counter
print(len(ents), len(rels), Counter(e[1] for e in ents), Counter(r[2] for r in rels), Counter(r[4] for r in rels))
