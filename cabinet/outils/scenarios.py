#!/usr/bin/env python3
"""Scénarios de L'Envers du Business, du 27/12/2026 au 31/12/2027.
usage : python3 scenarios.py      (aucune dépendance)
Tout ce qui est réglable est en haut. Étiquettes : [M] mesuré, [H] hypothèse.
"""
import datetime as dt, random, statistics as st
J = dt.timedelta(days=1); D0 = dt.date(2026, 12, 27); FIN = dt.date(2027, 12, 31)

# ---- Départ ----
ABOS0 = 6                       # [M] page publique, 27/12/2026
HEURES0 = 6.5                   # [H] entre 5 et 8 h, vidéos longues ; comptées au 15/12/2026
QUALIF = 0.90                   # [H] part des heures de Studio retenue comme « qualifiée »
# Arrivée des vues : 35 % à 2 j, 60 % à 7 j, 85 % à 28 j, 100 % à 90 j  [H, reprise du cabinet CurioScope]
PALIERS = [(0, 0), (2, .35), (7, .60), (28, .85), (90, 1.0)]

# ---- Durées en secondes [M] Kit et fichiers de montage, 27/12/2026 ; Costco, GiFi et Lidl v2 : fin de la voix ----
STOCK = [("2026-12-29", "Costco", 326), ("2027-01-01", "Basic-Fit", 556), ("2027-01-05", "Soldes", 480),
 ("2027-01-08", "Nike", 486), ("2027-01-12", "Banques", 441), ("2027-01-15", "GiFi", 551),
 ("2027-01-19", "Netflix", 503), ("2027-01-22", "Médicaments", 531), ("2027-01-26", "Marques", 461),
 ("2027-01-29", "MDD", 528), ("2027-02-02", "Ski", 489), ("2027-02-05", "Roses", 559),
 ("2027-02-09", "Parfums", 563), ("2027-02-12", "IKEA", 506), ("2027-02-16", "iPhone", 413),
 ("2027-02-19", "Écoles", 380), ("2027-02-23", "Coca", 387), ("2027-02-26", "Tesla", 423),
 ("2027-03-02", "Uber Eats", 335), ("2027-03-05", "Imprimantes", 401), ("2027-03-09", "Decathlon", 395),
 ("2027-03-12", "Assurance", 322), ("2027-03-16", "Pâques", 372), ("2027-03-19", "Lidl v2", 312),
 ("2027-03-23", "Lunettes", 368), ("2027-03-26", "Temu", 375)]
STOCK = [(dt.date.fromisoformat(d), n, s) for d, n, s in STOCK]
REPRISE = [(dt.date(2027, 4, 2) + 7 * i * J, f"reprise {i+1}", 600) for i in range(39)]   # 1 par semaine

def part(age):
    if age <= 0: return 0
    for (a, x), (b, y) in zip(PALIERS, PALIERS[1:]):
        if age <= b: return x + (y - x) * (age - a) / (b - a)
    return 1.0

def simule(videos, vues, minutes, vues_par_abo, rpm=2.1):
    """vues(date, nom, i) -> vues à 90 jours ; minutes(date, nom, i) -> minutes regardées par vue."""
    N = (FIN - D0).days + 1
    hj = [0.0] * (N + 1); vj = [0.0] * (N + 1)
    for i, (d, n, s) in enumerate(videos):
        V = vues(d, n, i); m = minutes(d, n, i)
        for k in range(N):
            a = (D0 + k * J - d).days + 1
            x = V * (part(a) - part(a - 1)) if a > 0 else 0
            vj[k] += x; hj[k] += x * m / 60 * QUALIF
    cv = 0; abos = ABOS0; r = dict(dates={}, argent=0.0, suivi={}); admis = None; bas = None; maxh = 0
    for k in range(N):
        j = D0 + k * J; cv += vj[k]; abos = ABOS0 + cv / vues_par_abo
        h = sum(hj[max(0, k - 364):k + 1]) + (HEURES0 if (j - dt.date(2026, 12, 15)).days < 365 else 0)
        maxh = max(maxh, h)
        recentes = sum(1 for d, _, _ in videos if 0 <= (j - d).days < 90)
        for cle, ok in (("500 abonnés", abos >= 500), ("1 000 abonnés", abos >= 1000), ("3 000 h", h >= 3000), ("8 000 h", h >= 8000),
                        ("palier bas (500 + 3 000 h + 3 vidéos en 90 j)", abos >= 500 and h >= 3000 and recentes >= 3),
                        ("palier annonces (1 000 + 8 000 h)", abos >= 1000 and h >= 8000)):
            if ok: r["dates"].setdefault(cle, j)
        a = r["dates"].get("palier annonces (1 000 + 8 000 h)")
        if a and (j - a).days >= 30: r["argent"] += vj[k] / 1000 * rpm     # réponse : environ un mois
        if j in (dt.date(2027, 1, 31), dt.date(2027, 3, 31), dt.date(2027, 6, 30), FIN): r["suivi"][j] = (round(cv), round(h), round(abos))
    r["sommet"] = maxh; r["vues"] = cv; return r

