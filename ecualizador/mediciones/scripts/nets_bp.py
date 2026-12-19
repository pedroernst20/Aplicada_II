import re, sys
txt = re.sub(r"\s+", " ", open(sys.argv[1], encoding="utf-8").read())
# componentes: ref -> value
comps = dict(re.findall(r'\(comp \(ref "([^"]+)"\)\s*\(value "([^"]*)"\)', txt))
nets = {}
for blk in txt.split('(net (code')[1:]:
    m = re.search(r'\(name "([^"]*)"\)', blk)
    name = m.group(1)
    nodes = re.findall(r'\(node \(ref "([^"]+)"\)\s*\(pin "([^"]+)"\)(?:\s*\(pinfunction "([^"]*)"\))?', blk)
    nets[name] = nodes
want = sys.argv[2].split(',')
for name, nodes in nets.items():
    refs = {r for r, p, f in nodes}
    hit = [f"{r}.{p}" for r, p, f in nodes if r in want or f"{r}.{p}" in want]
    if hit:
        desc = ", ".join(f"{r}.{p}({comps.get(r,'')}{'/'+f if f else ''})" for r, p, f in nodes)
        print(f"{name}: {desc}")
