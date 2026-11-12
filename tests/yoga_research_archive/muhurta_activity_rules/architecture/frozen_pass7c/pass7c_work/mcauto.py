import json,sys,re
sys.path.insert(0,'pass7c_work');import mc,lib7c as L
for m in 'd1_vivah d2_simant d3_griha d4_travel d5_sagai_chhathi'.split():__import__(m)
ST={'garbhadhana':['गर्भाधान','स्वपत्नीगमे','ऋतु'],'pumsavana':['पुंसवन'],'jatakarma':['जातकर्म','जात'],'namkarana':['नाम'],'nishkramana':['निष्क्रम'],
'annaprashana':['अन्नप्राशन','अन्नाशन','प्राशन','अन्न'],'mundan_chudakarana':['चौल','चूडा','क्षौर','मुण्डन'],'karnavedha':['कर्णवेध','श्रुतिवेध','कर्ण'],
'vidyarambha':['लिपि','विद्या','अक्षर'],'upanayana':['व्रत','उपनय','मौञ्जी'],'keshanta':['केशान्त','गोदान'],'samavartana':['समावर्तन'],
'bhoomi_pujan_shilanyas':['गृहारम्भ','शिला','खात','गृहकर्म','वास्तु'],'vastu_shanti':['वास्तु'],'property_purchase':['भूमि','गृह','क्रय'],
'vehicle_purchase':['वाहन','यान','रथ','गज','अश्व'],'gold_jewellery_purchase':['स्वर्ण','हेम','भूषण'],'business_shop_opening':['विपणि','पण्य','क्रय','वाणिज्य','आपण'],
'new_job':['सेवा','सेव'],'contracts':['सन्धि','सख्य','मैत्री','विक्रय','क्रय'],'surgery_medical':['शस्त्र'],'starting_medicine':['औषध','भैषज','भेषज'],
'medicine_preparation':['औषध','भैषज','भेषज'],'sowing':['बीज','वपन'],'harvest':['लवन','छेदन','धान्य'],'well_digging':['कूप','वापी','तडाग','जलाशय'],
'idol_pratishtha':['प्रतिष्ठ','देव'],'yajna_havan':['यज्ञ','होम','मख','अग्न्याधान','आधान'],'diksha':['दीक्षा','मन्त्र'],'loans':['ऋण'],'legal_matters':['वाद','विवाद'],
'cradling':['दोला','आन्दोल'],'upaveshana':['उपवेश'],'tree_planting':['वृक्ष','तरु','रोपण'],'ploughing':['हल'],'grain_storage':['धान्य','संग्रह','स्थापन'],
'new_grain_eating':['नवान्न'],'new_clothes':['वस्त्र','अम्बर'],'jewellery_wearing':['भूषण','आभरण'],'jewellery_manufacture':['भूषण','आभरण','घटन'],'cattle_trade':['पशु','गो'],
'debt_repayment':['ऋण'],'shaving':['क्षौर'],'medicine':['औषध'],'bath_after_illness':['स्नान'],'bride_entry':['वधूप्रवेश','प्रवेश'],'dviragamana':['द्विरागमन'],
'royal_coronation':['अभिषेक','राज्य','नृप'],'vedarambha':['वेद'],'upakarma':['उपाकर्म'],'boat_building':['नौ'],'coin_minting':['टङ्क','मुद्रा'],'vivah':['विवाह'],}
CHA={6:'vivah',7:'bride_entry',8:'dviragamana',10:'royal_coronation',11:'travel',12:'bhoomi_pujan_shilanyas',13:'griha_pravesh_new'}
d=json.load(open('rules.json'));out=[]
for a,v in d.items():
  for r in v['rules']:
    if r.get('source_activity_pair_support')!='unresolved' or r['id'] in L.DEC or not r['citation'].startswith('MC'):continue
    vs=mc.verses(r['citation']) or []
    lines=[l for c,n,Lx in vs for l in (Lx or [])]
    hit=None
    for s in ST.get(a,[]):
      for l in lines:
        if s in l:hit=(s,l);break
      if hit:break
    chs={c for c,n,Lx in vs}
    print(r['id'],'|',r['citation'][:40],'|',[f'{c}.{n}' for c,n,Lx in vs],'|',('HIT '+hit[0]+' :: '+hit[1][:70]) if hit else ('CH '+str(chs)),'| I:',r['interpretation'][:110])
