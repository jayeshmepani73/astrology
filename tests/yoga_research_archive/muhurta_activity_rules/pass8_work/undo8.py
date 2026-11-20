"""Remove one batch's records/corrections/NF and its ledger entry so the batch script can be re-run after a fix."""
import sys,lib8
b=sys.argv[1]
for f,k in (('rules_pass8_additions.json','records'),('corrections_pass8.json','corrections'),('nothing_found_pass8.json','pairs')):
    o=lib8.load(f);n=len(o[k]);o[k]=[x for x in o[k] if x.get('batch',x.get('pass8_batch'))!=b];lib8.save(f,o);print(f,n-len(o[k]),'removed')
L=lib8.load('pass8_work/ledger.json');L['batches'].pop(b,None);lib8.save('pass8_work/ledger.json',L)
