import add8
from b22_epic import meta,mk
m,lc=meta('CHHATHI_SHASHTHI_PUJA-034');r=mk(lc,'Brahma Purana ')
NT='W: the governing verb ("vivarjayet"/"na kuryāt") stands in BrP_221.70; 221.71ab lists further items without its own verb — avoidance reading inferred from the list context'
X=[r('travel','time_of_day','saṃdhyāyāṃ maithunaṃ cāpi tathā prasthānam eva ca','BrP_221.71',"departure (prasthāna) named in an ācāra list",'BrP 221.70–71 (ācāra section, prescriptive): at twilight (saṃdhyā) avoid intercourse and also setting out on a journey.',context_quote='svāpe \'dhvani tathā bhuñjan svādhyāyaṃ ca vivarjayet',polarity='avoid',pass8_note=NT),
r('garbhadhana','time_of_day','saṃdhyāyāṃ maithunaṃ cāpi tathā prasthānam eva ca','BrP_221.71',"marital union (maithuna) — general conduct rule, not the garbhādhāna rite by name",'BrP 221.70–71: avoid intercourse at twilight (general ācāra; related to garbhādhāna timing only by context).',context_quote='svāpe \'dhvani tathā bhuñjan svādhyāyaṃ ca vivarjayet',polarity='avoid',pass8_note=NT)]
X[0]['source_activity_pair_support']='direct_activity';X[1]['source_activity_pair_support']='related_rite_context_not_activity_named'
add8.add('B22d_brahmapurana_acara',m,X)
