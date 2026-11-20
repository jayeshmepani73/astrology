import add8
lc='sources/pass8/sg/transcriptions_pass8_sg.txt'
U='https://archive.org/details/kuob-samskara-ganapati-by-yagnika-sri-rama-krishna-shar'
m=dict(source_work='Samskara Ganapati (Ramakrishna Pandit)',source_class='nibandha',text_type='samskara_nibandha',url=U,witness='samskara_ganapati_scan',source_set='core_29',core_29_text='Samskara Ganapati (Pandit Sri Rama Krsna 1938)',
 edition='Sasutra Samskara Ganapati, ed. Dhundhiraja Sastri and Martanda Sastri, Chowkhamba Sanskrit Series, Benares 1938; archive.org scan (Nepal Sanskrit University copy, eGangotri); cited by image leaf n and printed page where seen on the image')
D='direct_activity';C='contextual_activity';G='general_rule_auspicious_acts_scope_stated_by_source';E='general_entry_rule_entry_type_not_specified'
def r(a,f,q,n,page,auth,tag,sec,interp,pol,**kw):
    loc='image n%d'%n+(', p.%s'%page if page else '')
    d=dict(activity=a,factor=f,quote=q,quote_kind='TRANSCRIBED',local_copy=lc,source_activity_pair_support=tag,basis=sec+(' — '+auth+' quoted' if auth else ''),
      citation='Samskara Ganapati (Ramakrishna) %s, %s'%(sec,loc),cv=loc,polarity=pol,interp=interp,scan_image='sources/pass8/sg/sg_n%d.jpg'%n)
    if auth:d['quoted_authority']=auth
    d.update(kw);return d
def nf(a,searched,note):return dict(activity=a,work=m['source_work'],core_29_text=m['core_29_text'],source_set='core_29',edition=m['edition'],local_copy='sources/pass8/sg/sg_search.txt',searched=searched,result='no timing rule stated for this activity',note=note)
