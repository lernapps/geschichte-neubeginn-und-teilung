# Setzt in Flow-Maps { de: …, en: … } beide Texte in Anführungszeichen (YAML-Falle: Komma im Text).
import re, sys
pat = re.compile(r'\{\s*de:\s*(?!")(.*?)\s*,\s*en:\s*(?!")(.*?)\s*,?\s*\}', re.S)
def q(s): return '"' + re.sub(r'\s+', ' ', s).strip().replace('\\', '\\\\').replace('"', '\\"') + '"'
for f in sys.argv[1:]:
    t = open(f).read()
    n = pat.sub(lambda m: m.group(0) if m.group(1).lstrip().startswith('"') else '{ de: %s, en: %s }' % (q(m.group(1)), q(m.group(2))), t)
    open(f, 'w').write(n)
