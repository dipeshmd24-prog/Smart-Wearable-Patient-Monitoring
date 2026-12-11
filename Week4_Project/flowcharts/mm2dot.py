import re,sys,textwrap
def conv(src,out):
    nodes={}; edges=[]
    pat=re.compile(r'^\s*([A-Za-z0-9_]+)(\(\[(.*?)\]\)|\{(.*?)\}|\[\[(.*?)\]\]|\[(.*?)\])?\s*$')
    for line in open(src):
        line=line.strip()
        if not line or line.startswith("flowchart"): continue
        # split into tokens by arrows
        toks=re.split(r'\s*(--\s*[^>]*?\s*-->|-->)\s*',line)
        items=[]; 
        for k,t in enumerate(toks):
            if k%2==0:
                m=pat.match(t); assert m,(line,t)
                nid=m.group(1)
                if m.group(2):
                    if m.group(3) is not None: nodes[nid]=("term",m.group(3))
                    elif m.group(4) is not None: nodes[nid]=("dec",m.group(4))
                    elif m.group(5) is not None: nodes[nid]=("sub",m.group(5))
                    else: nodes[nid]=("proc",m.group(6))
                nodes.setdefault(nid,("proc",nid)); items.append(nid)
            else:
                lab=re.sub(r'^--\s*|\s*-->$','',t).strip(); items.append(lab if t!="-->" else "")
        for k in range(0,len(items)-2,2): edges.append((items[k],items[k+2],items[k+1]))
    def wrap(t,w):
        out=[]
        for part in t.replace("<br/>"," ").split("\n"): out+=textwrap.wrap(part,w) or [""]
        return "\\n".join(x.replace('"',"'") for x in out)
    L=['digraph G{rankdir=TB;newrank=true;nodesep=0.28;ranksep=0.32;splines=true;bgcolor=white;node [fontname="Helvetica",fontsize=11,margin="0.10,0.06"];edge [fontname="Helvetica-Bold",fontsize=10,arrowsize=.7];']
    for n,(k,t) in nodes.items():
        if k=="term": L.append(f'{n} [label="{wrap(t,30)}",shape=box,style="rounded,filled",fillcolor="#DCE6F2",color="#1F3A5F"];')
        elif k=="dec": L.append(f'{n} [label="{wrap(t,22)}",shape=diamond,style=filled,fillcolor="#FFF2CC",color="#B8860B",margin="0.02,0.02"];')
        elif k=="sub": L.append(f'{n} [label="{wrap(t,26)}",shape=box,style="filled,bold",fillcolor="#D5E8D4",color="#2E7D32"];')
        else:
            red = "STOP" in t
            L.append(f'{n} [label="{wrap(t,34)}",shape=box,style=filled,fillcolor="{"#F8CECC" if red else "white"}",color="{"#B71C1C" if red else "#555555"}"];')
    for a,b,l in edges: L.append(f'{a} -> {b}'+(f' [label=" {l} ",fontcolor="#1F3A5F"]' if l else '')+';')
    L.append("}"); open(out,"w").write("\n".join(L))
for f in sys.argv[1:]: conv(f+".mmd",f+".dot")
