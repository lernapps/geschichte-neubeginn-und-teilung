# Erzeugt src/data/zonen-gebiete.yaml: grobe Zonen- und Staatsgrenzen 1945-1949 nach Längen- und Breitengraden
# (eigene Näherung nach Fachliteratur, keine Atlasseite abgezeichnet). Projektion der Grundkarte Deutschland:
# x = (Länge - 4.5) * 50.0, y = (56.5 - Breite) * 78.607. Die Karte beschneidet auf das Land; die See darf überstehen.
# Aufruf: python3 .vibe/sketches/zonen.py > src/data/zonen-gebiete.yaml
KX, KY, W, N = 50.0, 78.607, 4.5, 56.5
def P(p): return ((p[0] - W) * KX, (N - p[1]) * KY)
def path(*parts):
    out = []
    for pts in parts:
        out.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in map(P, pts)) + "Z")
    return "".join(out)
def centre(pts):
    xs, ys = zip(*map(P, pts)); return (sum(xs) / len(xs), sum(ys) / len(ys))

NAMED = {}
O = []
def add(name, *pts):
    for i, p in enumerate(pts):
        if i == 0 and name: NAMED[name] = len(O)
        O.append(p)
add(None, (8.5,54.88),(9.4,54.85),(9.95,54.8),(10.3,54.6),(11.0,54.58),(12.3,54.57),(13.7,54.72))
add("BALT", (14.35,54.2))
add(None, (14.28,53.93),(14.55,53.55),(14.35,53.0),(14.65,52.6),(14.55,52.35),(14.7,52.07),(14.72,51.9),(14.63,51.74),(14.72,51.55),(14.99,51.15),(14.82,50.88),(14.2,50.9),(13.5,50.7),(12.9,50.4),(12.5,50.4))
add("VOGT", (12.25,50.25))
add(None, (12.3,50.0),(12.85,49.3),(13.4,48.95),(13.8,48.77),(13.5,48.55),(13.0,47.8),(13.0,47.58),(12.2,47.65),(11.75,47.62),(11.25,47.42),(10.98,47.42),(10.2,47.28))
add("LINDAU", (9.68,47.56))
add(None, (9.5,47.6),(9.15,47.67),(8.65,47.7),(8.2,47.6),(7.6,47.58),(7.57,48.03),(7.8,48.57),(8.18,48.97),(8.0,49.03),(7.2,49.2),(6.95,49.2),(6.37,49.45),(6.5,49.8),(6.4,50.0),(6.3,50.25))
add("EIFEL", (6.25,50.45))
add(None, (6.25,50.55),(6.05,50.77),(6.0,51.05),(6.15,51.4),(5.98,51.8),(6.1,51.85),(7.1,52.3),(7.2,52.9),(7.2,53.3),(6.9,53.6),(7.5,54.0),(8.2,54.5))
def seg(a, b, incl_a=True, incl_b=True):
    i, j = NAMED.get(a, a), NAMED.get(b, b)
    l = O[i:j + 1] if i <= j else O[i:] + O[:j + 1]
    return l[(0 if incl_a else 1):(len(l) if incl_b else -1)]
rev = lambda l: list(reversed(l))

SBZ = [(10.85,54.25),(10.87,53.95),(10.9,53.6),(10.65,53.38),(10.95,53.2),(11.25,53.12),(11.55,53.0),(10.95,52.85),(10.95,52.6),(10.85,52.45),(10.95,52.25),(10.7,52.05),(10.55,51.7),(10.25,51.5),(10.1,51.35),(10.0,51.2),(10.0,50.85),(10.15,50.5),(10.4,50.4),(10.7,50.3),(11.2,50.4),(11.5,50.45),(11.95,50.35),(12.25,50.25)]
K = SBZ.index((10.0,51.2))
BRI_US = [(10.0,51.2),(9.65,51.42),(9.4,51.45),(9.15,51.5),(8.85,51.4),(8.6,51.3),(8.4,51.2),(8.2,51.05),(8.1,50.9),(8.05,50.78)]
BRI_FR = [(8.05,50.78),(7.75,50.68),(7.55,50.62),(7.3,50.6),(6.9,50.42),(6.6,50.4),(6.25,50.45)]
US_FR = [(8.05,50.78),(8.0,50.55),(8.1,50.4),(7.95,50.2),(7.9,49.98),(8.25,50.0),(8.37,49.63),(8.45,49.5),(8.45,49.3),(8.3,49.03),(8.2,48.93),(8.65,48.88),(9.1,48.75),(9.5,48.55),(9.95,48.45),(10.0,48.38),(10.1,48.0),(10.1,47.75),(9.9,47.6),(9.68,47.56)]

