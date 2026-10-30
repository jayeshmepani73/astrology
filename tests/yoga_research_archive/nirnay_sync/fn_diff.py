import ast,subprocess,sys,json
def src(rev,path): return subprocess.run(['git','-C','/tmp/amain','show',f'{rev}:{path}'],capture_output=True,text=True).stdout
def fns(code):
    t=ast.parse(code); out={}; mod=[]
    for n in t.body:
        if isinstance(n,ast.ClassDef):
            for m in n.body:
                if isinstance(m,(ast.FunctionDef,)):
                    if m.body and isinstance(m.body[0],ast.Expr) and isinstance(getattr(m.body[0],'value',None),ast.Constant) and isinstance(m.body[0].value.value,str): b=m.body[1:]
                    else: b=m.body
                    key=f'{n.name}.{m.name}'
                    # last definition wins (python semantics) but record count
                    out.setdefault(key,[]).append((ast.dump(ast.Module(body=b,type_ignores=[]))+ast.dump(m.args),m.lineno,m.end_lineno))
                else:
                    mod.append(('cls',ast.dump(m)))
        elif isinstance(n,ast.FunctionDef):
            out.setdefault(n.name,[]).append((ast.dump(ast.Module(body=n.body[1:] if (n.body and isinstance(n.body[0],ast.Expr) and isinstance(getattr(n.body[0],'value',None),ast.Constant)) else n.body,type_ignores=[]))+ast.dump(n.args),n.lineno,n.end_lineno))
        else:
            mod.append(('mod',ast.dump(n)))
    return out,mod
a,b,path=sys.argv[1],sys.argv[2],sys.argv[3]
o,om=fns(src(a,path)); n,nm=fns(src(b,path))
res={'changed':[],'removed':[],'added':[]}
for k in o:
    if k not in n: res['removed'].append((k,o[k][-1][1],o[k][-1][2]))
    elif o[k][-1][0]!=n[k][-1][0] or len(o[k])!=len(n[k]): res['changed'].append((k,o[k][-1][1],o[k][-1][2],n[k][-1][1],n[k][-1][2],len(o[k]),len(n[k])))
for k in n:
    if k not in o: res['added'].append((k,n[k][-1][1],n[k][-1][2]))
oms=set(x[1] for x in om); nms=set(x[1] for x in nm)
res['module_level_changed']=len(oms^nms)
print(json.dumps(res,indent=0))
