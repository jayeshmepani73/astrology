import sys,ds_units
w=sys.argv[1];U=ds_units.units(ds_units.DS[w])
for c,t in U:
    if any(c==k or c.startswith(k+'-') for k in sys.argv[2:]):print(c,'|',t)
