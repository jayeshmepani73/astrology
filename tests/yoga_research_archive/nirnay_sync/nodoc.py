import ast,sys
src=open('/workspace/astro_733/astrology/yogas/engine.py').read()
lines=src.split('\n')
t=ast.parse(src)
a,b=int(sys.argv[1]),int(sys.argv[2])
skip=set()
for n in ast.walk(t):
    if isinstance(n,(ast.FunctionDef,ast.ClassDef)) and n.body and isinstance(n.body[0],ast.Expr) and isinstance(getattr(n.body[0],'value',None),ast.Constant) and isinstance(n.body[0].value.value,str):
        d=n.body[0]; skip.update(range(d.lineno,d.end_lineno+1))
for i in range(a,b+1):
    if i in skip: continue
    l=lines[i-1]
    if l.strip().startswith('#') or not l.strip(): continue
    print(i,l)