ddr = SBZ + rev(seg("BALT", "VOGT")) + [(13.7,54.72),(12.3,54.57),(11.0,54.58)]
bri = SBZ[:K] + BRI_US + BRI_FR[1:] + seg("EIFEL", len(O) - 1, False, True) + seg(0, 4) + [(10.85,54.25)]
us = SBZ[K:] + seg("VOGT", "LINDAU", False, False) + rev(US_FR) + rev(BRI_US)[1:-1]
fr = US_FR + seg("LINDAU", "EIFEL", False, True) + rev(BRI_FR)[1:-1]
brd = rev(SBZ) + rev(O[0:5]) + rev(O[NAMED["VOGT"]:]) 
pl = [(14.3,54.2),(15.0,54.5),(17.4,54.85),(17.6,54.45),(17.3,53.9),(16.6,53.45),(16.0,53.2),(15.8,52.7),(16.2,52.3),(17.0,52.0),(17.8,51.55),(18.25,51.2),(18.9,50.45),(18.6,50.3),(18.0,49.95),(17.7,50.05),(17.1,50.2),(16.6,50.2),(16.2,50.65),(15.4,50.78),(14.82,50.88),(14.99,51.15),(14.72,51.55),(14.63,51.74),(14.72,51.9),(14.7,52.07),(14.55,52.35),(14.65,52.6),(14.35,53.0),(14.55,53.55),(14.28,53.93)]
su = [(19.6,54.45),(19.6,55.0),(21.1,55.3),(22.0,55.1),(22.9,54.95),(22.85,54.35),(22.3,54.35),(20.6,54.35)]
pl2 = [(19.65,54.45),(20.6,54.35),(22.3,54.35),(22.85,54.35),(22.8,54.1),(22.5,53.7),(22.0,53.4),(21.0,53.1),(20.3,53.1),(19.4,53.3),(19.1,53.7),(19.1,54.0),(19.5,54.3)]

G = [
 ("trümmer-reich", None),
]
def rec(id, de, en, k, muster, pts, c=None, extra=None):
    x, y = c if c else centre(pts)
    print(f'- id: "{id}"\n  name: {{ "de": "{de}", "en": "{en}" }}\n  kuerzel: "{k}"\n  muster: {muster}\n  pfad: "{extra or path(pts)}"\n  x: {x:.1f}\n  y: {y:.1f}')
print("# Gebiete der Karte Deutschland 1945-1949 (grob gezeichnet, vereinfacht). Erzeugt mit .vibe/sketches/zonen.py aus eigenen")
print("# Näherungen in Längen- und Breitengraden nach Fachliteratur (Potsdamer Abkommen); keine Atlasseite abgezeichnet. Die Ränder sind Näherungen.")
rec("amerikanisch", "Amerikanische Zone", "American zone", "A", 1, us, P((10.9,49.3)))
rec("britisch", "Britische Zone", "British zone", "B", 2, bri, P((9.0,52.6)))
rec("franzoesisch", "Französische Zone", "French zone", "F", 3, fr, P((7.7,49.4)))
rec("sowjetisch", "Sowjetische Zone", "Soviet zone", "S", 4, ddr, P((12.3,52.2)))
rec("ostgebiete", "Gebiete östlich von Oder und Neiße (polnisch und sowjetisch verwaltet)", "Areas east of the Oder and Neisse (Polish and Soviet administration)", "O", 5, pl, P((16.5,52.3)), extra=path(pl, pl2, su))
bizone = SBZ + seg("VOGT", "LINDAU", False, False) + rev(US_FR) + BRI_FR[1:] + seg("EIFEL", len(O) - 1, False, True) + seg(0, 4)
rec("bizone", "Bizone (amerikanisch und britisch)", "Bizone (American and British)", "BZ", 1, bizone, P((9.5,51.5)))
rec("reich", "Deutschland im Mai 1945", "Germany in May 1945", "D", 6, O, P((10.5,51.5)), extra=path(O, pl, pl2, su))
rec("bundesrepublik", "Bundesrepublik Deutschland", "Federal Republic of Germany", "BRD", 1, brd, P((9.2,50.9)))
rec("ddr", "Deutsche Demokratische Republik", "German Democratic Republic", "DDR", 4, ddr, P((12.3,52.2)))
