"""REV4B text-only formalizer. Accepts a record only when its interpretation text is fully
parsed into explicit enumerations of one factor kind plus whitelisted connective / polarity /
activity-scope words. Anything else stays NOT_FORMALIZED with an exact grouped reason.
No class memberships are borrowed except same-source definitions present in the corpus
(Muhurta Chintamani star classes, star_class_bindings_rev4.json, MC root only)."""
import re, json
from pathlib import Path
NAK=['Ashvini','Bharani','Krittika','Rohini','Mrigashira','Ardra','Punarvasu','Pushya','Ashlesha','Magha','PurvaPhalguni','UttaraPhalguni','Hasta','Chitra','Swati','Vishakha','Anuradha','Jyeshtha','Mula','PurvaAshadha','UttaraAshadha','Shravana','Dhanishtha','Shatabhisha','PurvaBhadrapada','UttaraBhadrapada','Revati']
MASA=['Chaitra','Vaishakha','Jyeshtha','Ashadha','Shravana','Bhadrapada','Ashvina','Kartika','Margashirsha','Pausha','Magha','Phalguna']
VARA=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']
SIGNS=['Aries','Taurus','Gemini','Cancer','Leo','Virgo','Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces']
YOGA=['Vishkambha','Priti','Ayushman','Saubhagya','Shobhana','Atiganda','Sukarma','Dhriti','Shula','Ganda','Vriddhi','Dhruva','Vyaghata','Harshana','Vajra','Siddhi','Vyatipata','Variyan','Parigha','Shiva','Siddha','Sadhya','Shubha','Shukla','Brahma','Indra','Vaidhriti']
KARANA=['Bava','Balava','Kaulava','Taitila','Gara','Vanija','Vishti','Shakuni','Chatushpada','Naga','Kimstughna']
PLANETS=['Sun','Moon','Mars','Mercury','Jupiter','Venus','Saturn','Rahu','Ketu']
def _al(d):
    out={}
    for canon,alts in d.items():
        for a in [canon]+alts:out[a.lower()]=canon
    return out
NAK_AL=_al({'Ashvini':['Ashwini','Asvini','Aswini','Asvinī'],'Bharani':[],'Krittika':['Kritika','Krttika','Kṛttikā'],'Rohini':[],'Mrigashira':['Mrigasira','Mrgasira','Mrigashirsha','Mrigasiras','Mriga','Mrgashira'],'Ardra':['Arudra','Ardhra'],'Punarvasu':[],'Pushya':['Pusya','Tishya','Pushyami'],'Ashlesha':['Aslesha','Ashlesa'],'Magha':[],
 'PurvaPhalguni':['Purva Phalguni','Purvaphalguni','P.Phalguni','Purva-Phalguni'],'UttaraPhalguni':['Uttara Phalguni','Uttaraphalguni','U.Phalguni','Uttara-Phalguni'],'Hasta':[],'Chitra':['Citra'],'Swati':['Svati','Swathi'],'Vishakha':['Visakha','Vishaka'],'Anuradha':['Anurādhā'],'Jyeshtha':['Jyestha','Jyeshta'],'Mula':['Moola','Mūla'],
 'PurvaAshadha':['Purva Ashadha','Purvashadha','Purvasadha','Purva-Ashadha'],'UttaraAshadha':['Uttara Ashadha','Uttarashadha','Uttarasadha','Uttara-Ashadha'],'Shravana':['Sravana','Shravan'],'Dhanishtha':['Dhanistha','Shravishtha','Sravishtha','Dhanishta'],'Shatabhisha':['Satabhisha','Shatabhishak','Shatabhishaj','Satabhisaj','Shatataraka'],
 'PurvaBhadrapada':['Purva Bhadrapada','Purvabhadrapada','Purva Proshthapada','Purva-Bhadrapada','Purva Bhadra'],'UttaraBhadrapada':['Uttara Bhadrapada','Uttarabhadrapada','Uttara Proshthapada','Uttara-Bhadrapada','Uttara Bhadra'],'Revati':[]})
