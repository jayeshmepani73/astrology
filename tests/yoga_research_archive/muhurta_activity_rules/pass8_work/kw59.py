"""IAST keyword regexes for the 59 activities (pass 8 full-text sweeps of GRETIL-type e-texts). Broad on purpose; every hit is read."""
KW={
'annaprashana':r'annaprāśan|prāśan','bath_after_illness':r'rogamukt|rogavimukt|vyādhimukt|nīruj|rogānmukt|snāyād rog',
'bhoomi_pujan_shilanyas':r'śilānyās|śilāvinyās|bhūmipūj|gṛhārambh|gṛhakarm','boat_building':r'naukā|nauk|nāvaṃ|nāvā|potā',
'bride_entry':r'vadhūpraveś|vadhvāḥ praveś|vadhū[^ ]* .{0,30}praveś','business_shop_opening':r'āpaṇ|vipaṇ|paṇya|vāṇij|krayavikray|vaṇij',
'cattle_trade':r'goṣṭh|gokray|govikray|paśukray|paśuvikray|paśūnāṃ|gavāṃ','chhathi_shashthi_puja':r'ṣaṣṭhīpūj|ṣaṣṭhīdev|sūtikā',
'coin_minting':r'ṭaṅk|nāṇak|mudrā','contracts':r'saṃvid|lekhy|saṃdhi|sandhi','cradling':r'dolā|preṅkh','debt_repayment':r'ṛṇ',
'diksha':r'dīkṣ|mantragrah|mantropadeś','dviragamana':r'dvirāgam|punarāgam|dviragam','garbhadhana':r'garbhādhān|ṛtukāl|ṛtau|niṣek|ādhān',
'gold_jewellery_purchase':r'suvarṇ|hiraṇy|kanak|hema','grain_storage':r'dhānya|koṣṭhāgār|saṃgrah|saṅgrah',
'griha_pravesh_after_travel':r'pravāsād|proṣy|yātrānivṛtt|nivṛtt|punaḥ praveś|pratyāgat|āgat[^ ]* .{0,20}praveś',
'griha_pravesh_new':r'gṛhapraveś|praveś|navagṛh','griha_pravesh_old':r'gṛhapraveś|praveś|jīrṇ','harvest':r'lavan|cched|chedan|lūn|śasy',
'idol_pratishtha':r'pratiṣṭh','jatakarma':r'jātakarm|jātakarma','jewellery_manufacture':r'alaṃkār|alaṅkār|bhūṣaṇ|ābharaṇ',
'jewellery_wearing':r'alaṃkār|alaṅkār|bhūṣaṇ|ābharaṇ|ratn|maṇi','karnavedha':r'karṇavedh|karṇabedh|karṇavyadh|karṇau vidh',
'keshanta':r'keśānt|godān','legal_matters':r'vyavahār|vivād','loans':r'ṛṇ|prayukt|kusīd|vṛddh','medicine_preparation':r'auṣadh|bhaiṣaj|oṣadh',
'mundan_chudakarana':r'cūḍ|caul|cauḍ|muṇḍan','namkarana':r'nāmakar|nāmadhey|nāmakarm','new_clothes':r'vastr|vāsas|ambar|prāvaraṇ',
'new_grain_eating':r'navānn|navaśasy|āgrayaṇ','new_job':r'sevā|sevak|bhṛty|nṛpadarś|rājadarśan|adhikār','nishkramana':r'niṣkram|sūryadarśan|ādityadarśan',
'ploughing':r'hala|kṛṣi|kṛṣ[iī]|lāṅgal|karṣaṇ','property_purchase':r'kṣetr|bhūmi|kray','pumsavana':r'puṃsavan',
'royal_coronation':r'abhiṣek|abhiṣic|abhiṣec|paṭṭabandh|rājyābh','sagai_vagdana':r'vāgdān|varaṇ|kanyādān|varak|vāraka',
'samavartana':r'samāvart|snātak','shaving':r'kṣaur|śmaśru|vapan|kṣur','simantonnayana':r'sīmant','sowing':r'bīj|vāpay|vapan',
'starting_medicine':r'auṣadh|bhaiṣaj','surgery_medical':r'śastrakarm|śalya|chedan|bhedan|śastr','travel':r'yātr|prasthān|gaman|pravās',
'tree_planting':r'ropaṇ|ropay|vṛkṣ|taru|udyān|ārām','upakarma':r'upākarm|upākaraṇ|upākṛ','upanayana':r'upanay|upanāy|mauñj|vratabandh|mekhal',
'upaveshana':r'upaveśan','vastu_shanti':r'vāstu|vāstoṣpat','vedarambha':r'vedārambh|vedavrat|vratādeś','vehicle_purchase':r'yān|vāhan|ratha|aśv|gaja|hast[iy]|śibik',
'vidyarambha':r'vidyārambh|akṣar|lipi|adhyayan','vivah':r'vivāh|udvāh|pariṇay|pāṇigrahaṇ','well_digging':r'kūp|vāpī|taḍāg|jalāśay|khan',
'yajna_havan':r'yajñ|hom|havan|agnyādhān|agnihotr'}
# time-term filter (star names, tithis, weekdays, months, lagna words) used to narrow very noisy hit lists
TIME=(r'nakṣatr|dhiṣṇy|bhe |rkṣ|tithi|tithau|vār|divas|dine|māse|māsi|lagn|horā|muhūrt|karaṇ|pakṣ|śukl|kṛṣṇ|ayan|ṛtau|'
 r'aśvin|bharaṇ|kṛttik|rohiṇ|mṛg|ārdr|punarvas|puṣy|tiṣy|āśleṣ|maghā|phalgun|hast|citr|svāt|viśākh|anurādh|maitr|jyeṣṭh|mūl|āṣāḍh|śravaṇ|dhaniṣṭh|vāsav|śatabhiṣ|vāruṇ|bhādrapad|revat|pauṣṇ|'
 r'pratipad|dvitīy|tṛtīy|caturth|pañcam|ṣaṣṭh|saptam|aṣṭam|navam|daśam|ekādaś|dvādaś|trayodaś|caturdaś|pūrṇim|paurṇamās|amāvās|riktā|nandā|bhadrā|jayā|pūrṇā|'
 r'sūrya|ravi|arka|candr|indu|soma|śaśi|bhaum|kuj|budh|saumy|jīv|guru|śukr|bhṛgu|śani|saur|mand')