def affiche(titre, r):
    print("\n##", titre); f = lambda d: d.strftime("%d/%m/%Y")
    for j, (v, h, a) in r["suivi"].items(): print(f"  {f(j)} : {v:>8,} vues, {h:>6,} h qualifiées sur 365 j, {a:>5,} abonnés".replace(",", " "))
    print(f"  sommet des heures : {r['sommet']:.0f} h ; publicité 2027 après admission : {r['argent']:.0f} €")
    for c in ("500 abonnés", "1 000 abonnés", "3 000 h", "8 000 h", "palier bas (500 + 3 000 h + 3 vidéos en 90 j)", "palier annonces (1 000 + 8 000 h)"):
        print(f"  {c} : {f(r['dates'][c]) if c in r['dates'] else 'jamais en 2027'}")

C = lambda x: (lambda d, n, i: x)
G = dt.date(2027, 1, 19)                  # la vidéo qui part, exemple : Netflix
def boom(V, apres): return lambda d, n, i: V if d == G else (150 if d < G else apres)
def scenarios():
    for nom, vids in (("STOCK SEUL (fin le 26/03)", STOCK), ("STOCK + 1 VIDÉO PAR SEMAINE dès le 02/04", STOCK + REPRISE)):
        print("\n" + "=" * 20, nom)
        affiche("PRUDENT : 150 vues, 2:50, 1 abonné pour 435 vues", simule(vids, C(150), C(2.83), 435))
        affiche("BON : 1 500 vues, 3:30, 1 abonné pour 250 vues", simule(vids, C(1500), C(3.5), 250))
        affiche("EXPLOSE : 150 000 vues à 3:45 le 19/01, puis 1 500 par vidéo, 1 pour 435", simule(vids, boom(150000, 1500), lambda d, n, i: 3.75 if d == G else 3.5, 435))
        affiche("EXPLOSE, abonnements généreux : pareil, 1 pour 175", simule(vids, boom(150000, 1500), lambda d, n, i: 3.75 if d == G else 3.5, 175))
        affiche("EXPLOSE FORT : 400 000 vues, puis 5 000 par vidéo, 1 pour 435", simule(vids, boom(400000, 5000), lambda d, n, i: 3.75 if d == G else 3.5, 435))

def seuils():
    print("\n==== Vues qu'UNE vidéo doit faire (heures : vues = heures x 60 / minutes / qualification)")
    print("durée | regardé | minutes | 3 000 h | 8 000 h | 8 000 h si tout est qualifié")
    for L in (7, 10, 14):
        for p in (.30, .37, .45):
            m = L * p; print(f"{L} min | {p:.0%} | {int(m)}:{round(m%1*60):02d} | {3000*60/m/QUALIF:,.0f} | {8000*60/m/QUALIF:,.0f} | {8000*60/m:,.0f}".replace(",", " "))
    print("\n==== Vues nécessaires pour les abonnés")
    for x in (175, 250, 435, 640): print(f"1 abonné pour {x} vues : 500 abonnés = {494*x:,} vues ; 1 000 = {994*x:,} vues".replace(",", " "))
    for n, lib in ((26, "stock"), (104, "2 par semaine sur un an"), (52, "1 par semaine sur un an")):
        print(f"moyenne par vidéo pour 8 000 h à 3:30 avec {n} vidéos ({lib}) : {8000*60/3.5/QUALIF/n:,.0f} vues".replace(",", " "))

# ---- Vues des petites chaînes comparables [M] pages publiques, relevé du 27/12/2026, chiffres arrondis par YouTube.
# 17 chaînes françaises « marques et business » trouvées par recherche. Jeunes vidéos comprises. Les chaînes invisibles manquent.
def tirage():
    import os, json
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "donnees", "chaines_comparables_2026-12-27.json")
    ch = {k: v for k, v in json.load(open(p))["cohorte"].items()}
    random.seed(1); N = 40000
    print("\n==== Tirage au sort : une chaîne de l'échantillon, puis 26 vidéos dans ses vues")
    for nom, noms in (("17 chaînes", list(ch)), ("sans Brandeo", [k for k in ch if k != "Brandeo"])):
        for n in (26, 65):
            c = {s: 0 for s in (1000, 5000, 10000, 50000, 100000)}; tot = []
            for _ in range(N):
                L = ch[random.choice(noms)]; x = [random.choice(L) for _ in range(n)]; tot.append(sum(x)); M = max(x)
                for s in c: c[s] += M >= s
            ok = sum(t * 3.5 / 60 * QUALIF >= 8000 for t in tot) / N; okb = sum(t * 3.5 / 60 * QUALIF >= 3000 and t / 435 >= 494 for t in tot) / N
            print(f"{nom}, {n} vidéos : " + ", ".join(f"au moins une à {s:,} = {v/N:.0%}".replace(",", " ") for s, v in c.items()) + f" ; 8 000 h = {ok:.0%} ; 3 000 h et 500 abonnés = {okb:.0%} ; total médian {st.median(tot):,.0f} vues".replace(",", " "))

if __name__ == "__main__":
    s = [x for _, _, x in STOCK if x]; print(f"Stock : {len(STOCK)} vidéos, durée moyenne {sum(s)/len(s)/60:.1f} min (sur {len(s)}), {sum(x>=480 for x in s)} de 8 min ou plus")
    seuils(); scenarios(); tirage()
