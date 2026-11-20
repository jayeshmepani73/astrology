import add8
lc='sources/pass8/sk/transcriptions_pass8_sk.txt'
U='https://archive.org/details/samskarakaustubhaanatadevaed.wasudevalakshmanashastripaniskarnirnayasagarpress1916'
m=dict(source_work='Samskara Kaustubha (Anantadeva)',source_class='nibandha',text_type='samskara_nibandha',url=U,witness='samskara_kaustubha_scan',source_set='core_29',core_29_text='Samskara Kaustubha (Anantadeva, NSP 1916)',
 edition='Nirnaya Sagar Press 1916, ed. Wasudeva Lakshmana Shastri Paniskar; archive.org page images (pothi format); cited by image number and printed margin folio where visible')
D='direct_activity';C='contextual_activity';G='general_rule_auspicious_acts_scope_stated_by_source'
def r(a,f,q,n,folio,auth,tag,sec,interp,pol,**kw):
    loc='image n%d'%n+(', margin folio %s'%folio if folio else '')
    d=dict(activity=a,factor=f,quote=q,quote_kind='TRANSCRIBED',local_copy=lc,source_activity_pair_support=tag,basis=sec+(' — '+auth+' quoted' if auth else ''),
      citation='Samskara Kaustubha (Anantadeva) %s, %s'%(sec,loc),cv=loc,polarity=pol,interp=interp,scan_image='sources/pass8/sk/sk_n%d.jpg'%n)
    if auth:d['quoted_authority']=auth
    d.update(kw);return d
