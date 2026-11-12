"""Additional direct scan readings, resumed pass3; no OCR-only promotion."""
def emit(A):
 def n(a,f,t,l,p,**kw):
  return A(a,f,t,'NR',l+'; printed'+str(p-10)+'/PDF'+str(p),status='T',scan_pages=[p],scan_image='sources/pass3/scan_checks/Narada_pdf'+str(p)+'.png',**kw)
 for a in ['vivah','upanayana']:
  n(a,'abhijit','Abhijit and godhulika are expressly said auspicious for marriage AND maunjibandhana in29.144. They are named windows, not a duration algorithm. Direct scan evidence; retain conflict with modern blanket bans.','29.144',191)
  n(a,'regional','Godhulika especially praised for Prachya and Kalinga; Abhijit praised in all countries. Ancient territory names are not silently mapped to present-day North/South presets.','29.145',191)
 n('vivah','abhijit','Abhijit described at midday, with praise for removing faults. Neither a quantified interval nor automatic cancellation of every other rule is supplied here.','29.146–147',191)
 for f,t,l in [
 ('guru_shukra_asta','Jupiter and Venus visible in the samavartana opening condition.','26.1'),
 ('procedure','Guru-directed permission and the observant/pure state of the dvija are part of the samavartana opening condition. Precise compound reading requires further philological work; no timing exemption is inferred.','26.1'),
 ('ayana','Samavartana in Uttarayana.','26.1'),
 ('nakshatra','Includes Chitra, three Uttaras, Mrigashira, Punarvasu, Pushya, Revati, Shravana, Anuradha. Hindi also has a Mrigashira-starting group; compact root and full group expansion remain UNVERIFIED. This is a partial star set, not an exhaustive whitelist.','26.2'),
 ('vara','Sun/Mon/Thu/Fri/Wed.','26.2'),
 ('apavada','Use the star/day/navamsha prescription of upanayana by explicit cross-reference, unless the present samavartana clause overrides; do not duplicate this as a fresh star list.','26.3'),
 ('tithi','Avoid pratipada, full Moon, rikta, amavasya, seventh. This exclusion does not silently amend other sources.','26.3–4')]:n('samavartana',f,t,l,150)
 for f,t,l,p in [
 ('masa','Magha for desired wealth, Phalguna for wisdom, Chaitra for Vedic knowledge: goal-qualified month lookup, not three global permissions.','24.6',140),
 ('masa','Vaishakha praised as wealthy/blessed; Jyeshtha upanayana makes eldest child excellent in the witness’s historical claim.','24.7',140),
 ('tithi','Shukla2/3/5/6/7; Krishna2/3/5. Retain paksha guard on this one tithi-set predicate.','24.8–10',140),
 ('vara','Thu/Wed/Fri praised; Sun middling; other weekdays rejected by the verse.','24.13',141),
 ('nakshatra','Shravana, Dhanishtha, Shatabhisha, Hasta, Anuradha, Mrigashira, Pushya, Revati, Ashvini, Punarvasu, three Uttaras; compact deity synonyms are decoded with the witness Hindi commentary.','24.10–11',141),
 ('tara_bala','Birth star said auspicious for upanayana in this text; other election sources may differ.','24.11',141),
 ('lagna_shuddhi','Eighth house clear in the prescribed lagna.','24.12',141)]:n('upanayana',f,t,l,p)
 for f,t,l,p in [
 ('ayana','Deity installation in Uttarayana.','30.1',195),
 ('guru_shukra_asta','Jupiter and Venus visible.','30.1',195),
 ('masa','Excludes Chaitra and names a Magha-starting five-month span. Literal formulation retained without guessing whether excluded Chaitra is inside or outside the count.','30.2',195),
 ('paksha','Shukla praised; Krishna up to fifth also praised.','30.2',195),
 ('tithi','Own deity’s tithi is favourable; additionally2/3/5 in30.3,10–13 and especially full Moon in30.4. One deity-guarded tithi-table; no universal rejection of the unspecified tithis inferred.','30.3–4',195),
 ('nakshatra','Three Uttaras, Mrigashira, Revati, Hasta, Pushya in30.4; Ashvini, Rohini, Swati, Shravana, Anuradha, Dhanishtha in30.5.','30.4–5',196),
 ('vara','All weekdays except Tuesday in this installation prescription, conditional on the stated solar strength.','30.5',196),
 ('lagna_shuddhi','Sun strong, as expressly qualified in the weekday/star passage.','30.5',196),
 ('chandra_bala','Chandra strength required.','30.6',196),
 ('tara_bala','Tara strength required.','30.6',196),
 ('lagna','Favourable lagna/rashi with benefic aspect, rather than a supplied exhaustive sign list.','30.7',196),
 ('lagna_shuddhi','Eighth clear.','30.9',197),
 ('apavada','Verse30.8 discusses lunar strength despite a weak/adversely aspected sign. Exact cancellation domain and compound reading UNVERIFIED; no executable cancellation rule asserted.','30.8–9',196),
 ('lagna_shuddhi','Sun/Moon/Rahu/Saturn in lagna or kendras adverse; other planets praised there. One house-occupancy predicate with planet alternatives.','30.10',197)]:n('idol_pratishtha',f,t,l,p)
 for a,f,t,l,p in [
 ('well_digging','nakshatra','Ashvini expressly supports digging wells/ponds in the general star-work list.','6.4',78),
 ('medicine_preparation','nakshatra','Krittika permits medicinal compounding (samyogaushadha); not a safety/efficacy claim or permission for unknown ingredients.','6.6',78),
 ('new_clothes','nakshatra','Dhanishtha supports clothing work; wearing is not explicitly distinguished from other clothing acts in this list.','6.23',82),
 ('vidyarambha','nakshatra','Shatabhisha permits vidyarambha in the star-work list.','6.24',82),
 ('griha_pravesh_new','nakshatra','Dhanishtha permits griha-pravesha in the list; new/old subtype unspecified.','6.23',82),
 ('griha_pravesh_new','nakshatra','Revati permits pravesha in this list; new/old subtype unspecified.','6.25',82),
 ('travel','nakshatra','Revati permits yana/journey in this list.','6.25',82),
 ('vivah','nakshatra','Revati supports marriage.','6.25',82),
 ('upanayana','nakshatra','Dhanishtha/Shatabhisha/Revati permit sacred-thread rites in the separately named star lists.','6.23–25',82),
 ('simantonnayana','nakshatra','Dhanishtha/Shatabhisha/Revati permit simanta in the separately named star lists.','6.23–25',82),
 ('shaving','nakshatra','Dhanishtha/Shatabhisha/Revati permit kshaura in the separately named star lists; not automatically the first-tonsure rite.','6.23–25',82),
 ('starting_medicine','nakshatra','Dhanishtha/Shatabhisha/Revati support bheshaja/aushadha work in these lists; taking vs preparing is not specified, so activity support is contextual only.','6.23–25',82),
 ('bhoomi_pujan_shilanyas','masa','Begin house construction in Margashirsha/Phalguna/Vaishakha/Magha/Shravana/Kartika. Construction commencement, not every later house rite.','31.24',205),
 ('bhoomi_pujan_shilanyas','lagna_shuddhi','Stake-installation/house commencement: Sun/Mars not lagna; Moon not eighth; the root additionally mentions ayuh-sthana and the Hindi differs in house wording. Keep this as an unresolved bundled house-purity assertion, not three guessed executable predicates.','31.42',209),
 ('bhoomi_pujan_shilanyas','sequence','Install the stake under benefic aspect, then perform punyahavachana and auspicious songs. Stage-sequence only.','31.43',209),
 ('bhoomi_pujan_shilanyas','lagna_shuddhi','House commencement: benefics in kendras/dhana (2), with11 also named by Hindi; malefics3/6/11. Moon-house clause is UNVERIFIED and not numerically decoded here. This witness-interpretation table is not silently corrected from other house rules.','31.44',209),
 ('bhoomi_pujan_shilanyas','ritual_location','House allocation: kitchen SE, sleeping S, weapons SW in31.60. Remaining bath/storage/grain/money/shrine sequence of31.60–62 requires further compound/direction collation and is UNVERIFIED here. No complete room plan or building-safety standard asserted.','31.60–62',211)
 ]:
  kw={}
  if a=='starting_medicine':kw['source_activity_pair_support']='contextual_activity_only'
  if l in ['31.42','31.44','31.60–62']:
   kw['atomicity']='reviewed_unresolved' if l=='31.42' else 'single_scoped_lookup_table'
  n(a,f,t,l,p,**kw)
