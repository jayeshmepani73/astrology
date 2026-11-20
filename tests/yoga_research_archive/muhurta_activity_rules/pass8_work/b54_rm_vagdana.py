import add8
from b28_rm_veda_sam import r,m as m0,D,C
S='Vivāha: Vāgdānavidhi';A='sagai_vagdana'
def g(*a,**kw):
    p=a[3];n=p+7
    return r(*a,cv='p.%d (n%d)'%(p,n),scan_image='sources/pass8/rm/rm_n%d.jpg'%n,**kw)
m=dict(m0,edition='Anandasrama Sanskrit Series 39, Part 1 (1899); Vivāha-prakaraṇa, Vāgdānavidhi, printed p.529 (archive.org page image n536; offset n = p+7)')
Q='पञ्चाङ्गशुद्धिदिवसे चन्द्रताराबलान्विते । विवाहोक्तेषु ऋक्षेषु कुजवर्जितवासरे ॥ मासाद्यदिवसं रिक्तामष्टमीं नवमीं तथा । त्यक्त्वाऽन्यदिवसे गन्धस्रक्तण्डुलफलादिभिः ॥ सहवृद्धद्विजगणो वरयेत्कन्यकां सतीम्'
add8.add('B54_ratnamala_vagdana',m,[
 g(A,'nakshatra',Q,529,'Kaśyapasaṃhitā',D,S,'SRM p.529 (Kaśyapasaṃhitā): choosing the bride (kanyāvaraṇa) on a day of pañcāṅga purity, with Moon and tārā strength, in the marriage nakṣatras, not on Tuesday, avoiding the first day of the month(?), riktā, 8th and 9th tithis. W: "māsādyadivasam" read as pratipad.','require'),
 g(A,'tithi',Q,529,'Kaśyapasaṃhitā',D,S,'SRM p.529: avoid pratipad(?), riktā, aṣṭamī and navamī for betrothal.','avoid'),
 g(A,'vara',Q,529,'Kaśyapasaṃhitā',D,S,'SRM p.529: not on Tuesday.','avoid'),
 g(A,'chandra_bala',Q,529,'Kaśyapasaṃhitā',D,S,'SRM p.529: Moon and tārā strength required.','require'),
])
