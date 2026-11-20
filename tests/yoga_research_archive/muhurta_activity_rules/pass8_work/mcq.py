import lib8,sys,re
V=lib8.mc_verses()
for pat in sys.argv[1:]:
    print('###',pat)
    for c,n,t in V:
        if re.search(pat,t):print('%d.%d'%(c,n),t)