MASA_AL=_al({'Chaitra':['Caitra'],'Vaishakha':['Vaisakha','Vaishakh','Vaisākha'],'Jyeshtha':['Jyestha','Jyaishtha','Jyeshta'],'Ashadha':['Asadha','Ashadh'],'Shravana':['Sravana','Shravan'],'Bhadrapada':['Bhadrapad','Bhadra','Proshthapada','Praushthapada'],'Ashvina':['Ashvin','Ashwin','Asvina','Ashwina','Asvayuja'],'Kartika':['Karttika','Kartik'],'Margashirsha':['Margasirsa','Margashirsh','Agrahayana','Margasirsha','Margashira'],'Pausha':['Pausa','Paush','Pushya-month'],'Magha':['Magh'],'Phalguna':['Phalgun']})
VARA_AL=_al({'Sunday':['Sun','Sundays'],'Monday':['Mon','Moon','Mondays'],'Tuesday':['Tue','Tues','Mars','Tuesdays'],'Wednesday':['Wed','Mercury','Wednesdays'],'Thursday':['Thu','Thur','Thurs','Jupiter','Thursdays'],'Friday':['Fri','Venus','Fridays'],'Saturday':['Sat','Saturn','Saturdays']})
SIGN_AL=_al({'Aries':['Mesha'],'Taurus':['Vrishabha','Vrsabha'],'Gemini':['Mithuna'],'Cancer':['Karka','Karkata'],'Leo':['Simha'],'Virgo':['Kanya'],'Libra':['Tula'],'Scorpio':['Vrischika','Vrscika','Vrishchika'],'Sagittarius':['Dhanus','Dhanu'],'Capricorn':['Makara'],'Aquarius':['Kumbha'],'Pisces':['Mina','Meena']})
YOGA_AL=_al({y:[] for y in YOGA});KAR_AL=_al({k:[] for k in KARANA})
TITHI_WORDS={'pratipada':1,'pratipat':1,'prathama':1,'dvitiya':2,'dwitiya':2,'tritiya':3,'chaturthi':4,'panchami':5,'shashthi':6,'sashthi':6,'saptami':7,'ashtami':8,'astami':8,'navami':9,'dashami':10,'dasami':10,'ekadashi':11,'ekadasi':11,'dvadashi':12,'dwadashi':12,'dvadasi':12,'trayodashi':13,'trayodasi':13,'chaturdashi':14,'caturdasi':14}
ORD={'first':1,'second':2,'third':3,'fourth':4,'fifth':5,'sixth':6,'seventh':7,'eighth':8,'ninth':9,'tenth':10,'eleventh':11,'twelfth':12,'thirteenth':13,'fourteenth':14,'fifteenth':15,'sixteenth':16}
NEG={'avoid','avoids','avoided','avoiding','exclude','excludes','excluded','excluding','not','no','never','prohibit','prohibits','prohibited','prohibition','forbid','forbids','forbidden','reject','rejects','rejected','inauspicious','bad','banned','ban','bars','barred','unfit','unsuitable','evil','vitiated','condemned','nor'}
POS={'auspicious','favourable','favorable','good','praised','recommended','preferred','prefers','desirable','approved','beneficial','fit','suitable','best','excellent','commended','propitious','enjoined','allowed','permitted','auspiciously','prescribed','prescribes','prefer'}
FILL=set('''the a an and or in on at of for with is are be to by during under also too both either all this that its it as which while
star stars nakshatra nakshatras constellation constellations asterism asterisms weekday weekdays day days tithi tithis lunar month months sign signs rising
fortnight fortnights paksha yoga yogas karana karanas lagna lagnas ascendant ascendants list listed named explicitly explicit following these those
should shall must may can done performed perform performing held do does made make take taken undertaken begin begun start started
rite rites ceremony ceremonies sacrament samskara vivaha vivah marriage marriages wedding travel journey journeys departure departures set setting out
entry entering house houses home new old dwelling griha pravesha pravesh building simanta simantonnayana simantonnayanam hair parting
chhathi shashthi sagai vagdana betrothal varana wooing choosing girl bride groom only here source text verse says said states
times time when whose ruled ruling lord lords week'''.split())
NOT_OK=['conflict','unresolved','cross-ref','cross ref','reading','?','unless','except','or rather','some ','others','table','not encoded','uncertain','alternative','middling','medium','marathi','hindi','translation','differs','commentar','interp','gloss','scope:','if ','whether','tradition','custom','urgent','emergency','unless','same as','see ','cf.','king','royal','for gems','pearl','sandhi','junction','half','quarter','pada','portion','first part','latter part','end of','beginning of','middle','ghati','muhurta','prahara','yama','night','evening','morning','forenoon','afternoon','dawn','midday','noon','except','but ','however','mid','between','until','till','before','after','within','prior','previous','next','following day','following month']
RANGE_RE=re.compile(r'(\d+)\s*[-–]\s*(\d+)')
ATTR_RE=re.compile(r"^(?:Quoted\s+)?(?:[A-Z][A-Za-z\-\.]*\s*){1,3}(?:\(quoted\)|quoted)?$")
def strip_attr(t):
    """Strip a leading authority attribution 'Name:' / 'Name quoted:' only; any other prefix is kept (and will fail parsing)."""
    m=re.match(r'^\s*([^:;,()]{1,60}):\s+(.*)$',t,re.S)
    if m and ATTR_RE.match(m.group(1).strip()) and m.group(1).strip().lower() not in ('good','bad','avoid','exclude'):return m.group(2),m.group(1).strip()
    if m and m.group(1).strip().lower() in ('good',):return m.group(2)+' good',None
    return t,None
