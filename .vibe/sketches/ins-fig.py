# Fügt ein figure-Feld mit Bild und Nachweis vor einem Anker in eine Seite ein.
import sys, json
def fig(img, alt_de, alt_en, cap_de, cap_en, src, auth, lic, ind="      "):
    q = lambda s: json.dumps(s, ensure_ascii=False)
    return (f"{ind}- type: figure\n{ind}  image: images/{img}.jpg\n{ind}  alt:\n{ind}    de: {q(alt_de)}\n{ind}    en: {q(alt_en)}\n"
            f"{ind}  caption:\n{ind}    de: {q(cap_de)}\n{ind}    en: {q(cap_en)}\n{ind}  source: {src}\n{ind}  author: {q(auth)}\n{ind}  licence: {lic}\n")
def ins(path, anchor, block):
    s = open(path).read(); i = s.index(anchor); s = s[:i] + block + s[i:]; open(path, 'w').write(s)