KIND_OF_FACTOR={'nakshatra':'nak','masa':'masa','vara':'vara','tithi':'tithi','paksha':'paksha','ayana':'ayana','yoga':'yoga','karana':'karana','lagna':'sign'}
def tokenize(s):
    s=s.replace('’',"'").replace('‘',"'")
    s=re.sub(r'\b(three|3)\s+(purvas|uttaras)\b',lambda m:m.group(2),s,flags=re.I)
    return re.findall(r"[A-Za-zāīūṛṣṇśḥṃṭḍ\.\-']+|\d+(?:st|nd|rd|th)?",s)
def parse(text,factor,mc_bindings=None,full=None):
    """Return (model_core, reason). model_core={'effect','field','values','notes'} or None."""
    low=(full or text).lower()
    for bad in NOT_OK:
        b=bad.strip()
        pat=re.escape(b) if not b[0].isalnum() or not b[-1].isalnum() else r'\b'+re.escape(b)+r'\b'
        if b in ('commentar','interp','cross-ref','translation','tradition','custom','muhurta','ghati'):pat=r'\b'+re.escape(b)
        if re.search(pat,low):return None,'QUALIFIER_OR_HEDGE:'+b
    kind=KIND_OF_FACTOR.get(factor)
    if kind is None:return None,'FACTOR_KIND_NOT_ENUMERABLE:'+factor
    # multiword aliases first
    s=text
    multi={}
    if kind=='nak':
        for a in sorted(NAK_AL,key=len,reverse=True):
            if ' ' in a or '-' in a or '.' in a:
                s=re.sub(r'(?i)\b'+re.escape(a)+r'\b','NAK_'+NAK_AL[a],s)
    toks=tokenize(s);vals=[];neg=pos=False;unk=[];classes=[];only=False;lit=False
    for t in toks:
        tl=t.lower().strip('.-\'')
        if not tl:continue
        if tl.startswith('nak_'):vals.append(t[4:]);continue
        if kind=='nak' and tl=='purvas':vals+= ['PurvaPhalguni','PurvaAshadha','PurvaBhadrapada'];lit=True;continue
        if kind=='nak' and tl=='uttaras':vals+= ['UttaraPhalguni','UttaraAshadha','UttaraBhadrapada'];lit=True;continue
        if kind=='nak' and mc_bindings and tl in mc_bindings:vals+=mc_bindings[tl];classes.append(tl);continue
        if kind=='nak' and tl in NAK_AL:vals.append(NAK_AL[tl]);continue
        if kind=='masa' and tl in MASA_AL:vals.append(MASA_AL[tl]);continue
        if kind=='vara' and tl in VARA_AL:vals.append(VARA_AL[tl]);continue
        if kind=='sign' and tl in SIGN_AL:vals.append(SIGN_AL[tl]);continue
        if kind=='yoga' and tl in YOGA_AL:vals.append(YOGA_AL[tl]);continue
        if kind=='karana' and tl in KAR_AL:vals.append(KAR_AL[tl]);continue
        if kind=='tithi':
            if tl in TITHI_WORDS:vals.append(TITHI_WORDS[tl]);continue
            n=re.match(r'^(\d+)(st|nd|rd|th)?$',tl)
            if n and 1<=int(n.group(1))<=14:vals.append(int(n.group(1)));continue
            if tl in ORD and ORD[tl]<=14:vals.append(ORD[tl]);continue
            if tl in ('amavasya','amavasa','new-moon'):vals.append('AMAVASYA');continue
            if tl in ('purnima','paurnamasi','full-moon','purnamasi'):vals.append('PURNIMA');continue
        if kind=='paksha':
            if tl in ('shukla','sukla','bright','waxing'):vals.append('Shukla');continue
            if tl in ('krishna','krsna','dark','waning'):vals.append('Krishna');continue
        if kind=='ayana':
            if tl in ('uttarayana','udagayana','uttarayan','northern'):vals.append('Uttarayana');continue
            if tl in ('dakshinayana','daksinayana','southern'):vals.append('Dakshinayana');continue
        if tl in NEG:neg=True;continue
        if tl in POS:pos=True;continue
        if tl=='only':only=True;continue
        if tl in FILL or tl in ('course','path','sun','sun\'s') and kind=='ayana':continue
        if tl in FILL:continue
        unk.append(t)
    if unk:return None,'UNPARSED_TOKENS:'+','.join(sorted(set(unk)))[:120]
    if not vals:return None,'NO_ENUMERATED_VALUES'
    if neg and pos:return None,'MIXED_POLARITY'
    if kind=='tithi':
        if any(v in ('AMAVASYA','PURNIMA') for v in vals) and any(isinstance(v,int) for v in vals):return None,'TITHI_MIXED_NUMBER_AND_NAMED_DAY'
    seen=[];[seen.append(v) for v in vals if v not in seen]
    eff='FORBID' if neg else ('REQUIRE' if only else 'ALLOW')
    field={'nak':'nakshatra.name','masa':'masa.name','vara':'vara','sign':'lagna.sign','yoga':'yoga.name','karana':'karana.name','paksha':'paksha','ayana':'ayana','tithi':'tithi.ordinal'}[kind]
    if kind=='tithi' and seen in (['AMAVASYA'],['PURNIMA']):field='tithi.is_amavasya' if seen==['AMAVASYA'] else 'tithi.is_purnima';seen=[True]
    elif kind=='tithi' and any(not isinstance(v,int) for v in seen):return None,'TITHI_MIXED_NUMBER_AND_NAMED_DAY'
    return {'effect':eff,'field':field,'values':seen,'classes':classes,'literal_group':lit,'polarity_words':'neg' if neg else ('only' if only else ('pos' if pos else 'bare'))},None

_CACHE={}
def auto(r,factor,wk,layer,mcb,act):
    """Deterministic: (core or None, reason or None) for a frozen record."""
    k=r['id']
    if k in _CACHE:return _CACHE[k]
    full=r['interpretation'];t,attr=strip_attr(full)
    core,why=parse(t,factor,mcb if (wk=='Muhurta Chintamani' and layer=='root') else None,full=full)
    if core:core['attribution']=attr
    _CACHE[k]=(core,why);return _CACHE[k]
def calls(core):
    c=set()
    if core['effect']=='ALLOW':c.add('note 1')
    if core['effect']=='FORBID':c.add('note 6')
    if core['classes']:c.add('note 4')
    if core['literal_group']:c.add('note 2')
    if core['attribution']:c.add('note 5')
    c.add('note 3');return sorted(c)
