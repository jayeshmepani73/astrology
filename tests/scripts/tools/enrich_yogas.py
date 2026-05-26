import json
import os
import re

# Comprehensive Data Dictionaries - DEEP RESEARCH UPDATE
ENRICHED_DATA = {
    # --- Special Named Yogas (Overrides) ---
    "yukta": {
        "name": "Yukta Yoga",
        "description": "Yukta Yoga is formed by the conjunction of Moon and Venus. The native is charming, artistic, and blessed with beauty and comfort. They enjoy life's pleasures, have a refined sensibility, and are generally fortunate in romance and social life. This is an auspicious combination for wealth through public dealings or arts.",
        "rule": "Conjunction of Moon and Venus",
    },
    # --- Nabhasa Yogas (Akriti - Diagrammatical) ---
    "gada": {
        "description": "Gada Yoga ('Mace') is an Akriti Nabhasa Yoga formed when all planets occupy two adjacent Kendras (1st and 4th, 4th and 7th, etc.). Natives are strong, determined, and mentally balanced. They are wealthy, capable in religious rites, skillful in scriptures and music, and generally live a prosperous life dedicated to higher pursuits. They possess a protective and commanding presence.",
        "rule": "All planets occupy two adjacent Kendras.",
    },
    "sakata": {
        "description": "Sakata Yoga ('Cart') is an Akriti Nabhasa Yoga formed when all planets are in the 1st and 7th houses. Natives may face significant life fluctuations, resilience issues, or financial instability ('wheel of fortune'). They might engage in transport trades, hard labor, or travel-heavy professions. Relationships may be stressed due to the opposition of planetary forces.",
        "rule": "All planets occupy the 1st and 7th houses (Lagna and Descendant) only.",
    },
    "vihaga": {
        "name": "Vihaga Yoga (Bird)",
        "description": "Vihaga Yoga ('Bird' or 'Hawk') is an Akriti (shape-based) Nabhasa Yoga from BPHS formed when ALL planets occupy only the 4th and 10th houses (the vertical axis of the chart). The shape resembles a bird in flight, with wings extended. **Formation**: All seven planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) must be confined to 4th and 10th houses only. **Effects per Saravali and BPHS**: The native possesses a restless, wandering spirit like a bird; fond of travel and roaming; may work as a messenger, pilot, courier, or in travel-related professions; tendency toward disputes or shamelessness if malefics dominate; unsettled, nomadic lifestyle constantly seeking new horizons; skilled at communication and connecting distant places/people; may earn through motion-based activities. **Positive manifestations**: Freedom-loving, adaptable, quick-witted, excellent networkers. **Challenges**: Difficulty putting down roots, restlessness, potential for conflict. This yoga is strengthened when benefics occupy these houses and weakened when malefics dominate.",
        "rule": "All planets confined to 4th and 10th houses only. Akriti Nabhasa yoga resembling a bird in flight.",
    },
    "shringataka": {
        "name": "Shringataka Yoga (Mountain Peak)",
        "description": "Shringataka Yoga ('Mountain Peak' or 'Horn/Antler') is an Akriti (shape-based) Nabhasa Yoga from BPHS formed when ALL planets occupy the three Trikona houses (1st, 5th, 9th). The shape resembles a mountain peak or animal horn pointing upward. **Formation**: All seven planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) must be confined to the 1st, 5th, and 9th houses only. **Effects per Saravali and BPHS**: The native is blessed with a noble, beautiful spouse; attains significant wealth and material happiness; natural leadership abilities and commanding presence; courageous and valorous in undertakings; dear to authority figures and rulers (kings in classical terms); achieves high status and social elevation; stable, secure position in life; often respected in spiritual or dharmic contexts. **Symbolism**: Like a mountain peak, the native rises above others, achieving prominence and visibility. **Best results when**: Benefics dominate the Trikonas; planets are strong in dignity; Lagna receives the strongest planetary cluster.",
        "rule": "All planets confined to Trikona houses (1st, 5th, 9th) only. Akriti Nabhasa yoga resembling a mountain peak.",
    },
    "hala": {
        "description": "Hala Yoga ('Plough') is an Akriti Nabhasa Yoga formed when planets occupy trines from a house other than Lagna (e.g., 2, 6, 10). Natives are often agriculturists, land-owners, or managers of resources. They are wealthy but their life is restricted to their routine or land. They may be gluttonous or liked by friends, grounded in material reality.",
        "rule": "All planets occupy triangular houses other than the 1/5/9 set (e.g., 2, 6, 10).",
    },
    "vajra_nabhasa": {
        "name": "Vajra Yoga (Thunderbolt - Akriti)",
        "description": "Vajra Yoga ('Thunderbolt/Diamond') is an Akriti (shape-based) Nabhasa Yoga from BPHS formed when benefics occupy the 1st and 7th houses while malefics occupy the 4th and 10th houses. The shape symbolizes the diamond/thunderbolt, hard on the outside but with valuable core. **Formation**: Benefic planets (Jupiter, Venus, Mercury, waxing Moon) in 1st and 7th houses; malefic planets (Sun, Mars, Saturn, Rahu, Ketu, waning Moon) in 4th and 10th houses. **Effects per Saravali and BPHS**: The native is brave, valorous, and fearless; handsome/attractive appearance; happy in early life (benefics in 1st/7th support beginnings); happy in later life (structure eventually supports); may face challenges or lack of desire in middle life (malefics in action houses create mid-life struggles); resilient like a diamond—can withstand great pressure; may suffer internal contradictions between personal desires and external demands; ultimately develops unbreakable character. **Symbolism**: Like Indra's thunderbolt or a diamond, the native possesses indestructible core strength despite external challenges. **Note**: Distinct from Vajra Nitya Yoga (9th of 27 Nitya Yogas).",
        "rule": "Benefics in 1st and 7th houses; Malefics in 4th and 10th houses. Akriti Nabhasa yoga. Distinct from Vajra Nitya Yoga.",
    },
    "yava": {
        "description": "Yava Yoga ('Barley') is an Akriti Nabhasa Yoga where malefics occupy 1st and 7th, and benefics occupy 4th and 10th. Natives observe fasts, perform auspicious acts, are happy, wealthy, and have good sons. Success often peaks in mid-life. They are charitable and firm in disposition.",
        "rule": "Malefics in 1st and 7th; Benefics in 4th and 10th houses.",
    },
    "kamala": {
        "name": "Kamala Yoga (Lotus)",
        "description": "Kamala Yoga ('Lotus') is a rare Akriti Nabhasa Yoga formed when all planets occupy the four Kendras (1st, 4th, 7th, 10th). This creates a powerful, balanced structure resembling a lotus. **Effects per BPHS**: The native is illustrious, commanding, and pure in character; enjoys wide fame and virtues; performs auspicious deeds; long-lived and happy; sovereign or leader of men. **Note**: Distinct from Mala Yoga (benefics in Kendras). Kamala requires ALL planets in the 4 angles.",
        "rule": "All 7 planets occupy the four Kendra houses (1, 4, 7, 10).",
    },
    "vapi": {
        "name": "Vapi Yoga (Stepwell)",
        "description": "Vapi Yoga ('Stepwell'/’Reservoir’) is a Sankhya/Nabhasa Yoga formed when all planets are placed either in Panapharas (2, 5, 8, 11) or in Apoklimas (3, 6, 9, 12), and NOT in Kendras. **Effects per BPHS**: The native is prone to accumulating wealth and hoarding money (like a reservoir); skilled in earnings; enjoys moderate happiness; may have eye issues (if 2nd/12th afflicted) or be free from them (interpretation varies); capable custodian of resources; long-lasting prosperity but may lack the dynamic fame of Kendra-based yogas.",
        "rule": "All planets occupy Panapharas (2,5,8,11) OR Apoklimas (3,6,9,12). No planets in Kendras.",
    },
    "yupa": {
        "description": "Yupa Yoga ('Sacrificial Post') is an Akriti Nabhasa Yoga where all planets occupy four continuous houses starting from Lagna. Natives are spiritually learned, perform sacrifices/rituals, are self-controlled, and distinct in their virtues. They uphold dharma and tradition.",
        "rule": "All planets occupy four continuous houses starting from the Lagna.",
    },
    "shara": {
        "description": "Shara Yoga ('Arrow') is an Akriti Nabhasa Yoga where all planets occupy four continuous houses starting from the 4th house. Natives are skilled in manufacturing (traditionally arrows), can be cruel or sharp-tongued, and may be prone to conflict. They are focused on career and partnerships.",
        "rule": "All planets occupy four continuous houses starting from the 4th house.",
    },
    "shakti": {
        "description": "Shakti Yoga ('Power' or 'Spear') is an Akriti Nabhasa Yoga where all planets occupy four continuous houses starting from the 7th house. Natives may be poor, lazy, or unhappy, but can be long-lived and skilled in war or conflict. They struggle for wealth but possess endurance.",
        "rule": "All planets occupy four continuous houses starting from the 7th house.",
    },
    "danda": {
        "description": "Danda Yoga ('Staff') is an Akriti Nabhasa Yoga where all planets occupy four continuous houses starting from the 10th house. Natives may be separated from their families, facing servitude or lack of independence. However, they may be spiritually inclined or disciplined workers.",
        "rule": "All planets occupy four continuous houses starting from the 10th house.",
    },
    "nauka": {
        "description": "Nauka Yoga ('Boat') is an Akriti Nabhasa Yoga formed when all planets occupy the seven houses from Lagna continuously. Natives rely on water-related livelihoods, trade, or transport. They are wealthy but may be miserly or greedy, navigating the waters of commerce effectively.",
        "rule": "All planets occupy the seven houses from Lagna consecutively (1-7).",
    },
    "koota": {
        "description": "Koota Yoga ('Fort') is an Akriti Nabhasa Yoga where all planets occupy the seven houses from the 4th house continuously. Natives may be untruthful, jailers or living in fortresses/hills, and possibly poor. They are guarded and secretive.",
        "rule": "All planets occupy the seven houses from the 4th house consecutively.",
    },
    "chatra": {
        "description": "Chatra Yoga ('Umbrella') is an Akriti Nabhasa Yoga where all planets occupy the seven houses from the 7th house continuously. Natives help their kin, are kind, dear to kings, and enjoy a long, happy life. They provide protection and shelter to others.",
        "rule": "All planets occupy the seven houses from the 7th house consecutively.",
    },
    "chapa": {
        "description": "Chapa Yoga ('Bow') is an Akriti Nabhasa Yoga where all planets occupy the seven houses from the 10th house continuously. Natives may be skilled in stealth, keeping secrets, or wandering. They can be brave but unpredictable.",
        "rule": "All planets occupy the seven houses from the 10th house consecutively.",
    },
    "ardhachandra": {
        "description": "Ardhachandra Yoga ('Half Moon') is an Akriti Nabhasa Yoga where all planets occupy seven continuous houses starting from a Panaphara or Apoklima. Natives are leaders of armies, splendid, strong, and honored by kings. They have a magnetic personality and command respect.",
        "rule": "All planets occupy seven continuous houses starting from a non-Kendra house.",
    },
    "chakra": {
        "description": "Chakra Yoga ('Wheel') is an Akriti Nabhasa Yoga where all planets occupy six alternate houses starting from Lagna (odd houses). Natives become emperors or highly revered leaders, wearing symbols of authority. They have a commanding, royal presence.",
        "rule": "All planets occupy six alternate signs commencing from the Lagna.",
    },
    "samudra": {
        "description": "Samudra Yoga ('Ocean') is an Akriti Nabhasa Yoga where all planets occupy six alternate houses starting from the 2nd (even houses). Natives are wealthy, possess gems and stones, are popular, and enjoy pleasures. They are emotionally deep and universally liked.",
        "rule": "All planets occupy six alternate signs commencing from the 2nd house.",
    },
    # --- Nabhasa Yogas (Sankhya - Numerical) ---
    "gola": {
        "description": "Gola Yoga ('Sphere') is a Sankhya Nabhasa Yoga formed when all planets occupy only one sign. Natives are destitute, indolent, short-lived, and devoid of relatives and wealth. They may rely on others for support and lack direction.",
        "rule": "All planets occupy only one sign.",
    },
    "yuga": {
        "description": "Yuga Yoga ('Pair') is a Sankhya Nabhasa Yoga formed when all planets occupy only two signs. It suggests a life of struggle, contradictory values, and social alienation. Natives may be heretical or devoid of wealth.",
        "rule": "All planets occupy only two signs.",
    },
    "sula": {
        "description": "Sula Yoga ('Trident') is a Sankhya Nabhasa Yoga formed when all planets occupy only three signs. Natives are sharp, aggressive, often lazy or devoid of wealth, but can be brave in battles or confrontations. They have a piercing intellect.",
        "rule": "All planets occupy only three signs.",
    },
    "kedara": {
        "description": "Kedara Yoga ('Field') is a Sankhya Nabhasa Yoga formed when all planets occupy only four signs. These individuals are helpful, truthful, and often wealthy through agriculture or land ownership. They are grounded and productive.",
        "rule": "All planets occupy only four signs.",
    },
    "pasha": {
        "description": "Pasha Yoga ('Noose') is a Sankhya Nabhasa Yoga formed when all planets occupy only five signs. Natives are talkative, skillful, and have many servants or followers, but may face imprisonment or restricting emotional bonds.",
        "rule": "All planets occupy only five signs.",
    },
    "damini": {
        "description": "Damini Yoga ('Garland') is a Sankhya Nabhasa Yoga formed when all planets occupy only six signs. Natives are helpful, wealthy in livestock or assets, famous, and enjoy many pleasures. They are generous and well-liked.",
        "rule": "All planets occupy only six signs.",
    },
    "veena": {
        "name": "Veena Yoga (Lute)",
        "description": "Veena Yoga ('Lute/Lyre') is a Sankhya Nabhasa Yoga formed when all seven planets occupy exactly seven different signs. **Effects per BPHS**: The native is fond of music, fine arts, and singing; wealthy and happy; learned and skillful; has many friends and servants; enjoys a life of comfort and culture. **Note**: Distinct from Vallaki. The defining feature is the spread of planets across 7 signs.",
        "rule": "All 7 planets occupy 7 distinct signs (Sankhya Yoga).",
    },
    # --- Nabhasa Yogas (Asraya - Positional) ---
    "rajju": {
        "description": "Rajju Yoga ('Rope') is an Asraya Nabhasa Yoga formed when all planets occupy Movable (Chara) signs. Natives are fond of travel, ambitious, and charming, but may exhibit restlessness or cruelty. They traverse many lands and seek to expand their horizons constantly.",
        "rule": "All seven classical planets occupy Movable signs (Aries, Cancer, Libra, Capricorn).",
    },
    "musala": {
        "description": "Musala Yoga ('Pestle') is an Asraya Nabhasa Yoga formed when all planets occupy Fixed (Sthira) signs. Individuals are stable, determined, trustworthy, and firm in their convictions. They accumulate wealth, are honored by authority, and enjoy family happiness.",
        "rule": "All seven classical planets occupy Fixed signs (Taurus, Leo, Scorpio, Aquarius).",
    },
    "nala": {
        "description": "Nala Yoga ('Reed') is an Asraya Nabhasa Yoga formed when all planets occupy Dual (Mutable) signs. Natives are versatile, adaptable, and skillful. They are helpful to relatives and generally charming, though their fortunes may vary.",
        "rule": "All seven classical planets occupy Dual signs (Gemini, Virgo, Sagittarius, Pisces).",
    },
    # --- Nabhasa Yogas (Dala - Bilateral) ---
    "mala": {
        "description": "Mala Yoga ('Garland') is a Dala Nabhasa Yoga formed when only benefic planets occupy the Kendras. This yoga confers a life of splendor, luxury, and happiness. The native is virtuous, respected, and enjoys good food, clothes, and vehicles.",
        "rule": "Benefics (Mercury, Jupiter, Venus, Moon) in Kendras; no Malefics in Kendras.",
    },
    "sarpa": {
        "description": "Sarpa Yoga ('Serpent') is a Dala Nabhasa Yoga formed when only malefic planets occupy the Kendras. This indicates a challenging life where the native may be miserable, destitute, or cruel. They often depend on others and face numerous hardships.",
        "rule": "Malefics (Sun, Mars, Saturn) in Kendras; no Benefics in Kendras.",
    },
    # --- Pancha Mahapurusha Yogas (5 Great Personality Yogas from BPHS) ---
    "ruchaka": {
        "description": "Ruchaka Yoga is one of the five Pancha Mahapurusha Yogas, formed when Mars occupies a Kendra (1st, 4th, 7th, or 10th house) in its own sign (Aries or Scorpio) or exaltation sign (Capricorn). This powerful yoga bestows exceptional courage, fearlessness, and physical strength upon the native. They possess a muscular, well-built physique with strong immunity and abundant energy. Individuals with Ruchaka Yoga are natural leaders—bold, ambitious, and determined—with an innate ability to inspire others through their confidence and decisive action. They excel in competitive fields requiring authority: military service, police, sports, politics, corporate leadership, engineering, and surgery. Mars being the planet of war and action, these natives are skilled warriors or commanders who achieve victory over enemies and command respect through valor. They accumulate wealth, property, and land, enjoying high reputation and fame. The yoga is strongest when Mars is exalted (Capricorn) and between 5-25 degrees. Effects may be diminished if Mars is afflicted by Saturn, Rahu, or is combust. Classical texts describe them as fierce in battle, protectors of the weak, and living to around 70 years.",
        "rule": "Mars in own signs (Aries, Scorpio) or exaltation (Capricorn) in a Kendra house (1st, 4th, 7th, or 10th) from Lagna.",
    },
    "bhadra": {
        "description": "Bhadra Yoga is one of the five Pancha Mahapurusha Yogas, formed when Mercury occupies a Kendra (1st, 4th, 7th, or 10th house) in its own sign (Gemini or Virgo) or exaltation sign (Virgo). This highly auspicious yoga bestows exceptional intellectual abilities, eloquence, and business acumen. Natives possess sharp analytical minds, excellent communication and writing skills, refined speech, and a thoughtful, diplomatic personality. They have strong memory, quick decision-making abilities, and remarkable learning capacity. Mercury being the planet of intellect and commerce, these individuals excel in professions requiring mental agility: business, finance, literature, teaching, information technology, media, advertising, law, consulting, journalism, and motivational speaking. They are articulate, witty, and influential public speakers or writers. The yoga grants a charming, youthful appearance, graceful demeanor, and high moral standards. Natives maintain a balanced, methodical approach to life and are generally humble and kind. They achieve financial success through strategic thinking, adaptability, and effective resource management. Classical texts describe them as living to around 80 years, enjoying servants, wealth, and fame. Effects are strongest when Mercury is unafflicted and between 5-25 degrees.",
        "rule": "Mercury in own signs (Gemini, Virgo) or exaltation (Virgo) in a Kendra house (1st, 4th, 7th, or 10th) from Lagna.",
    },
    "hamsa": {
        "description": "Hamsa Yoga is one of the five Pancha Mahapurusha Yogas, formed when Jupiter occupies a Kendra (1st, 4th, 7th, or 10th house) in its own sign (Sagittarius or Pisces) or exaltation sign (Cancer). The name 'Hamsa' means 'swan,' symbolizing purity, wisdom, and grace—qualities embodied by natives of this yoga. According to Brihat Parashara Hora Shastra (BPHS), these individuals have a voice like a swan, handsome appearance with well-developed nose, king-like demeanor, honey-colored eyes, red nails, sharp intelligence, and marks of sacred symbols (fish, conch, lotus) on their hands and feet. Jupiter being the planet of wisdom, dharma, and higher knowledge, Hamsa natives are blessed with exceptional wisdom, righteousness, and moral integrity. They are confident, compassionate, generous, and make excellent teachers, philosophers, or spiritual guides. They possess strong intuition, value knowledge over wealth, and maintain high ethical standards. The yoga grants social respect, influence, and often high political or government positions. Natives enjoy spiritual growth, harmonious relationships, a loving spouse, obedient children, and material prosperity during Jupiter's Dasha. They may be fond of water-related activities. Effects may be moderated if Jupiter is afflicted or if Sun/Moon are weak.",
        "rule": "Jupiter in own signs (Sagittarius, Pisces) or exaltation (Cancer) in a Kendra house (1st, 4th, 7th, or 10th) from Lagna.",
    },
    "malavya": {
        "description": "Malavya Yoga is one of the five Pancha Mahapurusha Yogas, formed when Venus occupies a Kendra (1st, 4th, 7th, or 10th house) in its own sign (Taurus or Libra) or exaltation sign (Pisces). This highly auspicious yoga grants exceptional beauty, wealth, artistic talent, and harmonious relationships. Venus being the planet of love, beauty, and luxury, natives possess captivating physical attractiveness with refined features, alluring charm, and a magnetic personality that draws others to them. They have an inherent appreciation for aesthetics and excel in creative fields: arts, music, dance, writing, acting, fashion, and entertainment. The yoga ensures financial prosperity and a luxurious lifestyle, with natives acquiring wealth through artistic endeavors or beauty-related industries. They enjoy exquisite fashion, travel, grand residences, and fine vehicles. Malavya Yoga profoundly influences relationships, granting harmonious marriages, deep emotional connections, and loving, devoted spouses. When formed in the 7th house, marital bliss is especially pronounced. Classical texts describe these natives as strong-limbed, wealthy, full of vigor, and living up to 70 years. The yoga is strongest when Venus is between 5-25 degrees and unafflicted by Mars, Ketu, or Saturn.",
        "rule": "Venus in own signs (Taurus, Libra) or exaltation (Pisces) in a Kendra house (1st, 4th, 7th, or 10th) from Lagna.",
    },
    "sasa": {
        "description": "Sasa Yoga is one of the five Pancha Mahapurusha Yogas, formed when Saturn occupies a Kendra (1st, 4th, 7th, or 10th house) in its own sign (Capricorn or Aquarius) or exaltation sign (Libra). This powerful yoga bestows discipline, perseverance, authority, and long-term success through sustained effort. Saturn being the planet of karma, responsibility, and time, natives are characterized by strong determination, practicality, and a hardworking nature. They are self-made individuals who overcome obstacles through patience and conscientiousness. Sasa Yoga grants power, authority, and high social status—natives become leaders of masses, senior bureaucrats, or influential figures in their communities. They excel in professions requiring strategic thinking and management: law, engineering, politics, real estate, and governance. The yoga brings financial stability and wealth through the native's own efforts, often including ownership of lands and properties. Classical texts describe these individuals as potentially harsh but authoritative, with servant armies, knowledge of scriptures, and good health. Saturn's influence provides protection during challenging periods like Sade Sati. Effects are amplified when Saturn is associated with Yogakaraka planets and particularly favorable for Aries, Taurus, Libra, Capricorn, and Aquarius ascendants.",
        "rule": "Saturn in own signs (Capricorn, Aquarius) or exaltation (Libra) in a Kendra house (1st, 4th, 7th, or 10th) from Lagna.",
    },
    # --- Additional Named Raja Yogas ---
    "mridanga": {
        "description": "Mridanga Yoga raises the native to a royal status. They possess authority, are happy, and command respect. The name implies a life filled with the 'music' of celebration and fame. They are influential and enjoy the support of rulers.",
        "rule": "Lagna Lord strong, and other planets in own/exaltation signs in Kendras/Trikonas.",
    },
    "sreemanta": {
        "description": "Sreemanta Yoga bestows immense wealth, ensuring the native is 'born with a golden spoon'. They are intelligent, highly prosperous, and play a significant role in society. Wealth comes effortlessly.",
        "rule": "Arudha Lagna in Kendra/Kona; OR Lord of 2nd in Lagna/7th.",
    },
    "koteswara": {
        "description": "Koteswara Yoga is a 'Millionaire Yoga'. The native accumulates vast riches and is learned. Success often comes through higher knowledge or leadership. They build substantial assets.",
        "rule": "Sun and Jupiter in mutual Kendras; or Jupiter and Ketu conjunction.",
    },
    "garuda": {
        "description": "Garuda Yoga makes the native brave, bold, and feared by enemies. They are strong-willed, but may face danger from poison or weapons. They achieve success through valor and swift action, much like the divine eagle.",
        "rule": "Lord of the Navamsa occupied by the Moon is exalted; usually requires day birth in Shukla Paksha.",
    },
    "gandharva": {
        "description": "Gandharva Yoga bestows unparalleled skill in music, dance, and fine arts. The native is sensuous, loves luxury and fine clothing, and gains fame through artistic pursuits. They live a life of enjoyment and fame.",
        "rule": "10th Lord in a Kama Trikona (3, 7, 11), Sun exalted, Moon in the 9th house.",
    },
    "mahabhagya": {
        "description": "Mahabhagya Yoga ('Great Fortune') causes the native to be extremely lucky, generous, famous, and king-like. They give freely and enjoy high status and the favor of superiors. Destiny strongly supports them.",
        "rule": "Male: Sun, Moon, Lagna in odd signs, day birth. Female: Sun, Moon, Lagna in even signs, night birth.",
    },
    "khadga": {
        "description": "Khadga Yoga ('Sword') makes the native brave, learned, and powerful. They destroy enemies, possess good fortune, and success comes through bold actions. They are influential and skilled in political maneuvering.",
        "rule": "2nd Lord in 9th, 9th Lord in 2nd, and Lagna Lord in a Kendra.",
    },
    "pushkala": {
        "description": "Pushkala Yoga makes the native eloquent, wealthy, and famous. They are honored by kings or government and possess a magnetic personality. The yoga signifies speech and status.",
        "rule": "Lord of the sign occupied by the Moon intersects with the Lagna Lord in a Kendra or Trikona, and Lagna is strong.",
    },
    "rajalakshana": {
        "description": "Rajalakshana Yoga endows the native with the qualities and bearing of a king. They are dignified, wealthy, and command respect naturally.",
        "rule": "Benefics (Jupiter, Venus, Mercury, Moon) in Kendras.",
    },
    "lakshmi": {
        "name": "Lakshmi Yoga",
        "description": "Lakshmi Yoga is a highly auspicious Dhana Yoga named after Goddess Lakshmi, deity of wealth and abundance. Per BPHS: 'If 9th's Lord is in a Kendra identical with his Moolatrikona, own Rāśi, or exaltation, while Lagna's Lord is endowed with strength.' Per Phaladeepika: '9th Lord and Venus placed in their own or exalted signs in Trine or Kendra to Lagna.' **Formation conditions**: (1) 9th house lord (fortune, dharma) in Kendra (1st/4th/7th/10th) in own sign, Moolatrikona, or exaltation; (2) Lagna lord must be strong (exalted, own sign, or with benefics). **Effects**: Immense wealth and financial prosperity through ethical (dharmic) means; high status, authority, leadership, and prominence in society-wide recognition; virtuous nature, ethical principles, generosity; wisdom, learning, pleasing appearance, charisma; happy family life, peace, and joy; wealth used for positive purposes including charity. When 9th lord is exalted in Kendra, effects are significantly amplified (doubled/tripled). Planets should not be afflicted by malefics or placed in dusthanas. Effects manifest strongly during Lagna lord or 9th lord Dasha periods. The yoga brings lifelong financial security and ensures enduring, righteous wealth acquisition.",
        "rule": "9th Lord in Kendra in own sign, Moolatrikona, or exalted; Lagna Lord is strong. (BPHS/Phaladeepika)",
    },
    "dharmakarmadhipati": {
        "name": "Dharma Karmadhipati Yoga",
        "description": "Dharma Karmadhipati Yoga is one of the most eminent Raja Yogas, formed by the association of 9th house lord (Dharma - righteous conduct, fortune, wisdom, father) and 10th house lord (Karma - actions, profession, career, public image). Also called Kendra-Trikona Raja Yoga or Lakshmi-Vishnu Yoga. **Formation**: (1) Conjunction - 9th and 10th lords in same house; (2) Mutual Aspect - lords aspect each other; (3) Exchange (Parivartana Yoga) - 9th lord in 10th, 10th lord in 9th (strongest form). **Best placements**: Kendra houses (1st/4th/7th/10th) or Trikona houses (1st/5th/9th); conjunction in 10th house gives best results. **Effects per BPHS principles**: Significant success, recognition, high position in career/public life; wealth and prosperity through profession; strong sense of duty, righteousness, fulfillment of life's purpose; job satisfaction and fulfilling professional life; spiritual inclination, deep knowledge; virtuous qualities and strong moral compass; government service or high authority positions. **Strength factors**: Planets should be strong (own sign/exalted/Moolatrikona), free from affliction; effects manifest during 9th/10th lord Dasha/Antardasha periods; evaluate from Lagna and Chandra-Lagna. Unites divine grace (Dharma) with righteous action (Karma).",
        "rule": "Lords of 9th and 10th houses in conjunction, mutual aspect, or exchange (Parivartana Yoga).",
    },
    "shakata": {
        "name": "Shakata Yoga",
        "description": "Shakata Yoga ('Bullock Cart' or 'Wheel') is formed when Moon and Jupiter are in the 6th, 8th, or 12th houses from each other. Per BPHS principles, these are dusthana positions indicating instability. The name symbolizes uneven progress like a cart wheel on rough terrain. **Primary Effect - Financial Instability**: Frequent wealth fluctuations, potential poverty, debt, and difficulty retaining money. **Other Effects**: Emotional highs and lows, mood swings, overthinking; slow career progress with delays and obstacles; strained relationships, lack of family/friend support; constant hard work with limited rewards; detachment and unstable living situations. **Position-Specific Effects**: Jupiter in 6th from Moon—debt, toil, inconsistent fortune; Jupiter in 8th from Moon—chronic struggles, ill-health, detachment; Jupiter in 12th from Moon—losses, opposition from loved ones, earnings slip away. **Shakata-Bhanga (Cancellation)**: Mitigated if Moon or Jupiter is in Kendra from Lagna; Moon in exaltation or own sign; Moon in Jupiter-owned house; or Jupiter is strong. Even with Shakata Yoga, overall chart strength and other planetary influences modify results. The yoga encourages perseverance and developing inner resources despite external fluctuations.",
        "rule": "Moon and Jupiter in 6th, 8th, or 12th house positions from each other.",
    },
    "amala": {
        "name": "Amala Yoga",
        "description": "Amala Yoga ('Pure' or 'Spotless') is formed when a natural benefic planet (Jupiter, Venus, Mercury, or strong waxing Moon) occupies the 10th house from either Lagna or Moon. Per BPHS: 'If exclusively a benefic resides in the 10th from Lagna or Moon, the native attains fame that endures as long as Moon and stars exist.' Per Phaladeepika: 'A spotless, stainless combination when benefic is in 10th, ideally unaspected by malefic.' **Effects**: Lasting fame, recognition, and admiration in society; financial prosperity and material success through profession; virtuous conduct, charitable nature, spotless character; progressive and successful career with leadership positions; balanced life with emotional satisfaction. **Planet-Specific Effects**: Jupiter in 10th—wise, influential leader, excellent speaker, respected profession; Venus in 10th—success in creative arts, fashion, diplomacy, glamour industries; Mercury in 10th—analytical/communication skills, success in finance, writing, journalism. **Strength Factors**: Planet should be strong (own sign/exalted/friendly sign), unafflicted by malefics (Saturn, Rahu, Ketu, Mars). Multiple benefics in 10th significantly amplify results. Strong Ascendant and well-placed Moon enhance effectiveness.",
        "rule": "Natural benefic planet (Jupiter, Venus, Mercury, or strong Moon) in 10th house from Lagna or Moon.",
    },
    "sunapha": {
        "name": "Sunapha Yoga",
        "description": "Sunapha Yoga is formed when any planet except Sun, Rahu, or Ketu occupies the 2nd house from Moon. Per BPHS: 'A person with Sunapha will be a king or equal to a king, endowed with intelligence, wealth, fame, and self-earned wealth.' Per Phaladeepika and Varahamihira, this yoga signifies 'prosperous' or 'rich.' **Primary Effect - Self-Made Wealth**: Natives earn respect and wealth through their own efforts, not inheritance. Strong financial prosperity, monetary gains, and effective resource management. Long-term material security. **Planet-Specific Effects**: Mars in 2nd from Moon—courage, leadership, success in military/sports/politics; Mercury—intelligence, communication skills, business success; Jupiter—extremely rich, wise, respected, success in teaching/law/spirituality (most auspicious); Venus—creativity, charm, luxury, artistic success, wealth; Saturn—discipline, patience, hard work leading to wealth, possible delays. **Considerations**: Effects diminished if Moon is weak/afflicted, forming planet is combust/retrograde, or malefics aspect the placement. Multiple strong benefics increase potency.",
        "rule": "Any planet except Sun, Rahu, or Ketu in the 2nd house from Moon.",
    },
    "anapha": {
        "name": "Anapha Yoga",
        "description": "Anapha Yoga is formed when any planet except Sun, Rahu, or Ketu occupies the 12th house from Moon. Per BPHS: 'One with Anapha will be like a king, free from diseases, virtuous, famous, charming, and happy.' Per Phaladeepika: 'Those born with Anapha are powerful, healthy, sweet-tempered, enjoy fame, worldly comforts, are well-dressed, contented, and happy.' **Effects**: Commanding presence with leadership qualities; mental strength, self-reliance, emotional stability; physical and moral strength with virtue; material comforts and financial stability; charismatic, pleasant, attractive personality. Considered a Raja Yoga for wealth, success, and high status. **Planet-Specific Effects**: Mars—bold, brave leadership, sometimes haughty/wrathful, success in sports/leadership; Mercury—well-read, good communication, artistic talents, influential speaker; Jupiter—truthful, energetic, affluent, success in finance/banking/education; Venus—charming, intelligent, wealthy, refined, success in arts/luxury; Saturn—disciplined, hardworking, spiritual, possibly isolated if afflicted. This yoga emphasizes inner strength and calm mind, compared to Sunapha's material prosperity focus.",
        "rule": "Any planet except Sun, Rahu, or Ketu in the 12th house from Moon.",
    },
    "durudhara": {
        "name": "Durudhara Yoga",
        "description": "Durudhara Yoga is formed when planets (except Sun, Rahu, Ketu) occupy both the 2nd and 12th houses from Moon simultaneously. This is a combination of Sunapha (2nd) and Anapha (12th) yogas. Per BPHS principles, Moon is 'attended' by planets on both sides, supporting lunar energies (mind/psyche). **Effects**: Financial stability and wealth accumulation; mental strength and emotional balance; courage, virtue, popularity; resilience to navigate challenges. **Planet Combinations**: Jupiter+Venus—wealthy, dignified, learned, calm, attractive, 'royal mien'; Mercury+Venus—learned, artistic, multilingual, poetic, sweet voice; Mercury+Jupiter—faithful, knowledgeable in scriptures, charitable, good speaker; Mars+Mercury—clever, rich, resourceful; Jupiter+Saturn—humble, sweet-tongued, wealthy, learned, calm. **Considerations**: Moon should not be afflicted; planets should not be combust/retrograde; absence of planets on either side creates Kemadruma Dosha (lack of support). Benefic planets amplify positive results; malefic planets introduce complexities. This balanced yoga provides comprehensive life support.",
        "rule": "Planets (except Sun, Rahu, Ketu) in both 2nd and 12th houses from Moon simultaneously.",
    },
    "vesi": {
        "name": "Vesi Yoga (Veshi Yoga)",
        "description": "Vesi Yoga is formed when a planet (except Moon, Rahu, Ketu) occupies the 2nd house from the Sun. Per BPHS Chapter 38: 'A person with Vesi will be truthful, long-bodied, indolent, happy.' Later interpretations expand: **Effects**: Increased willpower and confidence; sharp analytical abilities and intellect; optimism with clear goals; enhanced communication and eloquence; financial stability and prosperity. **Planet-Specific Effects**: Mars—logical thinking, firm convictions, clarity, decisive actions, energetic wealth pursuit; Mercury—practical thinking, adaptability, excellent communication skills, eloquence; Jupiter—fortune, prosperity, abundance, wisdom, success in education/law/finance; Venus—artistic attraction, soft nature, good wealth, reputation, luxury; Saturn—if strong: strong morals, honesty; if afflicted: detachment, reserved nature, loose morals. **Considerations**: Malefic or poorly placed planets may cause excessive material focus, neglecting relationships/spirituality, lack of emotional expression. The 2nd house position supports the Sun's vitality with planetary resources.",
        "rule": "Any planet except Moon, Rahu, or Ketu in the 2nd house from Sun.",
    },
    "vosi": {
        "name": "Vosi Yoga (Vashi Yoga)",
        "description": "Vosi Yoga is formed when a planet (except Moon, Rahu, Ketu) occupies the 12th house from the Sun. Per BPHS Chapter 38: 'A person with Vosi will be skillful, charitable, endowed with fame, learning, and strength.' **Effects**: Remarkable oratory skills; spiritual inclination; excellent memory; genuine nature; ability to make positive first impressions; physical strength; charitable activities; fame and prosperity. **Benefic vs Malefic**: Benefics forming Vosi indicate liberal nature, comfort, wealth, happiness, popularity. Malefics can lead to cruelty, weak eyesight, imbalanced mental states, untruthfulness. **Planet-Specific Effects**: Venus—virtuousness, diplomatic skills, charm, grace, success in arts/creative fields; Jupiter—strength, intelligence, wisdom, religious, respects traditions/relationships; Mercury—sweet speech, beauty, obedience, thoughtfulness, practicality; Saturn—good behavior but possibly hard-skinned, may struggle with loneliness or public disgrace if afflicted. This yoga emphasizes skills and charitable nature from behind-the-scenes planetary support.",
        "rule": "Any planet except Moon, Rahu, or Ketu in the 12th house from Sun.",
    },
    "neddibheda": {
        "name": "Nedi (Neddibheda) Yoga",
        "description": "Neddibheda indicates instability and fluctuation. The planetary formation ('pierced pot') suggests difficulty in retaining wealth, but the native may still experience bursts of fortune. Requires careful management.",
        "rule": "Planets clustered in two adjacent signs (variation of Yuga) not in Kendras.",
    },
    # --- Viparita Raja Yogas (Adversity to Success) ---
    "harsha": {
        "name": "Harsha Yoga",
        "description": "Harsha Yoga is a powerful Viparita Raja Yoga formed when the lord of the 6th house (enemies, diseases, debts) is placed in the 6th, 8th, or 12th house. The term 'Viparita' means 'opposite' or 'reversed,' indicating that challenges and adversities are transformed into sources of strength and success—essentially, a 'negative of a negative becomes positive.' Natives with Harsha Yoga achieve victory over enemies and adversaries, excel in legal battles and litigation, and possess remarkable resilience to face and overcome challenges. They typically enjoy robust health, strong immunity, and enhanced physical vitality. The yoga brings financial prosperity, often through unexpected or adverse events, including potential inheritances. Socially, these individuals earn recognition, respect, and influence, and may attract support from powerful allies. They maintain moral integrity and often develop spiritual inclinations. The yoga is particularly powerful during the Dasha periods of the involved planets. Effects are amplified when the 6th lord is naturally malefic (Mars, Saturn, Rahu, Ketu) as it strengthens resistance and resilience.",
        "rule": "Lord of the 6th house placed in the 6th, 8th, or 12th house from Lagna.",
    },
    "sarala": {
        "name": "Sarala Yoga (Viparita)",
        "description": "Sarala Yoga is a significant Viparita Raja Yoga formed when the Lord of the 8th House (Ayusthana)—governing longevity, sudden events, and transformation—is placed in the 6th, 8th, or 12th house (Dusthana) alone. **Effects per Phaladeepika**: This specific placement confers fearlessness, long life, learnedness, and prosperity to the native. They conquer enemies and challenges, achieving success through difficult circumstances. It creates a 'reversal' of the 8th house's potentially destructive energy into resilience. **Note**: Distinct from 'Shara' (Arrow) Nabhasa Yoga. Sarala is strictly the 8th Lord Viparita Yoga.",
        "rule": "8th Lord occupies the 6th, 8th, or 12th house (Dusthana) without malefic association.",
    },
    "vimala": {
        "name": "Vimala Yoga",
        "description": "Vimala Yoga is a transformative Viparita Raja Yoga formed when the lord of the 12th house (losses, expenditure, isolation, foreign lands, spirituality) is placed in the 6th or 8th house. This yoga represents the ability to convert initial disadvantages and hardships into significant achievements and personal growth. Natives experience sudden unexpected gains, often arising from adverse events—such as winning after initial losses or gaining through risky ventures. They develop strong resilience, overcoming challenges to emerge stronger. When the 12th lord is in the 6th house, there's victory over enemies, protection from losses, controlled expenses, and potential for foreign prosperity in business. When in the 8th house, major positive transformations occur following difficulties, meditation leads to spiritual enlightenment, and financial protection from setbacks is enhanced. The yoga fosters discipline, self-control, inner resilience, and an independent, comfortable life. Natives earn a good name and respect in society, developing humility and authority. Effects manifest strongly during benefic planetary Dashas, though initial challenges may arise during the Dasha of the 12th lord before eventual gains.",
        "rule": "Lord of the 12th house placed in the 6th or 8th house from Lagna.",
    },
    # --- Major Doshas (Challenging Combinations) ---
    "kemadruma": {
        "name": "Kemadruma Dosha",
        "description": "Kemadruma Dosha, known as 'Lonely Moon Yoga,' is a significant affliction occurring when the Moon is isolated in the birth chart—specifically when no planets (excluding Rahu/Ketu) occupy the 2nd and 12th houses from the Moon, and no planets conjoin or aspect the Moon. Since the Moon governs mind, emotions, intuition, and mental stability, this isolation profoundly impacts emotional and material well-being. Natives may experience emotional turbulence, frequent mood swings, anxiety, depression, and difficulty regulating emotions. A persistent feeling of loneliness, isolation, and disconnection is common. Relationships suffer from communication problems, trust issues, and instability. Financial challenges include hurdles in wealth accumulation, unstable income, and losses. Career obstacles manifest as lack of recognition, frequent job changes, and difficulty achieving promotions. However, Kemadruma is canceled (Kemadruma Bhanga) if: the Moon is conjunct/aspected by Jupiter, Venus, or Mercury; the Moon is exalted or in own sign; the Moon is in a Kendra or Trikona from Lagna; or strong Raja Yogas exist. Remedies include worshipping Lord Shiva, chanting Moon mantras ('Om Som Somaya Namah'), wearing Pearl gemstone, observing Monday fasts, and donating white items.",
        "rule": "No planets in the 2nd and 12th houses from Moon; no planets conjunct or directly aspecting Moon.",
    },
    "kalasarpa": {
        "name": "Kala Sarpa Yoga (Dosha)",
        "description": "Kala Sarpa Yoga ('Serpent of Time') forms when all seven planets (Sun to Saturn) are hemmed between Rahu and Ketu in the chart. **Condition**: All planets must be within the arc from Rahu to Ketu (or Ketu to Rahu). **Effects**: Traditionally considered a functional impediment or 'Dosha', it signifies a life of struggle, ups-and-downs, and karmic restrictions until around age 40-42. However, it can also produce extreme highs and success if other Raja Yogas are present (e.g., Jawaharlal Nehru). It acts as an intensifying filter for the chart. **Note**: Distinct from 'Sarpa' Nabhasa Yoga (Malefics in Kendras).",
        "rule": "All 7 planets situated between Rahu and Ketu axis.",
    },
    "adhana": {
        "name": "Adhana Yoga (Conception)",
        "description": "Adhana Yogas relate to the time of conception or prenatal epoch. In some contexts, 'Adhana' can be misread as 'Adhana' (deficiency) in wealth context, but primarily refers to birth viability. **Correction**: If referring to 'No Wealth', correct term is 'Daridra' or 'Kemadruma'. If 'Adhi', see Adhi Yoga.",
        "rule": "Yogas determining the viability of conception/birth.",
    },
    # --- Major Classical Yogas (BPHS, Phaladeepika, Mansagari) ---
    "gajakesari": {
        "name": "Gajakesari Yoga",
        "description": "Gajakesari Yoga is one of the most auspicious and renowned yogas in Vedic astrology, formed when Jupiter (Guru) occupies a Kendra (1st, 4th, 7th, or 10th house) from the Moon (Chandra), or when they are in conjunction or mutual aspect. The name derives from 'Gaja' (elephant—symbolizing wisdom, royalty, strength) and 'Kesari' (lion—symbolizing courage, valor, leadership). As described in Brihat Parashara Hora Shastra and Mansagari, this yoga bestows substantial financial prosperity, steady wealth growth, property acquisition, and overall abundance. The yoga grants profound wisdom, sharp intellect, strong intuition, and excellent reasoning abilities—natives often excel in education, research, teaching, or spiritual studies. It confers dignity, fame, social respect, leadership qualities, and good communication skills. Natives enjoy emotional balance, harmonious relationships, and are seen as guides and motivators. Effects vary by house: 1st house gives leadership and overall prosperity; 4th gives domestic happiness and vehicles; 7th gives marital bliss and business success; 10th gives fame and career growth. Benefits manifest especially during Moon-Jupiter Dasha periods. For full effects, both planets should be strong, unafflicted, and not debilitated or combust.",
        "rule": "Jupiter in a Kendra (1st, 4th, 7th, or 10th) from the Moon, or in conjunction/mutual aspect with Moon.",
    },
    "budhaditya": {
        "name": "Budhaditya Yoga",
        "description": "Budhaditya Yoga is one of the most intellectually potent planetary combinations in Vedic astrology, formed when the Sun (Aditya/Surya) and Mercury (Budha) conjoin in the same house. This yoga represents the powerful fusion of the Sun's radiance, authority, and leadership with Mercury's intellect, communication skills, and analytical abilities. Natives possess exceptionally sharp minds, quick wit, remarkable analytical prowess, strong logical thinking, and superior problem-solving abilities. The yoga enhances learning capacity, memory retention, and creates a natural thirst for knowledge—enabling effortless grasp of complex concepts and academic success. Mercury's influence grants eloquent, persuasive, and articulate communication—making natives effective speakers, writers, and debaters. The Sun provides confidence and authority to present ideas convincingly. Mental resilience and clarity are enhanced, transforming the individual into an 'intellectual powerhouse' whose advice is sought after. For optimal results, the yoga should form in Kendra or Trikona houses (not 6th, 8th, or 12th), both planets should be strong and unafflicted, and Mercury should not be combust (ideally 7-14 degrees from Sun). Natives excel in business, law, literature, teaching, IT, media, journalism, and leadership roles.",
        "rule": "Conjunction of Sun and Mercury in the same house, ideally in Kendra or Trikona, with Mercury not combust.",
    },
    "saraswati": {
        "name": "Saraswati Yoga",
        "description": "Saraswati Yoga is a highly auspicious yoga for wisdom and arts. **Formation**: Mercury, Jupiter, and Venus are in Kendras, Trikonas, or the 2nd house, AND Jupiter is strong (own/exalted/friendly sign). **Effects per BPHS**: The native is highly intelligent, skilled in poetry, narrative, and mathematics; wealthy, famous, and honored; possesses a sweet voice and speech. **Correction**: Distinct from Shara Nabhasa (Arrow). This is the Vidya (Knowledge) Yoga.",
        "rule": "Mercury, Jupiter, Venus in Kendra (1,4,7,10)/Trikona (5,9)/2nd house; Jupiter strong.",
    },
    "neechabhangaraja": {
        "name": "Neecha Bhanga Raja Yoga",
        "description": "Neecha Bhanga Raja Yoga is a highly transformative yoga where the debilitation (Neecha) of a planet is canceled (Bhanga), converting weakness into exceptional strength (Raja Yoga). As described in Phaladeepika and BPHS principles, 'Neecha' means debilitated/fallen, 'Bhanga' means cancellation, and 'Raja' signifies royal results. This yoga often leads to success and recognition even more profound than from an exalted planet, especially after initial struggles. Cancellation conditions include: (1) Dispositor (lord of debilitation sign) in Kendra from Lagna or Moon; (2) Planet exalted in that sign is in Kendra from Lagna/Moon; (3) Debilitated planet and dispositor in mutual exchange or conjunction; (4) Debilitated planet is exalted in Navamsa chart; (5) Retrograde debilitated planet (acts like exaltation); (6) Debilitated planet aspected by its dispositor or exaltation lord; (7) Debilitated planet conjunct an exalted or own-sign planet. Effects include success from adversity, strong comebacks after failures, sudden improvements in finances and reputation, victory in legal/political/career matters, fame, spiritual progress, and rise from humble beginnings to high positions. Effects activate especially during the Mahadasha of the involved planet. Mere Neecha Bhanga doesn't guarantee Raja Yoga—the planet must possess sufficient strength for 'royal' results.",
        "rule": "A debilitated planet meets cancellation conditions (dispositor in Kendra, exaltation lord in Kendra, mutual exchange, exalted in Navamsa, etc.).",
    },
    "adhiyoga": {
        "name": "Adhi Yoga (Chandra Adhi Yoga)",
        "description": "Adhi Yoga, specifically 'Chandra Adhi Yoga,' is a significant planetary combination from Brihat Parashara Hora Shastra, Phaladeepika, and Uttar Kalamrit, formed when natural benefic planets (Mercury, Jupiter, and/or Venus) occupy the 6th, 7th, and/or 8th houses from the Moon. The yoga's strength increases with more benefics involved and their individual strength. Effects include: **Leadership and Authority**—natives become commanders, ministers, or rulers with ability to influence others (Kalikadasa states one benefic creates a leader, two creates greater authority, three can create a king); **Prosperity and Wealth**—financial abundance, luxurious life, sudden riches, and philanthropic nature; **Victory Over Enemies and Health**—freedom from adversaries and major diseases (6th house effect); **Longevity**—long life free from debts, mishaps, and miseries; **Emotional Stability**—benefics supporting Moon provide mental strength, resilience, calm, and balanced decision-making under pressure; **Harmonious Relationships**—7th house benefics contribute to happy marriage and relationship harmony; **Fame and Respect**—social recognition and good reputation. House-specific effects: 6th house gives victory over enemies and powerful support; 7th house gives marital bliss and freedom from misfortune; 8th house gives fame, respect, and significant wealth. For effectiveness, benefics should be strong, unafflicted, and the Moon should be reasonably placed.",
        "rule": "Benefic planets (Mercury, Jupiter, Venus) occupy the 6th, 7th, and/or 8th houses from the Moon.",
    },
    "lagnadhi": {
        "name": "Lagnadhi Yoga",
        "description": "Lagnadhi Yoga ('Adhi from Lagna') is a Raja Yoga formed when benefic planets (Mercury, Jupiter, Venus) occupy the 6th, 7th, and 8th houses from the Ascendant (Lagna), without aspect or conjunction of malefics. **Effects per BPHS**: The native becomes a person of high status, distinct from ordinary men; serves kings or becomes a king/minister; learned, wealthy, and long-lived; victorious over enemies (6th house), happy in marriage (7th house), and resilient (8th house). **Difference from Chandradhi**: Forms from Lagna, making it more dependent on the birth time and Ascendant strength.",
        "rule": "Benefics (Mercury, Jupiter, Venus) in 6th, 7th, 8th from Lagna.",
    },
    "chandramangala": {
        "name": "Chandra Mangala Yoga",
        "description": "Chandra Mangala Yoga (also called Shashi Mangal Yoga or Mahabhagya Yoga) is a powerful planetary combination formed when Moon (Chandra) and Mars (Mangal) conjoin in the same house or mutually aspect each other. Moon represents emotions, mind, intuition, and peace; Mars signifies energy, action, courage, and determination. Their blending creates a dynamic, potent aspect combining emotional depth with assertive energy. **Positive Effects**: Enhanced willpower and determination; confidence, courage, and risk-taking ability; dynamic, vibrant, passionate personality; strong financial prosperity and wealth generation (widely considered a 'Dhan Yoga' or 'Mahabhagya Yoga'); leadership qualities, entrepreneurial spirit, and strategic thinking; mental toughness and quick intuitive decisions; protective and loyal nature; success, popularity, and fame. **Negative Effects** (if afflicted): Aggression and short temper; emotional volatility and mood swings; impulsive decisions; relationship difficulties; potential financial instability; mental stress if Moon is weak; blood-related health issues. **House Effects**: 1st house—assertive, bold personality, leadership, success in politics/defense; 2nd house—potential millionaire, luxury, strong communication; 4th house—automobiles, property, family stability; 5th house—intense romance, creative success; 10th house—ambition, fame, career recognition. Most potent in Kendra/Trikona houses among Jupiter's beneficial influence, which purifies effects.",
        "rule": "Moon and Mars in conjunction in the same house, or in mutual aspect (7th house aspect).",
    },
    "guruchandal": {
        "name": "Guru Chandal Yoga",
        "description": "Guru Chandal Yoga is a significant and complex planetary combination formed when Jupiter (Guru) and Rahu conjoin in the same house. Jupiter represents wisdom, knowledge, spirituality, righteousness, and morality; Rahu represents illusion, materialism, obsession, unconventional behavior, and desire to break boundaries ('Chandal' refers to outcaste qualities). This conjunction creates conflicting energies where Rahu's materialistic nature interacts with Jupiter's ethical guidance. **Generally Negative Effects**: Confusion and decision-making difficulty; moral and ethical conflicts (struggle distinguishing right from wrong); impulsiveness, recklessness, and anger issues; relationship problems and immature behavior; interruptions in higher education or falling under false gurus; spiritual delusion—claiming advancement without genuine transformation; legal and financial issues if in 6th/8th/12th houses; weakening of Jupiter's karakatvas (noble character, wealth, wisdom). **Potential Positive Effects** (under certain conditions): Strong desire for knowledge and personal growth; rebellious, independent, innovative thinking; research and scientific aptitude; mysterious and occult knowledge; success (though methods may be questionable). Effects depend heavily on house/sign placement, planetary strength, and aspects. The closer the conjunction (within 8 degrees), the more potent effects. **Classical Note**: Some debate whether this yoga appears explicitly in ancient texts or is a modern interpretation. **Remedies**: Worship Lord Shiva, chant Vishnu Sahastranaam, Guru Mantra, strengthen Jupiter with yellow sapphire, pacify Rahu with specific pujas.",
        "rule": "Jupiter and Rahu in conjunction in the same house of the birth chart.",
    },
    "angarak": {
        "name": "Angarak Yoga",
        "description": "Angarak Yoga is formed when Mars (Mangal) and Rahu conjoin in the same house, creating one of the most intense planetary combinations in Vedic astrology. The name 'Angarak' means 'burning ember' or 'fiery coal,' reflecting the intensified fiery energy when Rahu amplifies Mars's already aggressive nature. According to BPHS principles, Rahu strengthens the planet it associates with, making Mars's effects felt more powerfully. **Negative Effects**: Heightened aggression, short temper, difficulty controlling anger; impulsive and rash behavior; risk-taking and rebelliousness; frequent conflicts, arguments, and legal disputes; propensity for accidents, injuries, and blood-related disorders; unconventional thinking that may lead to unethical practices; strained relationships with family, friends, and partners; career instability due to conflicts and rash decisions. **Positive Effects** (if channeled constructively): Immense drive, courage, and determination; fearlessness and ambition in competitive fields (sports, military, engineering, politics); ability to break barriers and achieve extraordinary success. Effects depend heavily on house and zodiac sign placement—fiery signs or Capricorn (Mars exalted) lend to courage and ambition; watery signs heighten emotional turmoil. Benefic aspects can mitigate negative effects. The conjunction is particularly challenging in houses 1, 4, 7, 8, and 12.",
        "rule": "Mars and Rahu in conjunction in the same house of the birth chart.",
    },
    "pitradosha": {
        "name": "Pitra Dosha (Grahan Yoga)",
        "description": "Pitra Dosha, often associated with Sun-Rahu conjunction (Grahan Yoga - 'eclipse yoga'), signifies ancestral karmic debts from unfulfilled duties, improper rituals, or wrongdoing by or against ancestors. The Sun represents soul, father, authority, and self-confidence; Rahu represents desires, illusions, and materialism. When conjoined, Rahu's illusory nature overshadows Sun's natural brilliance. **Effects by House**: 1st house—desire for fame, dominance, identity conflicts; 5th/9th houses—strongest indicators of Pitra Dosha, suggesting karmic blockage from paternal ancestors; 7th house—partner overshadowing, marital problems; 8th house—unexpected events, fraudulent behavior potential; 10th house—career stress, reputation issues. **General Effects**: Internal conflict between true self and projected image; double-faced personality; delays in marriage, career growth, or childbirth; financial losses; family disputes; chronic illnesses; mental distress. **Remedies**: Perform Shraddh and Tarpan during Pitra Paksha; respect living elders and parents; donate food, clothes to Brahmins, poor, and cows; worship Lord Vishnu (as Sri Ram) or Lord Shiva; offer water to Sun at sunrise (Surya Arghya); chant Gayatri Mantra, Aditya Hridayam Stotra; worship Peepal tree; perform Narayan Bali or Naag Bali at holy places like Trimbakeshwar for ancestors who died unnaturally.",
        "rule": "Sun and Rahu in conjunction (Grahan Yoga), or Rahu in 5th/9th house indicating ancestral karmic debts.",
    },
    "shrapit": {
        "name": "Shrapit Yoga (Cursed Yoga)",
        "description": "Shrapit Yoga is formed when Saturn (Shani) and Rahu conjoin in the same house, or when Saturn aspects Rahu. The term 'Shrapit' means 'cursed,' indicating karmic debts from past lives. BPHS describes various 'Shapa' (curses) attributed to past-life karmas, and the Saturn-Rahu combination manifests as one of the most challenging. **General Effects**: Life-long struggles to enjoy comforts; unresolved karmic patterns manifesting as prolonged suffering; mental stress, anxiety, restlessness; negative thoughts, feeling unlucky; cancellation or weakening of other beneficial yogas. **Relationship Effects**: Family disputes, marital discord, divorce, separation; issues with children (conception difficulties, miscarriages). **Career/Financial**: Career obstacles, business failures, delayed wealth accumulation, job instability. **Health**: Chronic illnesses, recurring physical/mental issues. **House-Specific Effects**: 1st house—physical/mental trauma; 2nd—family disputes, financial instability; 4th—domestic unhappiness, accidents; 5th—children problems (strongest indicator); 7th—severe marital issues; 8th—health challenges, interest in occult; 10th—career ups and downs; 12th—foreign residence, being cheated. **Positive potential**: If Saturn is strong (6th/10th/11th house or exalted), can lead to success in unconventional fields, resilience, spiritual growth. **Remedies**: Chant 'Om Sham Shanaishcharaya Namah' and 'Om Bhram Bhreem Bhroum Rahave Namah'; Maha Mrityunjaya Mantra; Hanuman Chalisa; perform Shani Rahu Shrapit Dosh Nivaran Puja; Rudrabhishek for ancestors; feed crows and fish on Saturdays; worship Lord Hanuman and Shiva.",
        "rule": "Saturn and Rahu conjoin in the same house, or Saturn aspects Rahu.",
    },
    "daridra": {
        "name": "Daridra Yoga (Poverty Yoga)",
        "description": "Daridra Yoga is formed when the lord of the 11th house (gains, income, fulfillment) is placed in dusthana houses (6th, 8th, or 12th). The term 'Daridra' from Sanskrit means 'poverty' or 'lack,' indicating difficulty in accumulating or maintaining wealth. Per Phaladeepika principles, the 11th house governs gains and desires, while dusthanas represent obstacles. **11th Lord in 6th House**: Income may arise from dealing with obstacles, disputes, diseases (legal, medical, service careers); financial fluctuations; potential debts or conflicts; loss of profit due to litigation if afflicted. **11th Lord in 8th House**: Sudden financial losses; difficulty retaining wealth; financial instability; possible unexpected gains/inheritance but also fraud/speculation losses; obstacles hindering profit accumulation. **11th Lord in 12th House**: Lower earnings coupled with higher expenses; unstable finances throughout life; income from foreign sources possible; significant expenditures, business losses, savings challenges. **Important**: The whole chart must be considered—planet strength, aspects, conjunctions. If 11th lord also rules a dusthana and is strong, it can contribute to Viparita Raja Yoga (converting negatives to positives). **Remedies**: Spiritual practices; Lakshmi mantra chanting; specific yagnas; focus on good karma; these practices lessen impact and build resilience.",
        "rule": "Lord of the 11th house placed in the 6th, 8th, or 12th house (dusthana houses).",
    },
    "yukta": {
        "name": "Yukta Yoga (Moon-Venus)",
        "description": "Yukta Yoga, formed by the conjunction of the Moon and Venus, is a powerful configuration for social magnetism and material comfort. The Moon (mind) and Venus (desire/beauty) blending together creates a native who is inherently charming, artistic, and skilled in navigating human relationships. They often enjoy a life filled with luxuries, fine clothes, and vehicles. While it can indicate a fluctuating mind or romantic indulgences, it generally ensures that the native is never without support or resources. It is a signature of popularity and grace.",
        "rule": "Conjunction of Moon and Venus.",
    },
    "mahadhana": {
        "name": "Maha Dhana Yoga",
        "description": "Maha Dhana Yoga involving the lords of the 2nd (accumulated wealth) and 11th (gains) houses is one of the most potent indicators of financial success. When these two lords conjoin or mutually aspect, they create a 'circuit of wealth' where earnings are effectively retained and multiplied. The native possesses an innate acumen for handling money, banking, or commercial ventures. Unlike simple Dhana yogas, this combination often suggests wealth that grows continuously throughout life.",
        "rule": "Conjunction or mutual aspect of 2nd and 11th Lords.",
    },
    "chandramangala": {
        "name": "Chandra Mangala Yoga",
        "description": "Chandra Mangala Yoga is a powerful Dhana (wealth) Yoga formed when Moon (Chandra) and Mars (Mangala) are in conjunction or mutual aspect. Per BPHS and classical texts, this yoga combines the Moon's mental/emotional nature with Mars's energy and drive. **Formation**: (1) Moon and Mars conjunct in the same house (strongest); (2) Moon and Mars in mutual 7th house aspect (180°). **Positive Effects**: Immense financial wealth and material prosperity; self-made fortune through personal effort; courage, determination, and fearless nature; leadership qualities and entrepreneurial success; dynamic personality across work and personal life; swift, intuitive decision-making; success in business, property, investments, competitive fields. **Negative Effects (when afflicted)**: Quick temper, impatience, emotional volatility; impulsive actions and rash decisions; restlessness, mental stress, anxiety; strained relationships, arguments with spouse/mother; potential for accidents or blood-related health issues. **House Effects**: 7th house gives intense partnerships but volatility; 10th house indicates active, ambitious career; 12th house brings intense inner/spiritual life. **Strength factors**: Stronger in Kendra/Trikona houses; amplified by Jupiter/Venus aspects; stronger when one planet is exalted or in own sign.",
        "rule": "Moon and Mars in conjunction or mutual aspect. Dhana Yoga per BPHS for self-earned wealth.",
    },
    "guruchandra": {
        "name": "Guru Chandra Yoga",
        "description": "Guru Chandra Yoga forms when Jupiter (Guru) and Moon (Chandra) conjoin in the same house, blending Jupiter's wisdom, expansion, and higher knowledge with Moon's mind, emotions, and intuition. Per BPHS, this is highly auspicious as both are natural benefics. **Relationship to Gajakesari**: Guru Chandra Yoga is the specific conjunction form; when Jupiter is in Kendra from Moon (1st, 4th, 7th, 10th), it becomes the celebrated Gajakesari Yoga. **Effects**: Mental brilliance, intelligence, and sharp intellect; emotional balance, stability, and optimism; significant financial prosperity and wealth; social status, recognition, and fame; righteousness, kindness, and generosity; good fortune and divine blessings; philosophical and spiritual inclination; excellent for education, learning, and teaching. **House-Specific Effects**: 1st house enhances confidence and leadership; 4th house brings stable home life and property; 7th house blesses partnerships and marital happiness; 10th house gives excellent career and public recognition. **Strongest when**: Both planets are strong in dignity, not combust, aspected by benefics. This yoga particularly benefits during Jupiter and Moon dashas, bringing expansion of mind, wealth, and spiritual understanding.",
        "rule": "Jupiter and Moon conjunct in the same house. Related to Gajakesari when Jupiter is in Kendra from Moon.",
    },
    "harsha": {
        "name": "Harsha Yoga (Viparita 6th Lord)",
        "description": "Harsha Yoga is one of the three Viparita Raja Yogas, formed when the 6th house lord (enemies, debts, diseases) is placed in the 6th, 8th, or 12th house—another dusthana. Per Phala Deepika (Ch.6, Sl.63), this placement neutralizes 6th house malefic effects. **Key Principle**: Dusthana lords in dusthanas destroy each other's negativity, converting challenges into advantages. **Formation**: 6th Lord in 6th house (own house—best); 6th Lord in 8th house; 6th Lord in 12th house. **Effects according to classical texts**: Victory over enemies and protection from adversaries; good health and recovery from diseases; clearing financial troubles and debt relief; gaining wealth through unexpected means; fame, social standing, and influential friendships; ethical character and fear of sinful deeds; optimism, resilience, and willpower in crises. **Important BPHS Caveat**: Parashara presents nuanced views—6th lord in 6th gives mediocre wealth with kinsmen enmity; in 8th may cause sickness, base desires; in 12th may lead to spending on vices. **Best Results When**: 6th lord is inherently benefic; strong overall horoscope; benefic aspects from Jupiter/Venus. The yoga works best for transforming adversity into strength through effort.",
        "rule": "6th Lord in 6th, 8th, or 12th house. Part of Viparita Raja Yoga trio (Harsha, Sarala, Vimala).",
    },
    "bahuvidya": {
        "name": "Bahu Vidya Yoga",
        "description": "Bahu Vidya Yoga ('Many Knowledge Yoga') forms through the conjunction or aspect of Mercury and Rahu. Per classical texts, this yoga grants knowledge in multiple disciplines, creating a versatile and brilliantly restless mind. **Formation**: Mercury conjunct Rahu; Mercury aspecting or aspected by Rahu. **Effects**: Expertise in multiple subjects and disciplines; command over various languages; skill in sciences, arts, and unconventional topics; intelligent, quick-witted, and adaptable mind; success in research, occult sciences, technology; communication skills with unusual or foreign elements; potential for innovative or unorthodox approaches. **Challenging aspects**: Restless mind that may struggle to settle; tendency toward nervous energy or anxiety; may face criticism or misunderstanding; potential for misuse of communication if afflicted. **Career**: Success in languages, translation, research, technology, communication, astrology, occult studies, foreign fields. **Strongest when**: Mercury is strong in own sign or exaltation; Rahu is well-placed (not in inimical signs); benefic aspects moderate Rahu's intensity.",
        "rule": "Mercury conjunct or in aspect with Rahu. Also known as multi-discipline knowledge yoga.",
    },
    "dhenu": {
        "name": "Dhenu Yoga (Cow)",
        "description": "Dhenu Yoga ('Cow Yoga') is a highly auspicious Dhana Yoga from BPHS, named after the sacred cow which symbolizes abundance, nourishment, and divine blessing in Hindu tradition. It forms through benefic 2nd lord associations in favorable positions. **Formation**: Benefic 2nd Lord in good houses associated with other benefics; OR Lord of Lagna in 2nd, 2nd Lord in 11th, and 11th Lord in 2nd (variation). **Effects per classical texts**: The native possesses gold, grains, and material wealth in abundance; commands a large family with many dependents; lives a luxurious and comfortable life; generous and nurturing like the cow; wealth from agriculture, land, cattle, or nourishing professions; steady accumulation of assets that support others; religious and charitable disposition; good family values and strong lineage. **Spiritual significance**: The cow represents dharmic wealth—earning through righteous, nourishing means. This yoga particularly manifests through careers involving food, agriculture, real estate, banking, and hospitality.",
        "rule": "Benefic 2nd Lord with other benefics in auspicious houses. Named after the sacred cow symbolizing abundance.",
    },
    "gada": {
        "name": "Gada Yoga (Mace)",
        "description": "Gada Yoga ('Mace Yoga') is an Akriti (shape) Nabhasa Yoga from BPHS, formed when all planets occupy two adjacent Kendras (quadrants). The mace symbolizes the weapon of Lord Vishnu (Kaumodaki), representing power, protection, and the ability to destroy obstacles. **Formation conditions**: All seven planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy only two consecutive Kendras (e.g., 1st and 4th; 4th and 7th; 7th and 10th; 10th and 1st). **Effects per Saravali and BPHS**: The native is strong, determined, and mentally balanced; wealthy through legitimate powerful means; capable in religious rites and ceremonies; skillful in scriptures, music, and sacred arts; lives a prosperous life dedicated to higher pursuits; possesses a protective and commanding presence; overcomes obstacles and defeats enemies; may live to around 70-90 years with good health. **Character**: Like the mace-wielding deity, these natives have the strength to protect others and destroy obstacles. They often take leadership roles requiring both power and righteousness.",
        "rule": "All planets occupy two adjacent Kendra houses (1-4, 4-7, 7-10, or 10-1). Akriti Nabhasa yoga.",
    },
    # --- Vimsottari Dasha System (5 Levels from BPHS) ---
    "mahadasha": {
        "name": "Mahadasha (Major Period - Level 1)",
        "description": "The Mahadasha is the primary ruling period in the Vimsottari Dasha system from Brihat Parashara Hora Shastra, spanning 6-20 years depending on the planet. It sets the overarching 'climate' and major life theme for its duration. The Vimsottari system operates on a 120-year cycle with nine planets governing specific periods: **Sun (6 years)**, **Moon (10 years)**, **Mars (7 years)**, **Rahu (18 years)**, **Jupiter (16 years)**, **Saturn (19 years)**, **Mercury (17 years)**, **Ketu (7 years)**, **Venus (20 years)**. The sequence is fixed: Sun → Moon → Mars → Rahu → Jupiter → Saturn → Mercury → Ketu → Venus. **Interpretation**: Effects depend on the Mahadasha lord's strength (exaltation, debilitation, own sign), placement (Kendra/Trikona favorable; 6th/8th/12th challenging), house ownership, and associations. **Favorable conditions**: Strong, exalted Mahadasha lord in Kendra/Trikona brings positive outcomes—a well-placed Jupiter Mahadasha grants sovereignty, riches, respect, and property. **Unfavorable conditions**: Weak, debilitated, or afflicted Mahadasha lord in dusthana houses causes difficulties—a weak Mercury Mahadasha brings agony, anxiety, disease, and loss of wealth. The Mahadasha lord dictates major life events, character expression, and even physical appearance during its period.",
        "rule": "Primary life period determined by Moon's Nakshatra at birth. Formula: (Elapsed degree of Nakshatra / 13°20') × Planet's Years.",
    },
    "antardasha": {
        "name": "Antardasha (Sub-Period/Bhukti - Level 2)",
        "description": "The Antardasha (also called Bhukti) is the second level of the Vimsottari Dasha system, lasting 3-24 months. Within each Mahadasha, there are nine Antardashas ruled by each planet in the fixed sequence. The Antardasha represents the 'seasonal' change within the major life theme, modifying and refining the Mahadasha effects. **Calculation**: (Mahadasha Years × Antardasha Planet's Years) / 120 = Duration in years. Example: Jupiter Mahadasha (16 yrs) with Saturn Antardasha (19 yrs) = (16×19)/120 = 2.53 years ≈ 2 years, 6 months. **Interpretation**: The Antardasha lord modifies Mahadasha results based on: (1) Placement relative to Mahadasha lord (Kendra/Trikona favorable; 6th/8th/12th challenging); (2) Natural friendship/enmity between the planets; (3) Strength and dignity of the Antardasha lord. A challenging combination like Rahu Mahadasha with Saturn Antardasha may cause mental stress, delays, and confusion. Conversely, benefic Antardasha lords well-placed and friendly to the Mahadasha lord bring success, happiness, and fulfillment. Effects are often more acutely felt due to shorter duration compared to Mahadasha.",
        "rule": "Sub-period calculation: (MD Years × AD Years) / 120. Sequence follows the fixed planetary order starting from Mahadasha lord.",
    },
    "pratyantardasha": {
        "name": "Pratyantardasha (Sub-Sub-Period - Level 3)",
        "description": "The Pratyantardasha is the third level of Vimsottari Dasha, lasting 3 days to 6 months. It further subdivides the Antardasha and represents 'monthly' events and specific shifts within the sub-period. **Purpose**: The Pratyantardasha lord acts as a trigger for events, specifying *when* a particular outcome indicated by the Mahadasha and Antardasha will manifest. It provides crucial precision for timing specific events like job changes, marriage proposals, health incidents, travel, or important decisions. **Calculation**: (Antardasha months × Pratyantardasha Planet's Years) / 120. **Interpretation**: Effects depend on: (1) Strength and nature of the Pratyantardasha lord; (2) Relationship with Mahadasha and Antardasha lords; (3) Placement in the natal chart. For example, a Ketu Pratyantardasha can bring detachment, spiritual growth, or confusion depending on its chart placement. The Pratyantardasha helps astrologers pinpoint specific timing within broader dasha predictions.",
        "rule": "Sub-sub-period calculation: (AD duration × PD Years) / 120. Spans 3 days to 6 months depending on planets involved.",
    },
    "sookshmadasha": {
        "name": "Sookshmadasha (Sub-Sub-Sub-Period - Level 4)",
        "description": "The Sookshmadasha is the fourth level of Vimsottari Dasha, lasting hours to days. It provides highly detailed and immediate results, offering insights into day-to-day or week-to-week circumstances. **Purpose**: Sookshmadasha explains sudden emotional shifts, mood changes, and rapid events that broader dasha levels cannot capture. It is used for micro-event predictions such as marriage proposals, job changes, health issues, accidents, or childbirth timing. **Calculation**: Divide the Pratyantardasha duration by the planet's proportion of 120 years. Requires precision of Julian Days and seconds for accuracy. **Interpretation**: Effects are determined by the ruling planet and its chart placement. A well-placed Jupiter Sookshmadasha might bring spiritual growth or financial gain, while a Rahu Sookshmadasha could lead to confusion or unexpected events. The Sookshmadasha is essential for understanding daily mood and immediate actions.",
        "rule": "Sub-sub-sub-period calculation: (PD duration × SD Years) / 120. Spans hours to a few days. Requires Julian Day precision.",
    },
    "pranadasha": {
        "name": "Pranadasha (Smallest Unit - Level 5)",
        "description": "The Pranadasha is the fifth and smallest unit of the Vimsottari Dasha system, operating within the Sookshmadasha. It lasts only minutes to hours and represents the 'hourly vibration' or 'moment of breath.' **Purpose**: Pranadasha offers the most granular view of life, breaking down periods into specific moments. It is critical for: (1) Understanding nuances of very immediate future events; (2) Precise timing of specific activities (optimal moment for business launch, surgery, important meetings); (3) Muhurta (auspicious timing) selection for ceremonies. **Interpretation**: While extremely brief, Pranadasha influence can be profound—during a Sun Pranadasha, one might experience physical distress or danger; during a Moon Pranadasha, enjoyment and comfort are favored. Astrologers use this level to advise on the best times to undertake or avoid certain actions, maximizing favorable outcomes during crucial moments. **Precision Note**: A 1-minute error in birth time can shift Pranadasha by several minutes, potentially changing predicted event timing. Accurate birth time and Lahiri Ayanamsa (approximately 24°13'10\" as of 2026) are essential.",
        "rule": "Smallest dasha unit calculation: (SD duration × PrD Years) / 120. Spans minutes to hours. Essential for Muhurta timing.",
    },
    # --- Nine Planet Mahadasha Effects (BPHS-based) ---
    "sun_mahadasha": {
        "name": "Sun (Surya) Mahadasha",
        "description": "Sun Mahadasha lasts 6 years per BPHS and is ruled by Surya, the soul, ego, authority, and life force. **Positive Effects (strong Sun)**: Intense personal growth, intellectual brilliance, success, increased fame; career advancement and public recognition; leadership positions, administrative roles, politics; promotions, government jobs, business growth; enhanced self-confidence, willpower, assertiveness; improved health, vitality, natural healing; spiritual growth, self-awareness, deeper connection to inner values. **Negative Effects (weak/afflicted Sun)**: Overconfidence, ego issues, arrogance, dominance; conflicts with authority figures/superiors; heart, eye, and bone health concerns; family tensions, separation from family; stress, anxiety, body pains. **Career**: Favorable for public recognition, government positions, authority roles. **Health**: Strong Sun improves vitality; weak Sun causes heart/eye/bone issues. **Spirituality**: Enhanced spiritual articulation and clarity. Effects depend on Sun's house placement, sign dignity, and aspects.",
        "rule": "Duration: 6 years. Significations: Soul, father, authority, government, health, self-confidence, leadership.",
    },
    "moon_mahadasha": {
        "name": "Moon (Chandra) Mahadasha",
        "description": "Moon Mahadasha lasts 10 years per BPHS and is ruled by Chandra, governing the mind, emotions, intuition, and mental health. **Positive Effects (strong Moon)**: Heightened emotional sensitivity, compassion, intuition; mental peace, clarity, inner tranquility; enhanced emotional intelligence and empathy; boosted creativity, imagination, artistic expression (music, art, writing); deepened familial bonds, especially with mother; meaningful relationships with increased empathy. **Negative Effects (weak/afflicted Moon)**: Emotional highs and lows, frequent mood swings; mental unrest, anxiety, depression, restlessness; psychological tension, sleep disturbances, overthinking; confused or impulsive decision-making; over-dependency on others for emotional support. **Mind**: Strong Moon brings peace; weak Moon causes mental instability. **Creativity**: Significantly boosted imagination and artistic talents. **Relationships**: Deepened family bonds, nurturing environment. Effects depend on Moon's phases (waxing favored), house placement, and aspects.",
        "rule": "Duration: 10 years. Significations: Mind, mother, emotions, public, fluids, mental peace, intuition, creativity.",
    },
    "mars_mahadasha": {
        "name": "Mars (Mangal) Mahadasha",
        "description": "Mars Mahadasha lasts 7 years per BPHS and is ruled by Mangal, embodying energy, courage, ambition, and action. **Positive Effects (strong Mars)**: Significant career advancement and success; surge in ambition, determination, bold actions; leadership positions, entrepreneurial ventures; success in defense, military, law enforcement, engineering, sports, real estate; promotions, rapid career growth; increased confidence, willpower, fearless attitude; risk-taking and initiative leading to success. **Negative Effects (weak/afflicted Mars)**: Career instability, workplace conflicts, obstacles; impulsiveness leading to financial losses; aggression, short temper, anger issues; arguments, strained relationships, legal disputes; accidents, injuries, surgeries. **Career**: Highly favorable for leadership, competitive fields. **Courage**: Notable rise in self-esteem and mental strength. **Health**: Strong Mars gives energy; weak Mars causes accidents/surgeries. Per BPHS, strong Mars in Kendra/Trikona brings 'splendor due to grace of ruler,' governmental recognition, wealth and land gains.",
        "rule": "Duration: 7 years. Significations: Brothers, courage, energy, property, surgery, military, sports, action, drive.",
    },
    "rahu_mahadasha": {
        "name": "Rahu Mahadasha",
        "description": "Rahu Mahadasha lasts 18 years per BPHS and is ruled by Rahu, the shadow planet of illusion, obsession, and desires. **General Effects**: Period of intense desires and ambitions; Rahu amplifies unfulfilled desires and material cravings; strong drive for success, wealth, recognition; obsession with particular outcomes, bypassing rules. **Positive Effects (well-placed Rahu)**: Sudden career growth, unexpected wealth, foreign travel, luxury, name, and fame; success in unconventional fields, technology. **Negative Effects (afflicted Rahu)**: Confusion, difficulty distinguishing right from wrong; bad habits, addictions, self-destructive behaviors; mental stress, anxiety, restlessness; financial problems, relationship turmoil; health issues (nervous system, digestion); deceit and mirage in life. **Per BPHS**: Rahu in Cancer, Scorpio, Virgo, Sagittarius, or 3rd/6th/10th/11th houses, or with Yoga Karaka in exaltation = happiness, wealth, recognition. Rahu in 8th/12th or with Maraka = troubles, mental agony, loss of position. Nine Antardashas within modify the 18-year effects significantly.",
        "rule": "Duration: 18 years. Significations: Obsession, foreign, illusion, unconventional, technology, desires, materialism.",
    },
    "jupiter_mahadasha": {
        "name": "Jupiter (Guru) Mahadasha",
        "description": "Jupiter Mahadasha lasts 16 years per BPHS and is ruled by Guru/Brihaspati, the planet of wisdom, expansion, and fortune. **Positive Effects (strong Jupiter)**: Intellectual elevation, clarity of thought, academic success; heightened interest in philosophy, law, religion; deep moral and ethical responsibility; financial gains, new job opportunities, promotions; business expansion, increased recognition; spiritual awakening, meditation, higher consciousness; happy married life, good family bonding; blessings with children (if in 5th house); strong immunity, positive thinking, peace of mind. **Negative Effects (weak/afflicted Jupiter)**: Over-optimism, unrealistic expectations; impractical decisions, overindulgence; financial instability, delays in promotions, job stress; conflicts in relationships. **Career**: Booster for teaching, law, finance, counseling. **Spirituality**: Strong inclination toward spiritual growth. Per BPHS, strong Jupiter in friendly signs (Sagittarius, Pisces, Cancer) or exalted brings immense positivity, wealth, wisdom, and spiritual alignment.",
        "rule": "Duration: 16 years. Significations: Wisdom, children, fortune, spirituality, teachers, expansion, dharma, higher learning.",
    },
    "saturn_mahadasha": {
        "name": "Saturn (Shani) Mahadasha",
        "description": "Saturn Mahadasha lasts 19 years per BPHS and is ruled by Shani, the planet of discipline, responsibility, karma, and longevity. **Positive Effects (strong Saturn)**: Stable career growth through consistent effort; promotions in administration, government, law, real estate, mining, engineering, judiciary; immense wealth and financial stability through long-term planning; strong foundation for future success; humility, endurance, moral strength. **Negative Effects (weak/afflicted Saturn)**: Career stagnation, job delays, increased workload; pressure to fulfill duties and karmic debts; conflict with colleagues/superiors, job loss possible; chronic illnesses, delays, setbacks. **Karma**: The 'Karmic Judge' (Karma Ka Karta) - consequences of past actions manifest; karmic retribution and difficult lessons. **Discipline**: Enforces patience, structure, self-reflection, introspection. **Spirituality**: Spiritual growth, detachment from material pleasures, increased morality. Per BPHS, exalted Saturn or in own sign brings recognition, opulence, fame, success; debilitated Saturn brings distress and obstacles.",
        "rule": "Duration: 19 years. Significations: Karma, longevity, discipline, servants, delays, chronic issues, hard work, perseverance.",
    },
    "mercury_mahadasha": {
        "name": "Mercury (Budha) Mahadasha",
        "description": "Mercury Mahadasha lasts 17 years per BPHS and is ruled by Budha, governing intelligence, communication, logic, and analytical abilities. **Positive Effects (strong Mercury)**: Enhanced speaking, writing, expressive abilities; sharp intellect, analytical prowess, quick wit; increased desire to learn, academic success; creativity, imagination, success in media, business, technology, teaching, marketing; logical thinking, strategic problem-solving, career advancement; networking and social engagement. **Negative Effects (weak/afflicted Mercury)**: Miscommunication, misunderstandings, speech difficulties; overthinking, restlessness, anxiety, confusion; poor decision-making, financial losses; deceptive tendencies or being misled; nervous system issues, skin problems, psychosomatic symptoms. **Communication**: 'Vaani Karkaa' - brings speaking abilities. **Intellect**: Fosters keen intelligence and mental growth. Per BPHS Chapter 60, strong Mercury in exaltation, own sign, or favorable houses brings wealth, reputation, knowledge, and happiness; challenging placements bring anxiety, disease, and loss.",
        "rule": "Duration: 17 years. Significations: Intelligence, communication, business, education, writing, speech, adaptability, youth.",
    },
    "ketu_mahadasha": {
        "name": "Ketu Mahadasha",
        "description": "Ketu Mahadasha lasts 7 years per BPHS and is ruled by Ketu, the shadow planet of spirituality, detachment, and past-life karma. **Spiritual Growth**: Strong pull toward spirituality, self-discovery, meditation; enhanced intuition, psychic abilities, connection to higher realms; deep interest in philosophy, mysticism, occult sciences; spiritual liberation (moksha) and enlightenment tendencies. **Detachment**: Release of attachments to material possessions, ego-based desires; shedding repetitive karmic patterns; relationships undergo changes, lessons in unconditional love; natural withdrawal from worldly involvement. **Challenges**: Confusion, lack of motivation, career instability; sudden losses, health issues (anxiety, nervous system, eye, skin); feelings of loneliness, being ignored; emotional intensity. **Well-placed Ketu (9th/12th house, Kendra/Trikona)**: Peaceful spiritual transformation, wisdom, auspicious results. **Ill-placed Ketu**: Isolation, health problems, significant losses. The period guides toward profound spiritual insights, self-realization, and inner contentment.",
        "rule": "Duration: 7 years. Significations: Spirituality, moksha, detachment, past karma, isolation, intuition, occult, renunciation.",
    },
    "venus_mahadasha": {
        "name": "Venus (Shukra) Mahadasha",
        "description": "Venus Mahadasha lasts 20 years per BPHS (the longest), ruled by Shukra, the planet of love, beauty, wealth, and luxury. **Positive Effects (strong Venus)**: Enhanced harmonious relationships with family, friends, partners; new romantic connections or deepened existing bonds; increased domestic harmony, understanding, mutual respect; significant financial growth, acquisition of luxury items; improved lifestyle, high-return investments; career advancement in beauty, fashion, entertainment, luxury goods; enhanced artistic abilities, creative expression; social popularity, charm, charisma. **Negative Effects (weak/afflicted Venus)**: Infidelity, lack of commitment, emotional unrest, marital discord; economic difficulties, poor financial decisions, excessive expenditure; overindulgence, addiction to pleasures, vanity; health issues (reproductive organs, skin, kidneys). **Love**: Higher likelihood of finding suitable partner; married individuals enjoy harmony. **Wealth**: Strongly linked to financial prosperity and material comforts. Per BPHS, strong Venus promises 'all enjoyment, like those of a king'; unfavorable sub-periods bring 'agony' or 'quarrels.'",
        "rule": "Duration: 20 years. Significations: Love, marriage, beauty, wealth, luxury, arts, vehicles, pleasures, creativity.",
    },
    # --- Jaimini Yogas ---
    "aputra": {
        "name": "Aputra Yoga",
        "description": "Aputra Yoga in Jaimini astrology indicates challenges regarding progeny. It may signify few children, delay in childbirth, or worries concerning children. This is typically analyzed through the Putrakaraka and 5th house.",
        "rule": "Affliction to Putrakaraka or 5th house from Atmakaraka.",
    },
    "bhraatruvriddhi": {
        "name": "Bhraatruvriddhi Yoga",
        "description": "Bhraatruvriddhi Yoga signifies the prosperity and growth of siblings. The native's brothers and sisters are successful, support the native, and add to family strength. Analyzed through the Bhatrikaraka.",
        "rule": "Strong Bhatrikaraka or 3rd house from Atmakaraka receiving benign aspects.",
    },
    "dhanah": {
        "name": "Dhana Yoga (Jaimini)",
        "description": "Jaimini Dhana Yoga indicates great wealth formation. It involves the interaction of the Atmakaraka, Hora Lagna, and the 2nd house. The native accumulates substantial financial resources.",
        "rule": "Association of Atmakaraka, 2nd Lord, or Hora Lagna.",
    },
    "jaiminirajayoga": {
        "name": "Jaimini Raja Yoga",
        "description": "Jaimini Raja Yoga confers high political or executive power. It is formed by the mutual aspect or conjunction of the Atmakaraka and Putrakaraka, or Atmakaraka and Amatyakaraka. It indicates a rise to leadership.",
        "rule": "Conjunction/Aspect of Atmakaraka with Putrakaraka, Amatyakaraka, or 5th Lord.",
    },
    "poornargala": {
        "name": "Poornargala Raja Yoga",
        "description": "Poornargala ('Full Intervention') is a powerful Jaimini Raja Yoga. It forms when a Yogada planet receives beneficial Argala (support) from three sources (signs 2, 4, 11). It grants unobstructed success, immense wealth, and national/international distinction. The native faces no barriers to their rise.",
        "rule": "Yogada in a movable sign receiving Argala from 2nd, 4th, and 11th houses.",
    },
    "tripadargala": {
        "name": "Tripadargala Raja Yoga",
        "description": "Tripadargala represents a 'Three-Quarter' intensity intervention. The native enjoys significant wealth, a well-placed life, and high status, though barriers may exist compared to Poornargala. Success is substantial and enduring.",
        "rule": "Yogada in a fixed sign receiving Argala from two sources.",
    },
    "ardhargala": {
        "name": "Ardhargala Raja Yoga",
        "description": "Ardhargala represents a 'Half' intensity intervention. It ensures a good position and reputation, providing a stable foundation for success. The native is respected but may need to exert more effort than higher Argala types.",
        "rule": "Yogada in a dual sign receiving Argala from one source.",
    },
    "padargala": {
        "name": "Padargala Raja Yoga",
        "description": "Padargala or Basic Argala indicates the initial catalyst for reputation and success. It shows support from family or environment. While less intense than others, it provides the essential support structure for life achievements.",
        "rule": "Planets in 2nd, 4th, or 11th from a significator.",
    },
    "karakamsa 12th": {
        "name": "Karakamsa 12th House Yoga",
        "description": "The 12th house from Karakamsa Lagna in Jaimini astrology reveals the soul's spiritual inclination, devotion, path to liberation (Moksha), and post-death trajectory. Per Jaimini Sutras, specific planetary placements indicate worship practices and spiritual attainment. **Ketu alone**: Worship of Lord Ganesha or Subramanya; if exalted or in own sign (aspected by benefic), attains heavens. **Sun + Ketu**: Devoted to Lord Shiva (Shaivism); strong spiritual discipline. **Moon + Ketu**: Worships Gauri or goddess forms; emotional devotion, bhakti marga. **Venus + Ketu**: Worships Lakshmi; wealthy and spiritually blessed through abundance. **Mars + Ketu**: Devoted to Lord Subramanya/Kartikeya; courageous spiritual aspirant. **Rahu alone**: Worship of Durga, Kali, or fierce deities; potential for tantric practices. **Saturn in malefic sign**: May worship lower deities or ancestral spirits; spiritual path through difficulty. **Benefic planet**: Generally indicates good expenses, easy belonging, spiritual support, and favorable liberation. **Malefic planet**: Bad expenses, spiritual obstacles, may not achieve final moksha easily. **Vacant 12th house**: Favorable for spiritual surrender without planetary interference. This house fundamentally defines the soul's relationship with the divine and ultimate liberation.",
        "rule": "Planets in the 12th house from Karakamsa Lagna indicate deity worship, spiritual path, and moksha potential per Jaimini.",
    },
    "karakamsa 2nd": {
        "name": "Karakamsa 2nd House Yoga",
        "description": "The 2nd house from Karakamsa Lagna in Jaimini astrology reveals the source of livelihood, wealth, speech patterns, and soul's expression of deeply held values. Per Jaimini Sutras, each planet confers specific career and wealth indications. **Sun**: Political life, government service; if exalted, becomes a minister or high official; authority and recognition. **Full Moon + Venus**: Luxurious, erudite person who earns through dissemination of knowledge; teaching, counseling, luxury trades. **Mars**: Livelihood through metallurgy, chemicals, goldsmithing, blacksmithing, cooking, fire-related professions; for Brahmins, priestly duties or cremation rites. **Mercury**: Skillful in arts and trading, intelligent, well-educated; commerce, communication, writing professions. **Jupiter**: Knower of many subjects, writer, well-versed in Vedic and Vedanta philosophies; though not necessarily skilled orator or grammarian. **Venus**: Sensuous nature, possible long life (around 100 years), involvement in state/political affairs; degrees of Venus refine results. **Saturn**: Livelihood from ancestral vocations, performing yajnas, adhering to ancient customs and traditions. **Rahu**: Can lead to destruction of wealth; caution with heritage. **Ketu**: Results depend on aspects—Venus aspect indicates yajna performer; Saturn/Mercury aspect may indicate peculiar traits; Saturn alone aspect indicates feigned asceticism.",
        "rule": "Planets in 2nd house from Karakamsa indicate livelihood sources and wealth-earning patterns per Jaimini Sutras.",
    },
    "karakamsa 3rd": {
        "name": "Karakamsa 3rd House Yoga",
        "description": "The 3rd house from Karakamsa Lagna in Jaimini astrology reveals the soul's courage, communication style, how one translates ideas into action, and approach to conflicts. Per Jaimini Sutras: **Malefic planets (Sun, Mars, Saturn, Rahu, Ketu)**: The native is valorous, brave, courageous, and assertive in pursuing their soul's purpose; strong willpower and initiative. **Benefic planets (Jupiter, Venus, Mercury, Moon)**: The native may be timid, gentle, and non-confrontational; prefers peaceful resolution. **Malefics in both 3rd and 6th**: Indicates a person engaged in agriculture or one who works diligently for their livelihood through physical labor; practical, hardworking nature. The 3rd house from Karakamsa also indicates the soul's relationship with siblings, short journeys undertaken for self-realization, and the communication of spiritual truths. Confidence is built through experience, and this house shows how the soul overcomes fear and develops assertiveness. A well-fortified 3rd house grants the native the courage to pursue their Atmakaraka's agenda despite obstacles.",
        "rule": "Malefics in 3rd from Karakamsa give valor and bravery; benefics give timidity. Malefics in 3rd and 6th indicate agricultural/labor livelihood.",
    },
    "karakamsa 4th": {
        "name": "Karakamsa 4th House Yoga",
        "description": "The 4th house from Karakamsa Lagna in Jaimini astrology reveals the soul's emotional foundation, concept of home (physical and psychological), inner peace, education, and types of residences. Per Jaimini Sutras: **Venus + Moon**: Native owns palatial or large buildings; domestic comfort and luxury. **Exalted planet**: Also produces similar results of grand residences and emotional security. **Rahu + Saturn**: House made of stones; durable but cold environment. **Mars + Ketu**: House made of bricks; practical, strong dwellings. **Jupiter alone**: House made of wood; natural, spiritual environment. **Sun alone**: House made of grass or thatched materials; simple living. **Moon alone (without other planets)**: Union with spouse may occur in a house without proper compound; unconventional living arrangements. **Moon aspected by Venus**: Native becomes a prosperous navigator or successful in water-related businesses. **Moon or Mercury**: May indicate living in a rented house or frequent changes of residence. **Moon, Venus, or Jupiter in 4th or 5th**: Deep devotion (Bhakti), spiritual grace, and inner contentment. This house fundamentally reveals what makes the soul feel secure and at home.",
        "rule": "Planets in 4th from Karakamsa indicate type of residence, emotional security, and vehicle ownership per Jaimini Sutras.",
    },
    "karakamsa 7th": {
        "name": "Karakamsa 7th House Yoga",
        "description": "The 7th house from Karakamsa Lagna in Jaimini astrology reveals the soul's significant partnerships, types of people attracted, and the marriage that most profoundly shapes the native. Per Jaimini Sutras: **Moon + Jupiter**: The spouse is very beautiful, graceful, with refined features and pleasant disposition. **Venus**: Spouse is sensuous, charming, artistic, and brings comfort and luxury; strong romantic inclinations. **Mercury**: Spouse is well-versed in arts, skilled, intelligent, and communicative; good at creative pursuits. **Sun**: Spouse is dedicated to domestic chores, responsible, and focused on family duties; traditional homemaker. **Saturn**: Spouse may be older than the native, very pious and religious, or prone to sickness; relationship involves duty and patience. **Rahu**: May lead to marriage with a widow or someone from unconventional background; unexpected unions. **Mars**: Spouse is energetic, assertive, possibly from a different social background; passionate but potentially argumentative. The 7th from Karakamsa is crucial for understanding the soul's karmic relationship pattern and the partner who serves as a mirror for spiritual growth.",
        "rule": "Planets in 7th from Karakamsa indicate spouse characteristics and marriage destiny per Jaimini Sutras.",
    },
    "karakamsa 9th": {
        "name": "Karakamsa 9th House Yoga",
        "description": "The 9th house from Karakamsa Lagna in Jaimini astrology governs the soul's sense of meaning, faith (Dharma), relationship with gurus and mentors, higher philosophy, and what guides the native when life feels uncertain. Per Jaimini Sutras: **Benefic planet**: Native is truthful, devoted to elders and religious principles; natural sense of belief and purpose; drawn toward learning, travel, and spiritual studies. **Malefic planet**: Though the native may be religious and truthful in childhood, they may deviate from these qualities in old age; faith tested over time. **Saturn influence**: Understanding and wisdom come later in life, but they are more grounded and enduring, earned through experience rather than given easily. **Saturn + Rahu**: Can lead to disobedience and disrespect toward elders; rebellious regarding traditions. **Jupiter + Sun**: Tendency to betray or disappoint elders (paradoxical given Jupiter's nature—may indicate excessive pride in religious knowledge). **Mercury + Moon**: Could lead to imprisonment or confinement; mental restrictions. **Jupiter alone (in some contexts)**: May indicate addiction to sensual pleasures despite religious leanings. **Jupiter strong**: Income through large estates, landed properties, and inheritance from father or guru lineage.",
        "rule": "Planets in 9th from Karakamsa indicate dharmic nature, relationship with gurus, and higher wisdom per Jaimini Sutras.",
    },
    "ak_amk_rajayoga": {
        "name": "AK-AmK Supreme Raja Yoga",
        "description": "The AK-AmK Raja Yoga is the supreme Jaimini Raja Yoga, formed when the Atmakaraka (AK - Soul Significator, planet with highest degree) and Amatyakaraka (AmK - Minister Significator, planet with second-highest degree) are connected through conjunction, mutual aspect, or placement in each other's signs. Per Jaimini Sutras, this combination creates individuals destined for significant positions of authority and influence. **Formation**: (1) AK and AmK conjunct in the same sign; (2) AK and AmK in mutual Jaimini aspect (signs 1/5/9 from each other); (3) AK in AmK's sign or vice versa (sign exchange). **Effects**: The soul's purpose (AK) is directly supported by career and advisory capacity (AmK); native achieves high political, executive, or spiritual authority; success in governance, administration, and leadership; the minister serves the king—career directly fulfills soul's mission. **Strength factors**: Stronger effects when both planets are in Kendra/Trikona from Karakamsa; when occurring in Rashi and Navamsa both; when supported by other Jaimini karakas. This yoga produces kings, prime ministers, CEOs, and spiritual leaders whose profession perfectly aligns with their soul's evolutionary agenda. The greater the degree difference between AK and AmK, the more the native must earn their authority.",
        "rule": "Atmakaraka and Amatyakaraka in conjunction, mutual Jaimini aspect (1/5/9), or sign exchange creates supreme authority.",
    },
    "ak_amk_connection": {
        "name": "AK-AmK Raja Yoga Connection",
        "description": "The connection between Atmakaraka (AK) and Amatyakaraka (AmK) in Jaimini astrology creates one of the most powerful Raja Yogas for worldly success and authority. The Atmakaraka represents the soul's evolutionary purpose and the king of the chart; the Amatyakaraka represents the minister, advisor, and career significations. When these two highest-degree planets connect, the native's professional life directly serves their soul's highest purpose. **Methods of Connection**: (1) Conjunction in same sign—strongest form, career and soul mission are one; (2) Mutual Jaimini aspect (rashi drishti from 1/5/9)—career supports and advises soul purpose; (3) One in 10th from the other—career brings the soul's agenda into public manifestation; (4) Both in Kendra/Trikona from Karakamsa—amplified results. **Effects**: Leadership positions in government, corporations, or spiritual institutions; recognition and fame proportional to planetary strength; ability to influence public policy or collective consciousness; success that feels meaningful and purpose-driven. This yoga is especially powerful when verified in both the Rashi chart and Navamsa chart, and when the AK and AmK are naturally friendly planets.",
        "rule": "Connection between Atmakaraka and Amatyakaraka through conjunction, aspect, or angular placement creates Raja Yoga.",
    },
    # --- Named Yogas ---
    "amala": {
        "name": "Amala Yoga",
        "description": "Amala Yoga ('Pure') is formed when a natural benefic occupies the 10th house from Lager or Moon. It makes the native virtuous, pious, kind-hearted, and honored by the state. They enjoy lasting fame and a spotless reputation.",
        "rule": "Benefic planet (Jupiter, Venus, Mercury) in the 10th house from Moon or Lagna.",
    },
    "chamara": {
        "name": "Chamara Yoga",
        "description": "Chamara Yoga is a Raja Yoga that makes the native grow in prosperity like a waxing moon. They are philosophical, eloquent, and born to rule or lead. Longevity and fame are assured. They possess the fly-whisk (Chamara) of royalty.",
        "rule": "Lagna Lord exalted/own sign in Kendra, aspected by Jupiter.",
    },
    "karakamsa": {
        "name": "Karakamsa Lagna Yoga",
        "description": "Karakamsa Lagna is the Navamsha sign occupied by the Atmakaraka (planet with highest degree). Per Jaimini Sutras, this reveals the soul's deepest nature, spiritual inclinations, and career directions. **Sign-specific results**: **Aries**: Potential for animal troubles (rats); protective of territory; **Taurus**: Quadruped/cattle-related benefits or troubles; agricultural prosperity; **Gemini**: Dual nature, skin issues; intellectual pursuits; **Cancer**: Watery environments; maternal influence; **Leo**: Royal bearing, government positions; potential dangers from large animals; **Virgo**: Writing, communication; skin issues possible; **Libra**: Trade, relationships focus; beauty-related; **Scorpio**: Serpent-related fears; transformative experiences; **Sagittarius**: Philosophy, religious pursuits; fortunate; **Capricorn**: Watery animals; business acumen; **Aquarius**: Building, construction; scientific pursuits; **Pisces**: Moksha-oriented; spiritual liberation. **Additional analysis**: Planets in the Karakamsa reveal deeper soul purposes—benefics give spiritual progress, malefics indicate karmic challenges to overcome. The Karakamsa is essential for understanding the Atman's journey in this incarnation.",
        "rule": "Navamsha sign of Atmakaraka. Sign and planetary placement reveal soul nature and career/spiritual path.",
    },
    "shaurya": {
        "name": "Shaurya Yoga",
        "description": "Shaurya Yoga ('Valor') makes the native exceptionally brave, courageous, and famous. They excel in competitive fields, military, or leadership roles where boldness is required. They are admired by siblings and society.",
        "rule": "Benefic influence on the 3rd house or strong 3rd Lord.",
    },
    "jalaya": {
        "name": "Jaladhi Yoga",
        "description": "Jaladhi Yoga ('Ocean') brings material prosperity, agricultural wealth, and happiness. The native owns lands, cattle, and vehicles. Their home life is peaceful, and they are emotionally stable and generous.",
        "rule": "Benefics in/aspecting 4th house; 4th Lord strong.",
    },
    "chhatra": {
        "name": "Chhatra Yoga",
        "description": "Chhatra Yoga ('Umbrella') provides the native with a protective canopy of fortune. They are responsible, intellectual, and enjoy a comfortable, high-status life. They offer protection to their dependents and family.",
        "rule": "Benefics influencing the 5th house or continuous planetary placement from 7th to 1st.",
    },
    "mitra": {
        "name": "Mitra Yoga",
        "description": "Mitra Yoga ('Friend') signifies that the native is a true friend, reliable, and surrounded by a loyal circle. They are skillful, wealthy, and have a pleasing personality that attracts support from others.",
        "rule": "Planets in friendly signs or specific Nakshatra alignments.",
    },
    "srinatha": {
        "name": "Shrinatha Yoga",
        "description": "Shrinatha Yoga is a powerful Raja Yoga associated with Lord Vishnu. It bestows immense fame, wealth, and spiritual merit. The native achieves a high position, is virtuous, and is favored by the divine.",
        "rule": "7th Lord exalted in 10th and 9th Lord/10th Lord conjunction.",
    },
    "adhi": {
        "name": "Lagna Adhi Yoga",
        "description": "Lagna Adhi Yoga (also Adhi Yoga from Lagna) is a highly auspicious Raja Yoga from BPHS formed when natural benefics (Jupiter, Venus, Mercury—not combust or afflicted) occupy the 6th, 7th, and 8th houses from the Lagna (Ascendant). Per Maharishi Parashara, this is one of the most reliable indicators of success, leadership, and eminence. **Formation**: Jupiter, Venus, and/or Mercury in 6th, 7th, 8th from Lagna. **Full Adhi**: All three houses occupied by benefics—gives full royal results. **Partial Adhi**: Two houses occupied—gives proportional results. **Effects per BPHS and Saravali**: The native becomes a king, minister, or commander; creates a leader and scholar; long-lived and victorious over enemies; high status achieved through intelligence and strategy; polite, trustworthy, and honorable character; affluent with abundant wealth and luxuries; healthy with good longevity; defeats obstacles; famous in society; vehicles and properties at disposal. **Strongest when**: All three benefics participate; benefics in own/exalted signs; no malefic aspects. **Related yoga**: Chandradhi Yoga forms similarly from Moon.",
        "rule": "Benefics (Jupiter, Venus, Mercury) in 6th, 7th, 8th from Lagna. Full/partial Adhi per number of houses occupied.",
    },
    "lagnadhi": {
        "name": "Lagnadhi Yoga",
        "description": "Lagnadhi Yoga ('Adhi from Lagna') is a Raja Yoga formed when benefic planets (Mercury, Jupiter, Venus) occupy the 6th, 7th, and 8th houses from the Ascendant (Lagna), without aspect or conjunction of malefics. **Effects per BPHS**: The native becomes a person of high status, distinct from ordinary men; serves kings or becomes a king/minister; learned, wealthy, and long-lived; victorious over enemies (6th house), happy in marriage (7th house), and resilient (8th house). **Difference from Chandradhi**: Forms from Lagna. **Note**: Distinct from Adhi Yoga (Lunar).",
        "rule": "Benefics (Mercury, Jupiter, Venus) in 6th, 7th, 8th from Lagna.",
    },
    "kahala_parashari": {
        "name": "Kahala Yoga (Parashara)",
        "description": "Kahala Yoga (Parashari type) is a Raja Yoga defined in BPHS (Ch. 36). **Formation**: Lords of the 4th and 9th houses are in mutual Kendra positions, AND the Lord of Lagna is strong. **Effects**: The native is aggressive, daring, and physically powerful; commands an army or large group; wealthy and prosperous; may have a somewhat harsh or forceful nature ('Kahala' = large drum/sound); respected by the state. **Note**: Distinct from Kahala Nabhasa Yoga.",
        "rule": "4th Lord and 9th Lord in mutual Kendras, and Lagna Lord is strong.",
    },
    "shakra": {
        "name": "Shakra Yoga (Sakata)",
        "description": "Shakra Yoga (often known as Sakata Yoga in Nabhasa context, distinct from the Lunar Sakata) is formed when all planets occupy the 1st and 7th houses. **Effects**: See Sakata Yoga (Nabhasa). The native deals with duality, relationships, and fluctuating fortunes.",
        "rule": "All planets in 1st and 7th houses.",
    },
    "asubha": {
        "name": "Asubha Yoga",
        "description": "Asubha Yoga (Inauspicious) forms when malefic planets occupy the Lagna. **Effects**: The native may be prone to sinful acts, desires others' wealth, and faces obstacles. A general indication of challenges arising from self/impulse.",
        "rule": "Malefics in Lagna.",
    },
    "bheri": {
        "name": "Bheri Yoga",
        "description": "Bheri Yoga is a positive yoga formed when (1) All planets occupy the Lagna, 2nd, 7th, and 12th houses; OR (2) Venus/Jupiter are in a Kendra, and 9th Lord is strong. **Effects**: The native is wealthy, long-lived, and family-oriented; religious and happy; earns fame and is of noble disposition.",
        "rule": "Planets in 1/2/7/12 OR Venus/Jupiter in Kendra + Strong 9th Lord.",
    },
    "sarada": {
        "name": "Sarada Yoga",
        "description": "Sarada Yoga forms when (1) 10th Lord is in 5th; (2) Mercury/Jupiter in Kendra; (3) Sun in own sign/exaltation. **Effects**: The native is extremely happy, learned, and favored by royalty; enjoys comforts, family happiness, and is virtuous.",
        "rule": "10th Lord in 5th, Mercury/Jupiter in Kendra, Sun strong.",
    },
    "kusuma": {
        "name": "Kusuma Yoga",
        "description": "Kusuma Yoga forms when Venus is in a Kendra, Moon in a Trikona, and Saturn in the 10th house. **Effects**: The native works for the king/government, is wealthy, honored, and enjoys family happiness. Like a flower (Kusuma), they are prominent in society.",
        "rule": "Venus in Kendra, Moon in Trikona, Saturn in 10th.",
    },
    "siddha_yoga": {
        "name": "Siddha Yoga (Accomplishment)",
        "description": "Siddha Yoga ('Accomplishment/Perfection Yoga') is an auspicious yoga indicating natural abilities, talents, and the capacity to achieve mastery in one's field. It forms through various combinations in classical texts. **Formation options**: (1) Strong 5th Lord with 9th Lord connection; (2) Jupiter aspecting the 5th house lord; (3) Benefics in the 5th house in own or exalted signs; (4) Certain Nakshatra-Tithi combinations in Panchanga. **Effects per classical texts**: The native achieves success and accomplishment in undertakings; possesses natural talents and special abilities; gains mastery through dedicated practice; recognized for achievements and skills; good fortune in creative endeavors; intelligent and quick learner; achievements bring lasting recognition; success in fields requiring expertise and perfection. **Career**: Success in specialized fields, arts, sciences, crafts, or any domain requiring mastery. **Note**: Distinct from Siddhi Nitya Yoga (21st of 27 Nitya Yogas) which relates to Panchanga. Siddha as a concept indicates one who has achieved perfection or supernatural powers through spiritual practice.",
        "rule": "Strong 5th Lord with 9th Lord; Jupiter aspecting 5th Lord; or benefics in 5th in dignity. Indicates natural mastery.",
    },
    "arudha_reputation": {
        "name": "Reputation Yoga (Arudha Lagna)",
        "description": "This yoga from Jaimini astrology assesses reputation and public image through the Arudha Lagna (AL)—the 'image' or 'reflection' of the Lagna as perceived by the world. The AL reveals how society views the native, their status, fame, and public reputation. **Formation for positive reputation**: Benefics in or aspecting the Arudha Lagna; strong AL Lord in good houses; benefics in 2nd and 11th from AL. **Formation for challenged reputation**: Malefics afflicting AL; AL Lord weak or in dusthanas; Rahu/Ketu with AL creating illusions about identity. **Effects of strong AL influence**: The native enjoys good reputation and social standing; respected and recognized in society; public image matches or exceeds actual abilities; success in fields requiring public recognition; fame and honor from authorities and masses. **Caution**: AL represents perception, not reality—a strong AL may give reputation beyond actual achievement, while weak AL may hide true merit. **Key assessment**: The 3rd from AL shows sustenance of reputation; 7th from AL shows challenges to reputation.",
        "rule": "Benefics in/aspecting Arudha Lagna indicate good reputation. AL = Arudha of Lagna. Jaimini concept.",
    },
    "kevala": {
        "name": "Kevala Yoga (Jaimini)",
        "description": "Kevala Yoga is a Jaimini astrology concept related to planets that achieve a special 'alone' or 'isolated' status by lacking Argala (intervention) from other planets. Per Jaimini Sutras, a planet becomes Kevala when it has no Argala from the 2nd, 4th, and 11th houses AND no Virodha Argala (obstruction) to cancel any existing Argala. **Formation**: Planet in a house with no planets in 2nd, 4th, 11th from it; OR any existing Argala is cancelled by Virodha Argala (planets in 12th, 10th, 3rd). **Effects**: A Kevala planet operates independently, without external support or obstruction; the significations of that planet manifest purely without modification; can indicate isolation in the matters of that planet's signification; the dasha of a Kevala planet brings results solely based on that planet's nature and position. **Application**: Used in Jaimini timing to identify planets whose periods bring unmodified results—either very pure manifestation of planetary nature or isolation in related areas.",
        "rule": "Planet without Argala (intervention from 2nd, 4th, 11th) or with cancelled Argala. Jaimini concept for timing.",
    },
    "bahuvidya": {
        "name": "Bahu Vidya Yoga",
        "description": "Bahu Vidya Yoga ('Many Knowledge Yoga') forms through the conjunction or aspect of Mercury and Rahu. Per classical texts, this yoga grants knowledge in multiple disciplines, creating a versatile and brilliantly restless mind. **Formation**: Mercury conjunct Rahu; Mercury aspecting or aspected by Rahu. **Effects**: Expertise in multiple subjects and disciplines; command over various languages; skill in sciences, arts, and unconventional topics; intelligent, quick-witted, and adaptable mind; success in research, occult sciences, technology; communication skills with unusual or foreign elements; potential for innovative or unorthodox approaches. **Challenging aspects**: Restless mind that may struggle to settle; tendency toward nervous energy or anxiety; may face criticism or misunderstanding; potential for misuse of communication if afflicted. **Career**: Success in languages, translation, research, technology, communication, astrology, occult studies, foreign fields. **Strongest when**: Mercury is strong in own sign or exaltation; Rahu is well-placed (not in inimical signs); benefic aspects moderate Rahu's intensity.",
        "rule": "Mercury conjunct or in aspect with Rahu. Also known as multi-discipline knowledge yoga.",
    },
    "pushkala": {
        "name": "Pushkala Yoga",
        "description": "Pushkala Yoga ('Abundant/Prosperous Yoga') is a significant Dhana Yoga from classical texts including BPHS and Horasara (Prithusayas). It grants wealth, fame, eloquence, and a comfortable, luxurious life. **Formation per Horasara**: The lord of Moon's sign (Moon's dispositor) is in a friendly Kendra along with the Lagna Lord, AND that lord aspects the Lagna. **Alternative formation**: Lagna Lord and Moon's dispositor both occupy Kendras in friendly signs; Lagna aspected by a strong (exalted/own sign/friendly) planet. **Note**: Cannot form for Cancer Lagna (Moon would be Lagna Lord). **Effects according to classical texts**: Considerable financial stability and wealth accumulation; fame, recognition, and admiration from influential people; eloquence, persuasive speech, and refined communication; leadership qualities and charismatic personality; respect from governmental authorities; strong physique and good health; reduced obstacles in life; success in various spheres. **Career**: Positions requiring charisma, decision-making, public speaking, leadership, government relations.",
        "rule": "Moon's dispositor + Lagna Lord in friendly Kendras, with Lagna receiving strong planetary aspect. Per Horasara and BPHS.",
    },
    "sreemanta": {
        "name": "Sreemanta Yoga (Tara/Indu Lagna)",
        "description": "Sreemanta Yoga (also Srimanta Yoga) signifies exceptional wealth and high status in Jaimini astrology. It is assessed through special Lagnas—particularly Tara Lagna (Nakshatra Lagna) and Indu Lagna (Dhana/Wealth Lagna). **Formation via Tara Lagna**: Exalted or debilitated planet in Tara Lagna; OR Tara Lagna lord exalted/debilitated; OR waxing Moon in Tara Lagna; OR dasha lord exalted. **Formation via Indu Lagna**: Benefic or exalted planet in Indu Lagna; benefic in own sign in Indu Lagna brings great wealth during its dasha; strong 2nd and 11th houses from Indu Lagna increase wealth. **Alternative formation**: Arudha Lagna in Kendra/Kona from Lagna. **Effects per Jaimini texts**: The native becomes exceptionally wealthy; may attain high government position or administrative authority; prosperity through multiple channels; status recognized by society; success during dashas of planets connected to these special Lagnas. **Calculation**: Indu Lagna uses Kala values of 9th lords from Lagna and Moon; remainder from 12 counted from Moon gives Indu Lagna.",
        "rule": "Exalted/debilitated planet in Tara Lagna; OR strong 2nd/11th from Indu Lagna. Jaimini special Lagna yoga.",
    },
    "akamk_rajayoga": {
        "name": "AK-AmK Raja Yoga (Atmakaraka-Amatyakaraka)",
        "description": "The AK-AmK Raja Yoga is the premier Raja Yoga in Jaimini astrology, formed by the connection between Atmakaraka (AK—planet with highest degree, representing soul) and Amatyakaraka (AmK—second highest degree, representing career/minister). Per Jaimini Sutras, this connection aligns soul purpose with professional path. **Formation**: (1) AK and AmK conjunct in same house (Rashi or Navamsha—strongest); (2) AK and AmK in mutual aspect; (3) AmK in Kendra/Trikona/11th from AK. **Weakened when**: AK and AmK in 6th/8th/12th from each other indicates struggles. **Effects per Jaimini texts**: Propels native into leadership and positions of authority; natural leadership qualities and ability to inspire; elevated success, recognition, and status; close association with government, administration; sharp intellect, wisdom, effective decision-making; influential mentors and professional connections; career aligns with soul's deepest purpose; profound satisfaction from professional achievements. **Strongest during**: Mahadasha of either AK or AmK planet. **Career**: Government, administration, advisory roles, leadership positions, management, politics.",
        "rule": "Atmakaraka (highest degree planet) and Amatyakaraka (2nd highest) conjunct, aspecting, or in favorable houses from each other.",
    },
    "rajalakshana": {
        "name": "Rajalakshana Yoga",
        "description": "Rajalakshana Yoga ('Royal Characteristics Yoga') is a powerful Raja Yoga indicating possession of kingly traits, royal bearing, and the potential for authority. Per classical texts, it forms through specific combinations involving benefics and the Lagna/10th house. **Formation**: Benefics in the 2nd, 4th, and 5th houses from Lagna; OR strong 10th Lord with benefic associations; OR benefics aspecting both Lagna and 10th house simultaneously. **Effects**: The native possesses royal bearing, dignity, and commanding presence; natural leadership abilities recognized from youth; potential for governmental or ruling authority; respect and honor in society; charismatic personality that attracts followers; success in politics, administration, or high corporate positions; noble character and ethical conduct; prosperity through position rather than trade. **Character traits**: Magnanimous, generous, dignified, authoritative yet approachable, regal demeanor. This yoga particularly manifests when the native enters positions of responsibility or public service.",
        "rule": "Benefics in 2nd, 4th, 5th from Lagna; OR strong 10th Lord with benefics. Raja Yoga for royal characteristics.",
    },
    "koteswara": {
        "name": "Koteswara Yoga (Indu Lagna)",
        "description": "Koteswara Yoga is a supreme Dhana (wealth) Yoga from Jaimini astrology, analyzed from the Indu Lagna (Dhana Lagna/Wealth Ascendant). The term 'Koteswara' means 'Lord of Crores' (multimillionaire). **Formation**: Strong benefics, particularly Jupiter and Venus, in Indu Lagna or aspecting it; exalted planets in Indu Lagna; benefics in the 2nd and 11th from Indu Lagna; Indu Lagna lord strong and well-placed. **Indu Lagna calculation**: Based on Kala values of 9th lords from Lagna and Moon (Sun=30, Moon=16, Mars=6, Mercury=8, Jupiter=10, Venus=12, Saturn=1); total divided by 12, remainder counted from Moon. **Effects**: The native achieves wealth measured in crores (tens of millions); significant financial prosperity during dashas of planets in/aspecting Indu Lagna; multiple income sources; capacity to maintain and grow wealth; status as a wealthy person recognized in society; success in business, investments, banking. **Strongest when**: Multiple benefics influence Indu Lagna; Indu Lagna lord in own/exalted sign.",
        "rule": "Strong benefics in or aspecting Indu Lagna. Calculated from 9th lord Kala values. Jaimini wealth yoga.",
    },
    "vimala": {
        "name": "Vimala Yoga (Viparita 12th Lord)",
        "description": "Vimala Yoga is one of the three Viparita Raja Yogas, formed when the 12th house lord (losses, expenses, foreign lands, liberation) is placed in the 6th, 8th, or 12th house—another dusthana. Per Phala Deepika and classical texts, dusthana lords in dusthanas neutralize negativity. **Formation**: 12th Lord in 6th house; 12th Lord in 8th house; 12th Lord in 12th house (own house—best). **Effects according to classical texts**: Minimal financial losses despite potential for them; good expenditure karma—money spent well and returns; protection from imprisonment, exile, or hospitalization; ability to overcome enemies through detachment; spiritual progress and liberation-oriented mindset; gains from foreign lands or distant places; success in meditation, yoga, and spiritual practices; peaceful sleep and freedom from anxiety. **Important BPHS Caveat**: The 12th lord's inherent nature affects results—benefits increase when 12th lord is naturally benefic. **Best Results When**: Strong overall horoscope; benefic aspects from Jupiter/Venus; 12th lord dignified. Part of Viparita Raja Yoga trio with Harsha (6th Lord) and Sarala (8th Lord).",
        "rule": "12th Lord in 6th, 8th, or 12th house. Part of Viparita Raja Yoga trio (Harsha, Sarala, Vimala).",
    },
    "adhi_chandradhi": {
        "name": "Adhi Yoga (Chandradhi)",
        "description": "Adhi Yoga is a highly auspicious Raja Yoga from BPHS formed when natural benefics (Jupiter, Venus, Mercury—not combust or afflicted) occupy the 6th, 7th, and 8th houses from the Moon (Chandradhi) or from the Lagna (Lagna-Adhi). Per Maharishi Parashara, this is one of the most reliable indicators of success and eminence. **Formation from Moon (Chandradhi)**: Jupiter, Venus, and/or Mercury in 6th, 7th, 8th from Moon. **Full Adhi**: All three houses occupied by benefics—gives full results. **Partial Adhi**: Two houses occupied—gives proportional results. **Effects per BPHS and Saravali**: The native becomes a king, minister, or commander; polite, trustworthy, and honorable character; affluent with abundant wealth and luxuries; healthy with good longevity; defeats enemies and obstacles; famous and well-known in society; vehicles, properties, and comforts at disposal; surrounded by servants and supporters. **Strongest when**: All three benefics participate; benefics are strong (own/exalted signs); no malefic aspects. This yoga particularly manifests during the dashas of participating benefic planets.",
        "rule": "Benefics (Jupiter, Venus, Mercury) in 6th, 7th, 8th from Moon. Chandradhi = from Moon; Lagna-Adhi = from Lagna.",
    },
    # --- Jaimini Yogada / Lagna Specific ---
    "taralagna_dhana": {
        "name": "Dhana Yoga (Tara Lagna)",
        "description": "This Dhana Yoga is reckoned from the Tara Lagna (Nakshatra Lagna). It indicates specific sources of wealth and financial stability coming from the direction of the Moon's influence. Benefic associations here promise easy accumulation of assets and liquid wealth.",
        "rule": "Benefics in the 11th from Tara Lagna or favorable associations with the Tara Lagna Lord.",
    },
    "taralagna_nirdhana": {
        "name": "Nirdhana Yoga (Tara Lagna)",
        "description": "A poverty (Nirdhana) combination reckoned from Tara Lagna. When the Tara Lagna or its lord is afflicted by enemies or depleted planets, it indicates financial drains, loss of assets, or difficulty in retaining wealth despite earnings.",
        "rule": "Tara Lagna occupied by inimical planets or its lord in Debilitation/Enemy sign.",
    },
    "divyalagna_raja": {
        "name": "Raja Yoga (Divya Lagna)",
        "description": "Divya Lagna ('Divine Ascendant') is a special calculation used to assess high-level power. A Raja Yoga formed in relation to this point indicates politically or spiritually significant leadership, often 'divinely ordained' or coming with great suddenness.",
        "rule": "Divya Lagna Lord exalted or associated with Yogada planets.",
    },
    "horalagna_raja": {
        "name": "Raja Yoga (Hora Lagna)",
        "description": "Hora Lagna is the seat of financial power and longevity. Raja Yogas occurring from the Hora Lagna grant immense material status, administrative capability, and the power to sustain large organizations or governments.",
        "rule": "Benefics or Yogadas aspecting the Hora Lagna.",
    },
    "karakamsa_landlord": {
        "name": "Karakamsa-Guru Krishi Yoga",
        "description": "This yoga is derived from Jaimini Sutras (1.2.67: 'Same gurow viseshena'). When Jupiter (Guru) occupies the 9th house ('Same') from the Karakamsa Lagna, it creates a powerful yoga for success in agriculture and land ownership. The native becomes a distinguished landlord, possessing vast tracts of land or managing substantial agricultural resources. It signifies prosperity derived directly from the earth and a righteous, expanding influence in their domain.",
        "rule": "Jupiter in the 9th house from Karakamsa.",
    },
    "karakamsa_agriculture": {
        "name": "Karakamsa Agriculture Yoga",
        "description": "Karakamsa Agriculture Yoga is formed when malefics occupy the 3rd and 6th houses from the Karakamsa or Atmakaraka. While typically these positions give valor (Senadhipa), in the context of livelihood, Jaimini Sutras indicate success in agriculture, farming, or physically demanding professions involving the earth. The native works hard and reaps the rewards of the soil.",
        "rule": "Malefics in 3rd and 6th from Karakamsa/Atmakaraka.",
    },
    "karakamsa_4th": {
        "name": "Karakamsa Vahan Yoga",
        "description": "Planetary influence on the 4th house from Karakamsa determines the native's residence and vehicles. Moon and Venus here promise palatial mansions; exalted planets give high-rise buildings. It defines the quality of one's physical comfort and home.",
        "rule": "Planets in the 4th house from Karakamsa.",
    },
    "karakamsa_9th": {
        "name": "Karakamsa Dharma Yoga",
        "description": "The 9th house from Karakamsa dictates one's spiritual path and Dharma. Benefics here make the native truthful, devoted to Gurus, and righteous. Malefics may indicate an ungrateful nature or a difficult spiritual journey regardless of material success.",
        "rule": "Planets in the 9th house from Karakamsa.",
    },
    "amatya": {
        "name": "Amatya Yoga",
        "description": "Amatya Yoga involves the Amatyakaraka (Career Significator). It raises the native to the level of a minister or high advisor. The person becomes a key decision-maker, valued for their intellect and administrative skills.",
        "rule": "Amatyakaraka strong in Kendra/Trikona or associated with Atmakaraka.",
    },
    "senadhipa": {
        "name": "Senadhipa Yoga",
        "description": "Senadhipa Yoga creates a 'Commander of Forces'. Formed by malefics in the 3rd and 6th houses (Upachayas) from the Lagna or 7th Lord, it gives the grit, tactical mind, and physical valor required to lead armies or large teams.",
        "rule": "Malefics in 3rd or 6th from Ascendant or 7th Lord.",
    },
    "manipravala": {
        "name": "Manipravala Raja Yoga",
        "description": "Manipravala ('Gem & Coral') is a rare Jaimini Raja Yoga described by Raghava Bhatta. It is formed when benefics and malefics take specific positions (like 2nd, 3rd, 4th from AK). It bestows royal status, diverse talents, and the ability to unite different factions.",
        "rule": "Benefics and Malefics in specific sequence (2, 3, 4, etc.) from Atmakaraka or Lagna.",
    },
    "matsya": {
        "name": "Matsya Yoga",
        "description": "Matsya Yoga ('Fish') makes the native kind, powerful, and an ocean of love. They occupy a unique position in society, often related to astrology, occult, or spiritual counseling. They navigate life's waters with intuition.",
        "rule": "Benefics in Lagna/9th, Malefics in 4th/8th, mixed planets in 5th.",
    },
    "koorma": {
        "name": "Koorma Yoga (Tortoise)",
        "description": "Koorma Yoga ('Tortoise Yoga') is a powerful Akriti Nabhasa Yoga from BPHS, named after Lord Vishnu's Kurma avatar. It forms when benefic planets occupy the 5th, 6th, and 7th houses in their own signs or exaltation signs. Like the tortoise that carries the world on its back and withdraws when threatened, the native possesses steady stability. **Effects**: The native is righteous, devout, and virtuous in conduct; enjoys happy domestic life and family harmony; steadfast, reliable, and rises slowly but permanently to prominence; famous and respected, often becoming a leader; long-lived with good health; patient and persistent in achieving goals; protected through times of difficulty like a tortoise in its shell. **Career**: Success in fields requiring patience, stability, and reliability—law, government, real estate, education. **Spiritual significance**: Represents the stability that allows spiritual progress; the ability to withdraw inward for self-reflection.",
        "rule": "Benefic planets in 5th, 6th, and 7th houses in own signs or exaltation. Akriti Nabhasa Yoga.",
    },
    "vishnu": {
        "name": "Vishnu Yoga",
        "description": "Vishnu Yoga is a highly auspicious yoga named after Lord Vishnu the Preserver. It forms when the 9th Lord is exalted and the 10th Lord conjoins benefics or is in angles. **Effects**: The native is blessed with divine protection and preservation of fortune; success in maintaining and growing inherited or acquired wealth; virtuous conduct and righteous nature; long-lasting achievements that endure across generations; recognition and fame in society; leadership through preservation and maintenance rather than destruction; harmony in relationships and business partnerships; spiritual inclination toward devotion (bhakti marga). **Career**: Success in banking, preservation of heritage, museum work, restoration, long-term investments, religious institutions. **Personality**: Protective, nurturing, sustaining, and devoted. This yoga particularly benefits those who inherit positions or wealth and must maintain them.",
        "rule": "9th Lord exalted with 10th Lord conjoined with benefics or in Kendras.",
    },
    "chatussagara": {
        "name": "Chatussagara Yoga",
        "description": "Chatussagara Yoga ('Four Oceans Yoga') is a rare and powerful Raja Yoga from BPHS. It forms when all four Kendras (1st, 4th, 7th, 10th houses) are occupied by planets. Per Maharishi Parashara, this yoga makes the native equivalent to a king ruling earth surrounded by four oceans. **Effects**: The native achieves king-like status and authority; commands respect and recognition from all directions; prosperous with abundant wealth from multiple sources; famous across wide geographical areas; powerful personality that influences many; success in politics, administration, or large-scale business; long-lived and healthy; numerous servants and attendants; vehicles and conveyances at their disposal. **Formation strength**: Stronger when benefics occupy the Kendras; malefics in Kendras may bring authority but with challenges. This is one of the most powerful Raja Yogas for achieving prominence and power.",
        "rule": "All four Kendras (1st, 4th, 7th, 10th houses) occupied by planets.",
    },
    "yogada": {
        "name": "Yogada",
        "description": "Yogada is a pivotal concept in Jaimini astrology referring to a planet that simultaneously creates a relationship between the Lagna, Hora Lagna, and Ghatika Lagna through association or aspect. The Yogada planet becomes the primary significator for both wealth (Hora Lagna) and power/authority (Ghatika Lagna). **Effects**: The native achieves remarkable success, wealth, and authority; the dasha of the Yogada planet brings peak achievements; recognition in both material and positional spheres; comprehensive success rather than specialized; ability to combine resources and authority effectively. **Finding Yogada**: The planet that aspects or associates with all three special lagnas—Lagna (self), Hora Lagna (wealth), and Ghatika Lagna (power)—becomes the Yogada. If no single planet qualifies, the strongest benefic influencing these lagnas approximates Yogada effects. This concept is central to timing success in Jaimini astrology.",
        "rule": "Planet that associates with/aspects Lagna, Hora Lagna, and Ghatika Lagna simultaneously.",
    },
    "gulika": {
        "name": "Gulika Dosha",
        "description": "Gulika (also called Mandi) is the most malefic of the Upagrahas (shadow sub-planets) in Vedic astrology. It represents the accumulated negative karma and poison (vish) that comes from past actions. Gulika's position indicates areas of life where chronic difficulties, delays, and karmic debts manifest. **Effects by house position**: **1st house**: Health issues, self-sabotaging tendencies; **4th house**: Difficulties with mother, property, peace of mind; **7th house**: Delayed or troubled marriage; **8th house**: Hidden enemies, sudden setbacks; **10th house**: Career obstacles, reputation troubles; **12th house**: Hidden expenses, imprisonment, exile. **Remedies**: Worship of Lord Shiva (Gulika is Saturn's son); recitation of Maha Mrityunjaya Mantra; fasting on Saturdays; charitable activities especially feeding the poor. Understanding Gulika's placement helps identify and remediate karmic weak points.",
        "rule": "Calculated from Saturn's position relative to sunrise. Malefic effects intensified when with or aspecting benefics.",
    },
    "kalanidhi": {
        "name": "Kalanidhi Yoga",
        "description": "Kalanidhi Yoga ('Treasure of Arts') is a highly auspicious yoga for artistic and intellectual achievements from BPHS. It forms when Jupiter occupies the 2nd or 5th house and is associated with or aspected by Mercury and Venus. **Effects**: The native becomes a treasure trove of knowledge and artistic abilities; mastery in multiple arts—music, poetry, dance, painting, sculpture; scholarly achievements and intellectual recognition; eloquent speech and persuasive communication; wealth through artistic or educational pursuits; respected by scholars and artists; likely to receive awards and honors; happy family life with cultured children; long life with good health. **Career**: Success in fine arts, music, education, literature, publishing, cultural institutions. **Personality**: Refined, cultured, artistic, and knowledgeable. This yoga particularly manifests during Jupiter, Mercury, and Venus dashas.",
        "rule": "Jupiter in 2nd or 5th house, associated with or aspected by Mercury and Venus.",
    },
    "sanyasa": {
        "name": "Sanyasa / Pravrajya Yoga",
        "description": "Sanyasa Yoga (also called Pravrajya Yoga - 'Yoga of Renunciation') indicates a strong inclination toward spiritual life, asceticism, and potential renunciation of worldly life. Multiple formations exist per BPHS and other classical texts. **Formations**: (1) Four or more planets in a single house; (2) Saturn in 9th aspecting the 10th Lord; (3) Moon with Saturn in a movable sign; (4) 10th Lord powerfully aspected by Saturn. **Effects**: Strong spiritual inclinations from early life; potential for formal renunciation and monastic life; detachment from material pursuits; philosophy becomes central to life; may leave family to pursue spiritual path; respected as a spiritual teacher or guide; contentment despite lack of material wealth. **Modern interpretation**: May manifest as strong spiritual life within householder framework rather than formal sanyasa. The yoga indicates the soul's evolution toward spiritual liberation rather than material accumulation.",
        "rule": "4+ planets in one house; Saturn in 9th aspecting 10th Lord; Moon-Saturn in movable sign; or strong Saturn aspect on 10th Lord.",
    },
    "vanchana": {
        "name": "Vanchana Chora Bheethi Yoga",
        "description": "Vanchana Chora Bheethi Yoga is an inauspicious Arishta yoga indicating potential for deception, theft, and fear. It forms through various combinations involving the 6th, 8th, and 12th lords, particularly when connected with the Moon or Lagna. **Formations**: (1) Moon in 6th/8th/12th with malefic aspect; (2) Lord of 7th in 6th, 8th, or 12th; (3) Malefics in 2nd or 4th from Moon without benefic aspect. **Effects**: Susceptibility to being cheated or deceived; fear of thieves and property loss; anxiety and mental unrest regarding security; need for extra caution in financial dealings; potential for betrayal by trusted individuals; fear of hidden enemies. **Remedies**: Strengthen the Moon through Pearl gemstone; worship of protective deities; recitation of Durga or Hanuman mantras; being extra vigilant in partnerships and financial matters. This yoga's effects are moderated when benefics aspect the combination.",
        "rule": "Moon in dusthana with malefic aspect; or 7th Lord in 6th/8th/12th; or malefics near Moon without benefic relief.",
    },
    "subhargala": {
        "name": "Subhargala Yoga (Benefic Intervention)",
        "description": "Subhargala represents benefic Argala (planetary intervention) in Jaimini astrology. Argala is the influence that planets exert on houses from specific positions. Subhargala forms when benefic planets occupy the 2nd, 4th, and 11th houses from a significator, providing supportive intervention. **Effects**: The native receives support and resources from benefic sources; wealth flows in from the 2nd and 11th positions; happiness and comfort from the 4th position; overall life stability through positive interventions; protection from difficulties through benefic support; success amplified by helpful planetary positions. **Types by position**: 2nd house Argala brings resources and family support; 4th house Argala brings comfort and property; 11th house Argala brings gains and elder sibling support. This concept is essential for understanding Jaimini timing and prediction.",
        "rule": "Benefic planets in 2nd, 4th, and/or 11th from a significator house or planet. Jaimini Argala concept.",
    },
    "parivartana": {
        "name": "Parivartana Yoga (Mutual Exchange)",
        "description": "Parivartana Yoga ('Exchange Yoga') forms when two planets occupy each other's signs, creating a powerful mutual reception. This exchange creates a strong bond between the houses ruled by both planets, blending their significations together. **Types**: **Maha Yoga (Great Exchange)**: Exchange between lords of 1st, 2nd, 4th, 5th, 7th, 9th, 10th, 11th—highly benefic; **Khala Yoga (Wicked Exchange)**: One planet is lord of 3rd, 6th, or 12th—mixed results; **Dainya Yoga (Poverty Exchange)**: Both planets rule dusthanas (3/6/8/12)—challenging but can transform. **Effects**: Significations of both houses become intertwined; events related to one house trigger events in the other; strong dasha periods when either planet rules; potential for remarkable success (Maha) or challenges to overcome (Dainya). **Example**: If 1st and 9th lords exchange, the native's identity becomes tied to fortune, father, and philosophy.",
        "rule": "Two planets occupying each other's signs. Effects depend on houses involved (Maha, Khala, or Dainya types).",
    },
    "upapada_happy": {
        "name": "Upapada Happiness Yoga",
        "description": "The Upapada Lagna (UL) is a vital Jaimini concept for analyzing marriage and spouse characteristics. It is calculated as the Arudha (image) of the 12th house and specifically signifies the spouse and quality of married life. **Benefic influences**: Venus, Jupiter, Mercury, or Moon in UL or aspecting it indicate a happy, stable marriage with a noble, compatible spouse; domestic harmony and mutual respect; lasting relationship with minimal conflicts. **Malefic influences**: Saturn, Mars, Rahu, Ketu in UL may indicate delayed marriage, spouse with health issues, or relationship challenges requiring patience. **Assessment**: The sign and planets in the UL describe spouse characteristics; the 2nd from UL indicates family income and marriage stability; the 7th from UL shows challenges to the marriage. This is one of the most reliable Jaimini techniques for marriage prediction.",
        "rule": "Benefics in or aspecting Upapada Lagna indicate happy marriage. UL = Arudha of 12th house.",
    },
    "brahma": {
        "name": "Brahma Yoga (Trimurti)",
        "description": "Brahma Yoga is one of the three Trimurti Yogas from BPHS, named after Lord Brahma the Creator. It is formed when an auspicious planet (benefic) occupies the 4th, 10th, and 11th houses from the lord of the Ascendant. Per classical texts, this yoga represents the creative, wisdom-bestowing energy of Brahma. **Effects**: The native possesses purity in deeds and thoughts; great wisdom and learning; exceptional longevity and good health; high social position attained through work and merit; respect from scholars, priests, and intellectuals; a life dedicated to higher knowledge and spiritual truth; fame in educational, creative, or spiritual fields. **Career**: Success in teaching, writing, philosophy, creative arts, or any field requiring wisdom and creative power. **Personality**: Pure-hearted, wise, virtuous, ambitious, respected, and creative. This yoga is particularly powerful when combined with Hari and Hara yogas to form the complete Harihara Brahma Yoga, bestowing Trimurti-level blessings.",
        "rule": "Benefic planets occupy the 4th, 10th, and 11th houses from the Lagna Lord. Part of Trimurti Yogas.",
    },
    "shiva": {
        "name": "Shiva Yoga (Trimurti/Hara Yoga)",
        "description": "Shiva Yoga (also called Hara Yoga) is one of the three Trimurti Yogas from BPHS, named after Lord Shiva the Transformer. It is formed when an auspicious planet is placed in the 4th, 8th, and 9th houses from the lord of the 7th house. Per classical texts, this yoga represents the transformative, energizing power of Shiva. **Effects**: The native possesses exceptional energy and strength to achieve goals; courage and bravery in all undertakings; success in battles, competitions, and litigation; victory over enemies and obstacles; high position in government or military; commanding presence and leadership abilities; spiritual insight and transformative wisdom; potential for spiritual awakening through life challenges. **Career**: Success in military, police, competitive sports, politics, litigation, or any field requiring courage and transformation. **Note**: Distinct from Shiva Nitya Yoga (20th of 27 Nitya Yogas). Part of Trimurti when combined with Hari and Brahma yogas.",
        "rule": "Benefic planets in 4th, 8th, and 9th houses from the 7th Lord. Part of Trimurti Yogas. Also called Hara Yoga.",
    },
    "hara": {
        "name": "Hara Yoga (Shiva Trimurti)",
        "description": "Hara Yoga is another name for the Shiva component of Trimurti Yogas in BPHS. Named after Lord Shiva in his Hara (Destroyer of Ignorance) aspect, it forms when benefic planets occupy the 4th, 8th, and 9th houses from the 7th house lord. **Effects**: Energy and strength to achieve ambitious goals; exceptional courage and bravery; success in competitive endeavors, battles, and litigation; victory over adversaries; transformation through challenges; deep spiritual insight gained through difficulty; commanding presence and natural authority; high position in government, military, or competitive fields. This yoga emphasizes Shiva's role as the destroyer of illusion and ego, leading to spiritual awakening. When combined with Hari and Brahma yogas, it completes the Harihara Brahma Yoga for Trimurti-level blessings of creation, preservation, and transformation.",
        "rule": "Benefic planets in 4th, 8th, and 9th houses from the 7th Lord. Alternate name for Shiva component of Trimurti.",
    },
    "hari": {
        "name": "Hari Yoga (Vishnu Trimurti)",
        "description": "Hari Yoga is one of the three Trimurti Yogas from BPHS, named after Lord Vishnu (Hari) the Preserver. It is formed when auspicious planets are located in the 2nd, 8th, and 12th houses from the lord of the 2nd house. Per classical texts, this yoga represents the preserving, sustaining energy of Vishnu. **Effects**: Honor and respect in society; significant wealth accumulation and preservation; protection of family and heritage; sustained prosperity over generations; virtuous conduct and righteousness; academic excellence and intellectual prowess; financial stability and security; harmonious relationships and social standing. **Career**: Success in banking, finance, wealth preservation, heritage industries, or any field requiring sustenance and protection. **Personality**: Dignified, wealthy, honored, virtuous, and protective. When combined with Brahma and Shiva yogas, forms the complete Harihara Brahma Yoga representing the full cycle of creation, preservation, and transformation.",
        "rule": "Benefic planets in 2nd, 8th, and 12th houses from the 2nd Lord. Part of Trimurti Yogas.",
    },
    "harihara": {
        "name": "Harihara Brahma Yoga",
        "description": "Harihara Brahma Yoga is the complete Trimurti Raja Yoga from BPHS, combining the energies of all three cosmic principles: Brahma (Creation), Vishnu/Hari (Preservation), and Shiva/Hara (Transformation). It forms when benefics occupy positions forming all three component yogas simultaneously, or through alternate formations: benefics in 8th/12th from 2nd Lord; OR Jupiter/Moon/Mercury in 4th/9th/8th from 7th Lord. **Effects**: Exceptional wisdom, learning, and scholarship; truthful, eminent, and influential personality; persuasive speech and oratory abilities; desire and ability to do good for the world; establishment of lasting institutions or legacies; mastery in debates and intellectual discourse; complete life balance between creation, preservation, and transformation; spiritual evolution across all three gunas. This is considered one of the most powerful and complete yogas, granting comprehensive blessings from all aspects of the divine trinity.",
        "rule": "Complete Trimurti formation: Benefics in positions for Hari, Hara, and Brahma. Alternate: Benefics in 8th/12th from 2nd Lord; Jupiter/Moon/Mercury in 4th/9th/8th from 7th Lord.",
    },
    "parvata": {
        "name": "Parvata Yoga",
        "description": "Parvata Yoga ('Mountain Yoga') is a powerful Raja Yoga from BPHS signifying stability, strength, and elevation like a mountain. **Formation**: (1) Benefic planets (Jupiter, Venus, Mercury, Moon) in Kendras (1st, 4th, 7th, 10th) from Lagna, AND 6th and 8th houses either vacant or occupied only by benefics; OR (2) Lords of Lagna and 12th house in mutual Kendras, aspected by benefics. **Effects**: The native is wealthy through righteous means; eloquent and persuasive speaker; charitable and generous disposition; learned in scriptures and philosophical matters; fond of mirth and celebrations; famous and splendorous personality; strong intellect and good decision-making; natural leadership abilities; often becomes leader of a city or community; prominent life with intellectual pursuits and material comforts. **Challenges**: While it brings challenges, it also provides opportunities leading to creativity, intelligence, and charm. The 'mountain' symbolizes immovable stability and commanding presence.",
        "rule": "Benefics in Kendras with 6th/8th vacant or benefic-occupied; OR Lagna Lord and 12th Lord in mutual Kendras aspected by benefics.",
    },
    "shankha": {
        "name": "Shankha Yoga",
        "description": "Shankha Yoga ('Conch Shell Yoga') is a highly auspicious Dhana Yoga from BPHS, named after the sacred conch shell of Lord Vishnu. **Formation**: (1) Lagna Lord strong, AND Lords of 5th and 6th houses in mutual Kendras; OR (2) Lords of Lagna and 10th house in movable signs (Chara Rashi), AND 9th Lord strong; OR (3) Lords of a Kendra and Trikona together in an auspicious house. **Effects**: The native is learned in multiple disciplines; kind-hearted and virtuous nature; blessed with a loving spouse and good children; possesses land, property, and real estate; enjoys prosperity and longevity (up to 80+ years); well-versed in scientific knowledge and scriptures; moral soundness and strong discipline; righteous and humanitarian inclinations; success in both professional and personal spheres. **Spiritual significance**: The conch shell represents the primordial sound Om, indicating wisdom gained through endurance and the questioning mind that leads to truth.",
        "rule": "Lagna Lord strong with 5th/6th Lords in mutual Kendras; OR Lagna/10th Lords in movable signs with strong 9th Lord.",
    },
    "kalpadruma": {
        "name": "Kalpadruma Yoga (Parijata Yoga)",
        "description": "Kalpadruma Yoga (also called Parijata Yoga) is one of the rarest and most powerful Raja Yogas in Vedic astrology, named after the Kalpavriksha—the celestial wish-fulfilling tree. Sage Parashara describes this in BPHS. **Formation**: The Lagna Lord, its dispositor, the dispositor of that dispositor, AND the Navamsa dispositor of the last planet—ALL must be placed in Kendras (1st, 4th, 7th, 10th) or Trikonas (1st, 5th, 9th), or in their signs of exaltation. **Effects**: Like the wish-fulfilling tree, this yoga fulfills all desires; endowed with all kinds of wealth and treasures; may become a king, ruler, or powerful figure; piety, strength, mercy, and noble character; positive thinking and strong mental capabilities; success in marriage and partnerships; authority, dignity, and abundant resources; ability to contribute positively to society and leave lasting legacy. **Rare yoga**: The chain of dispositors must all be strong, making this formation exceptionally rare and powerful when present.",
        "rule": "Lagna Lord's chain of dispositors (3-4 levels including Navamsa) ALL in Kendras/Trikonas or exalted. Very rare.",
    },
    # --- Solar/Lunar/Nitya (Preserved/Enhanced) ---
    "ubhayachari": {
        "name": "Ubhayachari Yoga (Solar)",
        "description": "Ubhayachari Yoga is a powerful solar (Surya) yoga from BPHS formed when planets (excluding Moon, Rahu, Ketu) occupy BOTH the 2nd AND 12th houses from the Sun simultaneously. This combines the effects of Vesi and Vosi yogas, flanking the Sun with planetary support. **Per Maharishi Parashara**: The native will be like a king or equal to a king and happy. **Formation types**: **Shubhobhayachari** (benefic Ubhayachari)—benefics in both positions—the native is long-lived, fearless, healthy, without enemies, wealthy, and respected; **Papobhayachari** (malefic Ubhayachari)—malefics in both positions—can lead to mental suffering, misery, reduced wealth, and challenges. **General Effects**: Power, position, and prosperity; courage and resourcefulness; excellent oratory and communication skills; balanced personality with support from multiple directions; strong physique and confident bearing; liked by all and enjoying kingly comforts. **Strongest when**: Benefic planets participate; planets are strong in dignity; no malefic aspects on the combination.",
        "rule": "Planets (excluding Moon, Rahu, Ketu) in both 2nd and 12th houses from Sun. Combines Vesi and Vosi effects.",
    },
    "vesi": {
        "name": "Vesi Yoga (Solar)",
        "description": "Vesi Yoga is a solar (Surya) yoga from BPHS formed when any planet (excluding Moon, Rahu, Ketu) occupies the 2nd house from the Sun. Per Maharishi Parashara, the native is even-sighted, truthful, and long-bodied; generally happy but may not accumulate significant wealth. **Effects vary by forming planet**: **Mars**: Logical thinking, firm convictions, clarity of purpose, willpower, leadership in action; **Mercury**: Practical outlook, communicative, friendly, humorous, good business sense; **Jupiter**: Contentment, good fortune, immense knowledge, ability to accumulate money, wisdom; **Venus**: Fame, pleasant movements and appearance, artistic abilities, though potential obstacles; **Saturn**: Reserved nature, detachment, skill in business, potential for wealth but may use questionable means. **General Effects**: Success and fame, financial prosperity potential, enhanced communication skills, strong analytical abilities, leadership qualities, honesty and integrity, positive approach to life, wisdom and happiness. **Strongest when**: Benefic planet forms the yoga; planet is strong in own/exalted sign; no malefic aspects.",
        "rule": "Any planet (excluding Moon, Rahu, Ketu) in 2nd house from Sun. Effects depend on specific planet. Solar yoga from BPHS.",
    },
    "vosi": {
        "name": "Vosi Yoga (Vashi - Solar)",
        "description": "Vosi Yoga (also called Vashi Yoga) is a solar (Surya) yoga from BPHS formed when any planet (excluding Moon, Rahu, Ketu) occupies the 12th house from the Sun. Per Maharishi Parashara, the native will be skillful, charitable, famous, and strong. **Effects vary by forming planet**: **Venus**: Virtuous, spontaneous, diplomatic, charming, caring, respectful, gracious personality leading to better relationships and creativity; **Jupiter**: Strong, intelligent, wise, religious, dedicated to traditions and work, learned; **Mercury**: Obedient, beautiful, melodious voice, though may become overconfident; **Mars**: Philanthropic, hardworking, daring, courageous, though prone to impulsiveness and injuries; **Saturn**: Discipline, authority, potential delays but eventual success through perseverance. **General Effects**: Personal growth and confidence; harmonious relationships; leadership qualities; financial stability; wisdom and good communication; philanthropic nature; good memory; strong physique; spiritual inclination. **Strongest when**: Benefic planet (especially Jupiter/Venus) forms the yoga; planet in good dignity.",
        "rule": "Any planet (excluding Moon, Rahu, Ketu) in 12th house from Sun. Vashi = alternate name. Solar yoga from BPHS.",
    },
    "vasumatiya": {
        "name": "Vasumathi Yoga (Trayeeshwari)",
        "description": "Vasumathi Yoga (also called Vasumati Yoga or Trayeeshwari Yoga) is a highly auspicious Dhana (wealth) Yoga from classical texts. It forms when benefic planets (Jupiter, Venus, Mercury, waxing Moon) occupy the Upachaya houses (3rd, 6th, 10th, 11th) from the Lagna or Moon. **Formation**: Benefics in 3rd, 6th, 10th, and/or 11th houses from Lagna; OR benefics in 3rd, 6th, 10th, 11th from Moon. Multiple benefics in these houses make the yoga stronger. **Upachaya significance**: These are houses of growth—planets here improve results over time. **Effects per classical texts**: Immense wealth and financial stability; comfortable, luxurious lifestyle; long-term wealth maintenance and accumulation; excellent organizational and resource management abilities; success in budgeting, investing, and financial planning; career success with steady income flow; general sense of abundance and domestic comfort; prosperity increasing with age. **House-specific effects**: 3rd house gives courage and self-effort for wealth; 6th gives overcoming obstacles; 10th gives career success; 11th gives fulfillment of desires and gains. **Strongest when**: Multiple strong benefics in Upachayas without malefic affliction.",
        "rule": "Benefics (Jupiter, Venus, Mercury, waxing Moon) in Upachaya houses (3rd, 6th, 10th, 11th) from Lagna or Moon.",
    },
    "sunapha": {
        "name": "Sunapha Yoga",
        "description": "Sunapha Yoga is one of the four primary lunar (Chandra) yogas from BPHS. It forms when any planet (excluding Sun) occupies the 2nd house from the Moon. This yoga indicates self-made wealth, intelligence, fame, and equal status to rulers. **Effects by planet**: **Mars**: Wealthy, brave, cruel, military leader; **Mercury**: Skilled poet, writer, learned in arts and sciences; **Jupiter**: Powerful, virtuous, wealthy through wisdom, honorable position; **Venus**: Prosperous, access to luxury vehicles, blessed in relationships; **Saturn**: Skilled worker, leader of communities or organizations. The native acquires fame through personal efforts rather than inheritance. They are intelligent, self-reliant, and enjoy comfortable circumstances. This yoga bestows particularly strong effects when formed by benefic planets (Jupiter, Venus, Mercury) in strength.",
        "rule": "Any planet (excluding Sun) in the 2nd house from Moon. Effects vary by the specific planet involved.",
    },
    "anapha": {
        "name": "Anapha Yoga",
        "description": "Anapha Yoga is one of the four primary lunar (Chandra) yogas from BPHS. It forms when any planet (excluding Sun) occupies the 12th house from the Moon. This yoga grants health, politeness, good reputation, and sensory pleasures with peace of mind. **Effects by planet**: **Mars**: Self-reliant, chief/leader, proud nature; **Mercury**: Skilled in arts, eloquent, enjoys dressing well; **Jupiter**: Control over passions, learned, respected by others; **Venus**: Enjoyment of luxury, love of arts and beauty; **Saturn**: Authority based on hereditary right or community position. The 12th placement gives qualities of expenditure on good causes, spiritual inclinations, and comfort in seclusion. Combined with Sunapha for Durudhara, effects are amplified. This yoga particularly benefits from benefic planetary involvement.",
        "rule": "Any planet (excluding Sun) in the 12th house from Moon. Effects vary by the specific planet involved.",
    },
    "durdhara": {
        "name": "Durudhara Yoga",
        "description": "Durudhara Yoga (also spelled Durdhara) is the most powerful of the four primary lunar (Chandra) yogas from BPHS. It forms when planets (excluding Sun) occupy BOTH the 2nd AND 12th houses from the Moon, combining Sunapha and Anapha. **Effects**: The native enjoys abundance of all kinds—wealth, vehicles, properties, comforts; charitable and generous disposition; loyal servants, attendants, and supporters; fame and good reputation; success in multiple domains simultaneously. The combination of 2nd (acquisition) and 12th (expenditure) houses from Moon creates a balanced flow of resources—wealth comes in and is wisely distributed. This is considerably more powerful than either Sunapha or Anapha alone, as the Moon receives support from both sides.",
        "rule": "Planets (excluding Sun) in both 2nd and 12th houses from Moon. Combines Sunapha and Anapha effects.",
    },
    "kemadruma": {
        "name": "Kemadruma Yoga",
        "description": "Kemadruma Yoga is an inauspicious lunar yoga from BPHS formed when NO planets occupy the 2nd or 12th houses from the Moon (Sun excluded from consideration). Per classical texts, this yoga indicates poverty, struggle, and lack of support—the Moon stands alone without planetary companionship. **Effects**: Financial difficulties and poverty; lack of education or learning despite intelligence; separated from family or lacking support; mental distress and emotional isolation; struggles despite inherent capabilities. **IMPORTANT Cancellations (Kemadruma Bhanga)**: The yoga is cancelled and loses malefic effects if: (1) Any planet is in Kendra from Lagna or Moon; (2) Moon is in Kendra with benefic aspect; (3) Full Moon in benefic sign with aspect; (4) Moon conjunct benefic; (5) Strong Moon in Navamsha. When cancelled, the native rises from humble beginnings to prominence. Many successful people have cancelled Kemadruma, achieving greatness through perseverance.",
        "rule": "No planets (excluding Sun) in 2nd or 12th from Moon. Often cancelled by planets in Kendras.",
    },
    "gajakesari": {
        "name": "Gajakesari Yoga",
        "description": "Gajakesari Yoga ('Elephant-Lion Yoga') is one of the most celebrated and auspicious yogas in Vedic astrology, formed when Jupiter and Moon are in mutual Kendras (1st, 4th, 7th, or 10th houses from each other), or when they conjoin. Named for the qualities of an elephant (Gaja - wisdom, memory) and lion (Kesari - courage, royalty), this yoga combines Jupiter's wisdom with Moon's mental stability. **Effects**: The native is virtuous, intelligent, and full of noble qualities; wealthy and accumulates significant resources; famous and enjoys lasting good reputation; long-lived with stable health; protection from enemies and obstacles; stable mind, emotional intelligence, and good memory; natural leadership abilities and royal bearing; blessed with education, learning, and wisdom. **Strongest formation**: Jupiter in Kendra from Moon while both are in benefic signs, not combust, and in good dignity. This yoga is commonly found but its full effects manifest only when both planets are strong.",
        "rule": "Jupiter in Kendra (1st, 4th, 7th, 10th) from Moon, or Jupiter-Moon conjunction. Both should be strong.",
    },
    "daridra": {
        "name": "Daridra Yoga (Poverty Yoga)",
        "description": "Daridra Yoga is an inauspicious Dhana (wealth-related) yoga indicating financial struggles and poverty. It forms through several combinations involving the 11th house (gains) lord in dusthana houses (6th, 8th, 12th). **Formations**: (1) 11th Lord in the 6th house—gains come with debts, litigation, or health costs; (2) 11th Lord in the 8th house—sudden losses, obstacles to income, hidden expenses; (3) 11th Lord in the 12th house—earnings are spent immediately, difficulty accumulating; (4) 11th Lord debilitated or combust; (5) Malefics in 11th without benefic aspect. **Effects**: Chronic financial difficulties; earnings slip away quickly; debts and financial obligations; dependency on others; inability to save despite income; hard work without proportionate rewards. **Remedies**: Strengthen the 11th Lord; worship deities associated with the 11th Lord; charitable giving on appropriate days; strengthen Jupiter for overall prosperity. The yoga's intensity depends on the strength of malefic aspects and supporting factors.",
        "rule": "11th Lord in 6th, 8th, or 12th house; or 11th Lord debilitated/combust. Multiple formations possible.",
    },
    "neechabhanga": {
        "name": "Neechabhanga Raja Yoga",
        "description": "Neechabhanga Raja Yoga ('Cancellation of Debilitation Leading to Royal Status') is a powerful raja yoga formed when a debilitated planet's weakness is cancelled through specific supportive placements, transforming it into a source of remarkable strength and success. **Formation conditions (any one suffices)**: (1) The lord of the sign occupied by the debilitated planet is in Kendra from Lagna or Moon; (2) The planet that would be exalted in the debilitation sign is in Kendra from Lagna or Moon; (3) The debilitated planet itself occupies a Kendra; (4) The debilitated planet is aspected by the sign lord; (5) The debilitated planet is conjunct an exalted planet; (6) The lord of the debilitation sign is exalted. **Effects**: The native rises from humble, difficult, or disadvantaged circumstances to achieve remarkable success; initial struggles transform into ultimate triumph; exceptional resilience and determination; success often greater than those born with natural advantages; recognition and wealth achieved through overcoming obstacles. This yoga illustrates the Vedic principle that weakness, when properly supported, can become extraordinary strength.",
        "rule": "Debilitated planet with cancellation conditions met (sign lord in Kendra, exaltation lord in Kendra, etc.).",
    },
    "viparitarajayoga": {
        "name": "Viparita Raja Yoga",
        "description": "Viparita Raja Yoga ('Contrary/Reverse Royal Yoga') is a unique and powerful yoga formed through the interconnection of dusthana (malefic) houses—6th, 8th, and 12th. Rather than causing harm, these challenging house lords support each other, transforming difficulties into advantages. **Formation**: Lords of 6th, 8th, and 12th houses occupying each other's houses, or conjoined in one of these houses, without association with other house lords. **Specific types**: **Harsha Yoga**: 6th Lord in 6th, 8th, or 12th—victory over enemies, good health despite challenges; **Sarala Yoga**: 8th Lord in 6th, 8th, or 12th—longevity, fearlessness, occult knowledge, sudden gains; **Vimala Yoga**: 12th Lord in 6th, 8th, or 12th—minimal losses, good expenditure karma, spiritual progress. **Effects**: Success through unconventional means; turning enemies into allies or using opposition for advancement; gains through losses of others (inheritance, comebacks); resilience in crisis situations; ability to thrive where others struggle. This yoga particularly benefits those in healing, crisis management, or transformative professions.",
        "rule": "Lords of 6th, 8th, 12th in each other's houses or conjoined in dusthanas without other house associations.",
    },
}


# Add Nitya Yogas to ENRICHED_DATA - Comprehensive Panchang descriptions
NITYA_YOGAS = {
    "vishkumbha": {
        "name": "Vishkumbha Yoga (1st Nitya Yoga)",
        "description": "Vishkumbha is the 1st Nitya Yoga, meaning 'Poison Pot' or 'Complete Filling.' Ruled by Yama (God of Death), it spans 0°-13°20' of combined Sun-Moon longitude. Despite its harsh name, natives born under Vishkumbha are often financially secure, influential, and capable of overcoming initial hurdles to achieve lasting success. They possess strong willpower and determination, though may face early life challenges. The yoga provides resilience and the ability to 'contain' difficulties. **Personality**: Determined, resilient, financially shrewd, potentially facing obstacles early but overcoming them. **Career**: Success in finance, resource management, or fields requiring containment/control. **Auspicious for**: Starting long-term projects requiring persistence. **Inauspicious for**: Celebrations, marriages, new partnerships. Remedies include honoring ancestors and Lord Yama.",
        "rule": "1st of 27 Nitya Yogas calculated from combined Sun-Moon longitude (0°-13°20'). Ruled by Yama.",
    },
    "priti": {
        "name": "Priti Yoga (2nd Nitya Yoga)",
        "description": "Priti is the 2nd Nitya Yoga, meaning 'Love' or 'Affection.' Ruled by Lord Vishnu, it spans 13°20'-26°40' of combined Sun-Moon longitude. This is highly auspicious, signifying joy, harmony, and emotional fulfillment. Natives are lively, inquisitive, possess a sporty spirit, and appreciate beauty. They develop excellent communication skills and enjoy harmonious relationships. **Personality**: Warm, affectionate, friendly, sociable, optimistic, and beauty-loving. **Career**: Success in arts, public relations, hospitality, counseling. **Effects**: Good wealth, strong communication, happy married life, honor, emotional ease, spiritual flow. **Auspicious for**: New beginnings, marriage proposals, artistic endeavors, romantic activities, celebrations. **Inauspicious for**: Conflict-related matters, aggressive pursuits. Worship of Lord Vishnu enhances positive effects.",
        "rule": "2nd of 27 Nitya Yogas calculated from combined Sun-Moon longitude (13°20'-26°40'). Ruled by Vishnu.",
    },
    "ayushman": {
        "name": "Ayushman Yoga (3rd Nitya Yoga)",
        "description": "Ayushman is the 3rd Nitya Yoga, meaning 'Long Life' or 'Having Longevity.' Ruled by Chandra (Moon), it spans 26°40'-40° of combined Sun-Moon longitude. This highly auspicious yoga blesses natives with long, healthy, and prosperous lives. They enjoy happiness for extended periods compared to others, often fond of poetry and music, and born with innate wealth. **Personality**: Physically strong, capable of defeating enemies, poetic, musical, desires recognition in arts/literature, emotionally stable. **Career**: Success in healthcare, insurance, creative arts, literature, music. **Effects**: Long life, good health, vitality, immunity, emotional stability, financial security from birth. **Auspicious for**: Health-related activities, starting treatments, long-term investments, creative projects, celebrations. **Inauspicious for**: Short-term speculative ventures. Moon worship and wearing pearls enhance effects.",
        "rule": "3rd of 27 Nitya Yogas calculated from combined Sun-Moon longitude (26°40'-40°). Ruled by Chandra (Moon).",
    },
    "saubhagya": {
        "name": "Saubhagya Yoga (4th Nitya Yoga)",
        "description": "Saubhagya is the 4th Nitya Yoga, meaning 'Good Fortune' or 'Auspiciousness.' Ruled by Brahma (Creator), it spans 40°-53°20' of combined Sun-Moon longitude. This is one of the most benefic Nitya Yogas, indicating amazing fortune, inborn talents, and widespread admiration. **Personality**: Blessed with remarkable talents, praised for abilities, attractive, impactful presence, spiritually inclined. **Career**: Success in any chosen field, especially leadership, creative works, education, spirituality. **Effects**: Enhanced fortune, material prosperity, harmonious relationships, marital bliss, artistic talents, educational excellence, spiritual growth. **Auspicious for**: Marriage, starting new ventures, religious ceremonies, educational pursuits, all positive activities. **Inauspicious for**: Nothing significant - this yoga is favorable for nearly all undertakings. Brahma worship and charitable activities amplify blessings.",
        "rule": "4th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (40°-53°20'). Ruled by Brahma.",
    },
    "shobhana": {
        "name": "Shobhana Yoga (5th Nitya Yoga)",
        "description": "Shobhana is the 5th Nitya Yoga, meaning 'Beautiful' or 'Graceful.' Ruled by Brihaspati (Jupiter), it spans 53°20'-66°40' of combined Sun-Moon longitude. This auspicious yoga brings fame, success, wealth, and natural charm. Natives possess captivating beauty and charisma with natural artistic talents. **Personality**: Charming, attractive, charismatic, prudent, completes tasks perfectly, has attractive spouse and satisfaction from children, peaceful life. **Career**: Success in arts, music, entertainment, fashion, beauty industries, public-facing roles. **Effects**: Fame, good reputation, creative abilities, happy partnerships, material comforts, peaceful domestic life. **Auspicious for**: Artistic performances, beauty treatments, marriage proposals, creative ventures, public appearances. Jupiter worship enhances grace and wisdom.",
        "rule": "5th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (53°20'-66°40'). Ruled by Brihaspati.",
    },
    "atiganda": {
        "name": "Atiganda Yoga (6th Nitya Yoga)",
        "description": "Atiganda is the 6th Nitya Yoga, meaning 'Very Knotted' or 'Highly Problematic.' Ruled by Chandra (Moon), it spans 66°40'-80° of combined Sun-Moon longitude. This is considered a malefic yoga indicating obstacles, emotional turbulence, and challenges. However, it builds immense resilience and artistic sensitivity through adversity. **Personality**: Emotional instability, anger management issues, potentially violent tendencies creating relationship tensions, negative mindset, may bring family disrepute, faces significant setbacks. **Challenges**: Financial losses, dishonesty issues, struggles fitting traditional norms, emotional extremes. **Positive potential**: Builds exceptional resilience, motivates self-improvement, deepens spiritual understanding through suffering. **Inauspicious for**: Marriage, travel, new ventures, financial transactions, celebrations. **Remedies**: Worship Lord Shiva, perform Ganda Moola Shanti puja, donate to the poor, practice anger management, meditation.",
        "rule": "6th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (66°40'-80°). Ruled by Chandra. Malefic.",
    },
    "sukarma": {
        "name": "Sukarma Yoga (7th Nitya Yoga)",
        "description": "Sukarma is the 7th Nitya Yoga, meaning 'Good Deeds' or 'Virtuous Actions.' Ruled by Indra (King of Gods), it spans 80°-93°20' of combined Sun-Moon longitude. This auspicious yoga blesses natives with religious inclinations, compassion, and success through righteous conduct. **Personality**: Religious, compassionate, decent worker, earns respect through ethical behavior, generous, helpful to others, strong moral fiber. **Career**: Success in teaching, social work, religious/spiritual fields, charitable organizations, healing professions. **Effects**: Good karma manifesting as success, societal respect, positive reputation, protection from enemies, spiritual merit. **Auspicious for**: Religious ceremonies, charitable activities, starting ethical businesses, spiritual practices, helping others. Worship of Indra and performing good deeds amplifies positive effects.",
        "rule": "7th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (80°-93°20'). Ruled by Indra.",
    },
    "dhriti": {
        "name": "Dhriti Yoga (8th Nitya Yoga)",
        "description": "Dhriti is the 8th Nitya Yoga, meaning 'Patience' or 'Firmness.' Ruled by Jal (Water element), it spans 93°20'-106°40' of combined Sun-Moon longitude. This beneficial yoga grants patience, sound health, wisdom, and stable family life. Natives possess exceptional endurance and steady determination. **Personality**: Patient, steadfast, healthy, wise, peaceful family person, reliable, calm under pressure, emotionally balanced. **Career**: Success in fields requiring patience and persistence - research, medicine, counseling, long-term projects, water-related industries. **Effects**: Sound physical and mental health, wisdom, peaceful domestic environment, steady progress, emotional stability. **Auspicious for**: Long-term planning, health treatments, family matters, meditation practices, stable investments. Water-related charities and Jal tatva worship enhance effects.",
        "rule": "8th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (93°20'-106°40'). Ruled by Jal (Water).",
    },
    "shoola": {
        "name": "Shoola Yoga (9th Nitya Yoga)",
        "description": "Shoola is the 9th Nitya Yoga, meaning 'Trident' or 'Sharp Pain.' Ruled by Sarpa (Serpent), it spans 106°40'-120° of combined Sun-Moon longitude. This is a challenging yoga indicating obstacles, conflicts, and piercing difficulties, but also grants bravery and spiritual depth to overcome them. **Personality**: Faces significant challenges and obstacles, but develops exceptional courage, sharp intellect, spiritual depth, piercing insight. **Challenges**: Conflicts with others, health complications (especially piercing pains), obstacles in endeavors, potential for accidents. **Positive potential**: Develops unusual spiritual powers, ability to see through deception, courage under fire, transformation through difficulty. **Inauspicious for**: Travel, surgery, starting new ventures, marriage. **Remedies**: Lord Shiva worship, Sarpa Dosha shanti, avoiding sharp objects on this day, peaceful activities.",
        "rule": "9th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (106°40'-120°). Ruled by Sarpa. Challenging.",
    },
    "ganda": {
        "name": "Ganda Yoga (10th Nitya Yoga)",
        "description": "Ganda is the 10th Nitya Yoga, meaning 'Knot' or 'Obstacle.' Ruled by Agni (Fire God), it spans 120°-133°20' of combined Sun-Moon longitude. This malefic yoga indicates health worries, obstacles, and entanglements, but potential for spiritual growth through adversity. **Personality**: Faces health complications and obstacles, may have knotted/complex life situations, but develops problem-solving abilities and spiritual resilience. **Challenges**: Health issues (especially related to joints/nodes), complex entanglements, delays, frustrations, karmic knots requiring resolution. **Positive potential**: Exceptional problem-solver, spiritual growth through overcoming obstacles, learns to untie life's knots. **Inauspicious for**: Medical procedures, travel, starting ventures, celebrations. **Remedies**: Agni worship (fire ceremonies), Homa/Havan, Ganda Moola shanti if born near junction, charitable activities.",
        "rule": "10th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (120°-133°20'). Ruled by Agni. Malefic.",
    },
    "vriddhi": {
        "name": "Vriddhi Yoga (11th Nitya Yoga)",
        "description": "Vriddhi is the 11th Nitya Yoga, meaning 'Growth' or 'Increase.' Ruled by Surya (Sun), it spans 133°20'-146°40' of combined Sun-Moon longitude. This highly auspicious yoga signifies expansion, prosperity, intelligence, and continuous improvement in all life spheres. **Personality**: Growth-oriented, intelligent, financially prosperous, expansive nature, natural leader, ambitious, progressive mindset. **Career**: Success in business expansion, investments, education, leadership, anything requiring growth. **Effects**: Continuous growth in wealth, knowledge, reputation, family, spiritual development; financial prowess, intelligence, protection from decline. **Auspicious for**: Starting businesses, investments, educational pursuits, expansion activities, marriage, celebrations. Sun worship and generous giving enhance growth effects.",
        "rule": "11th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (133°20'-146°40'). Ruled by Surya.",
    },
    "dhruva": {
        "name": "Dhruva Yoga (12th Nitya Yoga)",
        "description": "Dhruva is the 12th Nitya Yoga, meaning 'Fixed' or 'Permanent.' Ruled by Bhumi (Earth), it spans 146°40'-160° of combined Sun-Moon longitude. This auspicious yoga implies stability, permanence, steadfastness, and lasting achievements. Like the fixed Pole Star (Dhruva Tara), natives possess unwavering determination. **Personality**: Steadfast, reliable, stable, permanent in commitments, grounded, trustworthy, consistent. **Career**: Success in real estate, property, long-term investments, government positions, anything requiring stability. **Effects**: Lasting achievements, stable finances, reliable relationships, permanent property acquisitions, grounded success. **Auspicious for**: Property purchases, long-term investments, marriage, establishing permanent institutions, laying foundations. Earth worship and grounding practices enhance stability.",
        "rule": "12th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (146°40'-160°). Ruled by Bhumi (Earth). Stable.",
    },
    "vyaghata": {
        "name": "Vyaghata Yoga (13th Nitya Yoga)",
        "description": "Vyaghata is the 13th Nitya Yoga, meaning 'Obstruction' or 'Beating.' Ruled by Vayu (Wind God), it spans 160°-173°20' of combined Sun-Moon longitude. This challenging yoga indicates sudden disruptions, conflicts, and hurdles, but builds exceptional resilience and multi-talented abilities. **Personality**: Faces sudden setbacks and conflicts, but develops remarkable resilience, adaptability, multi-talented nature, quick reflexes. **Challenges**: Sudden disruptions in plans, conflicts with others, accidents, unexpected obstacles, turbulent periods. **Positive potential**: Builds exceptional resilience, adaptability, ability to recover quickly, develops multiple skills through varied experiences. **Inauspicious for**: Travel, starting ventures, agreements, celebrations. **Remedies**: Vayu worship, Hanuman puja (Hanuman is son of Vayu), breathing exercises (pranayama), avoiding hasty decisions.",
        "rule": "13th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (160°-173°20'). Ruled by Vayu. Challenging.",
    },
    "harshana": {
        "name": "Harshana Yoga (14th Nitya Yoga)",
        "description": "Harshana is the 14th Nitya Yoga, meaning 'Joy' or 'Happiness.' Ruled by Bhaga (God of Fortune), it spans 173°20'-186°40' of combined Sun-Moon longitude. This highly benefic yoga makes natives happy, intelligent, dominant, and fortunate. It brings joy in all undertakings. **Personality**: Naturally happy, intelligent, dominant personality, fortunate in endeavors, spreads joy to others, optimistic, successful. **Career**: Success in entertainment, leadership, any field where spreading happiness matters. **Effects**: Happiness, fortune, intelligence, dominance in field, joyful relationships, success in ventures, positive outlook. **Auspicious for**: Celebrations, marriages, starting joyful ventures, entertainment, family gatherings, any positive activities. Bhaga worship and cultivating gratitude enhance joyful effects.",
        "rule": "14th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (173°20'-186°40'). Ruled by Bhaga. Auspicious.",
    },
    "vajra_nitya": {
        "name": "Vajra Yoga (15th Nitya Yoga)",
        "description": "Vajra is the 15th Nitya Yoga, meaning 'Diamond' or 'Thunderbolt.' Ruled by Varuna (God of Waters), it spans 186°40'-200° of combined Sun-Moon longitude. This yoga bestows immense physical strength, stamina, and an indestructible nature like a diamond. Note: This is distinct from the Nabhasa Vajra Yoga. **Personality**: Extremely strong physically and mentally, stamina like thunderbolt, indestructible willpower, may have some harshness or rigidity. **Career**: Success in athletics, military, sports, physically demanding professions, mining, jewelry. **Effects**: Physical prowess, mental fortitude, ability to withstand pressure, diamond-like qualities of durability and value. **Auspicious for**: Physical activities, competitive events, establishing lasting structures. May bring some harshness to soft matters. Varuna worship and water ceremonies enhance positive effects.",
        "rule": "15th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (186°40'-200°). Ruled by Varuna. Strength.",
    },
    "siddhi": {
        "name": "Siddhi Yoga (16th Nitya Yoga)",
        "description": "Siddhi is the 16th Nitya Yoga, meaning 'Accomplishment' or 'Perfection.' Ruled by Ganesha (Remover of Obstacles), it spans 200°-213°20' of combined Sun-Moon longitude. This highly auspicious yoga brings success, divine blessings, mastery, and the fulfillment of endeavors. **Personality**: Accomplished, successful, blessed with divine grace, masters chosen fields, overcomes obstacles, achieves goals. **Career**: Success in any field through completion and mastery; especially education, spirituality, technical skills. **Effects**: Accomplishment of goals, divine blessings, removal of obstacles, mastery in skills, success in ventures, spiritual attainments. **Auspicious for**: Starting important ventures, examinations, learning new skills, spiritual practices, any activity requiring completion. Lord Ganesha worship before undertakings ensures success.",
        "rule": "16th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (200°-213°20'). Ruled by Ganesha. Success.",
    },
    "vyatipata": {
        "name": "Vyatipata Yoga (17th Nitya Yoga)",
        "description": "Vyatipata is the 17th Nitya Yoga, meaning 'Calamity' or 'Great Fall.' Ruled by Rudra (Fierce form of Shiva), it spans 213°20'-226°40' of combined Sun-Moon longitude. This is generally inauspicious for material undertakings, indicating potential for disasters, but excellent for spiritual practices and meditation. **Challenges**: Material losses, accidents, calamities, failures in worldly ventures, sudden reversals, inauspicious for new beginnings. **Spiritual potential**: Excellent for meditation, spiritual practices, renunciation, inner transformation, breaking worldly attachments. **Personality**: May face material setbacks but develops deep spiritual insight, detachment, transformation through difficulty. **Inauspicious for**: Travel, marriage, starting ventures, material activities. **Auspicious for**: Meditation, spiritual practices, fasting, introspection. Rudra/Shiva worship offers protection and spiritual advancement.",
        "rule": "17th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (213°20'-226°40'). Ruled by Rudra. Malefic materially.",
    },
    "variyan": {
        "name": "Variyan Yoga (18th Nitya Yoga)",
        "description": "Variyan is the 18th Nitya Yoga, meaning 'Best' or 'Excellent.' Ruled by Kubera (God of Wealth), it spans 226°40'-240° of combined Sun-Moon longitude. This highly auspicious yoga indicates exceptional wealth, luxury, artistic talent, and being the 'best' in one's field. **Personality**: Excellent in chosen fields, wealthy, luxurious tastes, artistically talented, attracts abundance, superior qualities. **Career**: Success in finance, arts, luxury goods, entertainment, any field where excellence is rewarded. **Effects**: Exceptional wealth accumulation, luxury lifestyle, artistic achievements, recognition as the best, Kubera's blessings for prosperity. **Auspicious for**: Financial activities, investments, artistic performances, luxury purchases, wealth-generating ventures. Kubera worship (especially on Fridays/during Diwali) enhances wealth attraction.",
        "rule": "18th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (226°40'-240°). Ruled by Kubera. Wealth.",
    },
    "parigha": {
        "name": "Parigha Yoga (19th Nitya Yoga)",
        "description": "Parigha is the 19th Nitya Yoga, meaning 'Barrier' or 'Obstacle.' Ruled by Vishwakarma (Divine Architect), it spans 240°-253°20' of combined Sun-Moon longitude. This yoga signifies obstacles and barriers but grants the native immense strength to break through them, becoming an exceptional problem-solver. **Personality**: Faces significant barriers and obstacles, but develops engineering/problem-solving mindset, ability to break through, architect of solutions. **Career**: Success in engineering, architecture, construction, problem-solving roles, breaking barriers in any field. **Effects**: Initial obstacles but eventual breakthrough, engineering abilities, construction success, becoming the 'gate-breaker.' **Challenges**: Delays, obstacles, barriers requiring effort to overcome. **Positive**: Exceptional problem-solver, breaks through where others fail. Vishwakarma worship enhances architectural and problem-solving abilities.",
        "rule": "19th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (240°-253°20'). Ruled by Vishwakarma. Obstacles overcome.",
    },
    "shiva_nitya": {
        "name": "Shiva Yoga (20th Nitya Yoga)",
        "description": "Shiva is the 20th Nitya Yoga, meaning 'Auspicious' (named after Lord Shiva). Ruled by Mitra (Friend/Sun deity), it spans 253°20'-266°40' of combined Sun-Moon longitude. This highly benefic yoga represents higher wisdom, leadership, victory, and spiritual growth. Note: Distinct from the astrological Shiva Yoga formed by specific planetary positions. **Personality**: Wise, victorious, spiritual, leadership qualities, auspicious nature, friendly and trusted. **Career**: Success in spiritual leadership, counseling, any field requiring wisdom and trust. **Effects**: Higher wisdom, victory in endeavors, spiritual advancement, leadership recognition, friendly relationships, divine protection. **Auspicious for**: Spiritual practices, leadership activities, making alliances, friendship-building, any positive venture. Lord Shiva and Mitra worship enhance auspiciousness.",
        "rule": "20th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (253°20'-266°40'). Ruled by Mitra. Auspicious.",
    },
    "siddha_nitya": {
        "name": "Siddha Yoga (21st Nitya Yoga)",
        "description": "Siddha is the 21st Nitya Yoga, meaning 'Perfected' or 'Accomplished One.' Ruled by Bhuvaneshwari (Cosmic Mother), it spans 266°40'-280° of combined Sun-Moon longitude. This auspicious yoga brings fame, wealth, religious merit, and sincere nature. Similar to Siddhi but with cosmic maternal blessings. **Personality**: Accomplished, famous, wealthy, religiously meritorious, sincere, blessed by the divine mother, perfected in nature. **Career**: Success in any field leading to recognition; particularly blessed for spiritual, artistic, and maternal roles. **Effects**: Fame, wealth, religious accomplishments, sincere reputation, cosmic protection, maternal blessings. **Auspicious for**: Religious ceremonies, wealth acquisition, fame-building activities, motherhood, spiritual practices. Bhuvaneshwari worship enhances cosmic protective blessings.",
        "rule": "21st of 27 Nitya Yogas calculated from combined Sun-Moon longitude (266°40'-280°). Ruled by Bhuvaneshwari. Fame.",
    },
    "sadhya": {
        "name": "Sadhya Yoga (22nd Nitya Yoga)",
        "description": "Sadhya is the 22nd Nitya Yoga, meaning 'Achievable' or 'Accomplishable.' Ruled by Savita (Sun deity), it spans 280°-293°20' of combined Sun-Moon longitude. This yoga makes natives determined, patient, diplomatic, and successful in achieving their goals through persistent effort. **Personality**: Determined, patient, diplomatic, achieves goals steadily, successful through persistence, practical approach to objectives. **Career**: Success in negotiations, diplomacy, long-term projects, anything requiring patient achievement. **Effects**: Goals become achievable, diplomatic success, patience rewarded, steady accomplishment, determination pays off. **Auspicious for**: Setting and achieving goals, diplomatic activities, patience-requiring ventures, negotiations, steady progress activities. Savita (Sun) worship at sunrise enhances achievement potential.",
        "rule": "22nd of 27 Nitya Yogas calculated from combined Sun-Moon longitude (280°-293°20'). Ruled by Savita. Achievement.",
    },
    "shubha": {
        "name": "Shubha Yoga (23rd Nitya Yoga)",
        "description": "Shubha is the 23rd Nitya Yoga, meaning 'Auspicious' or 'Good.' Ruled by Lakshmi (Goddess of Wealth), it spans 293°20'-306°40' of combined Sun-Moon longitude. This highly benefic yoga blesses with truthfulness, beauty, righteousness, health, and overall auspiciousness. **Personality**: Truthful, beautiful, righteous, healthy, auspicious presence, blessed by Goddess Lakshmi, brings good fortune to surroundings. **Career**: Success in ethical businesses, beauty industries, health fields, any positive venture. **Effects**: Truthfulness, physical beauty, righteous conduct, good health, auspicious outcomes, Lakshmi's blessings for prosperity and grace. **Auspicious for**: All positive activities, marriages, religious ceremonies, health matters, beauty treatments, ethical business starts. Lakshmi worship on Fridays and during Diwali enhances all blessings.",
        "rule": "23rd of 27 Nitya Yogas calculated from combined Sun-Moon longitude (293°20'-306°40'). Ruled by Lakshmi. Auspicious.",
    },
    "shukla": {
        "name": "Shukla Yoga (24th Nitya Yoga)",
        "description": "Shukla is the 24th Nitya Yoga, meaning 'Bright' or 'Pure White.' Ruled by Parvati (Consort of Shiva), it spans 306°40'-320° of combined Sun-Moon longitude. This auspicious yoga indicates dependability, artistic talent, pure/bright nature, and clarity in all endeavors. **Personality**: Dependable, artistically talented, pure-hearted, bright disposition, clarity of purpose, trustworthy, clear communication. **Career**: Success in arts, purity-related fields (white goods, textiles), clarity-requiring roles, trustworthy positions. **Effects**: Bright reputation, pure intentions manifest success, artistic abilities, dependable nature, clarity in confusion, Parvati's blessings. **Auspicious for**: Artistic activities, purity-related ceremonies, starting ventures requiring clarity and trust, wearing white, spiritual practices. Parvati worship enhances purity and artistic gifts.",
        "rule": "24th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (306°40'-320°). Ruled by Parvati. Purity.",
    },
    "brahma_nitya": {
        "name": "Brahma Yoga (25th Nitya Yoga)",
        "description": "Brahma is the 25th Nitya Yoga, named after Brahma (Creator God). Ruled by Ashwin Kumars (Divine Physicians), it spans 320°-333°20' of combined Sun-Moon longitude. This highly auspicious yoga symbolizes great wisdom, virtue, ambition, respect, and creative power. **Personality**: Greatly wise, virtuous, ambitious, respected by others, creative, healing abilities, youthful energy. **Career**: Success in creation, healing, education, writing, any field requiring wisdom and creative power. **Effects**: Great wisdom, virtue in conduct, healthy ambition, social respect, creative abilities, healing powers, Ashwini blessings for rejuvenation. **Auspicious for**: Creative ventures, educational pursuits, healing activities, starting new projects, wisdom-related matters. Brahma and Ashwin Kumar worship enhances creative and healing abilities.",
        "rule": "25th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (320°-333°20'). Ruled by Ashwin Kumars. Wisdom.",
    },
    "indra_nitya": {
        "name": "Indra Yoga (26th Nitya Yoga)",
        "description": "Indra is the 26th Nitya Yoga, named after Indra (King of Gods). Ruled by Pitris (Ancestors), it spans 333°20'-346°40' of combined Sun-Moon longitude. This powerful yoga signifies courage, authority, leadership, and king-like status with ancestral blessings. **Personality**: Courageous, authoritative, natural leader, king-like status and bearing, blessed by ancestors, powerful presence. **Career**: Success in government, military, leadership, any field requiring authority and courage. **Effects**: Courage in adversity, authority positions, leadership recognition, king-like treatment, ancestral protection and guidance. **Auspicious for**: Taking charge, leadership activities, ancestral ceremonies, courageous undertakings, governmental matters. Indra worship and Pitri Tarpan (ancestral offerings) enhance authority and protection.",
        "rule": "26th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (333°20'-346°40'). Ruled by Pitris. Authority.",
    },
    "vaidhriti": {
        "name": "Vaidhriti Yoga (27th Nitya Yoga)",
        "description": "Vaidhriti is the 27th and final Nitya Yoga, meaning 'Perverse' or 'Contradictory.' Ruled by Diti (Mother of Demons), it spans 346°40'-360° of combined Sun-Moon longitude. This inauspicious yoga indicates weakness, lack of support, and contradictions, but gives a helpful spirit and capacity for selfless service. **Challenges**: Weakness, lack of external support, contradictory outcomes, perverse results, confusion, potential for self-defeating behaviors. **Positive potential**: Develops exceptional selfless service capacity, helpful spirit, ability to serve without expectation, spiritual growth through adversity. **Personality**: May face lack of support but develops helping nature, selfless service orientation, learns to overcome contradictions. **Inauspicious for**: Starting ventures, marriage, travel, important decisions. **Auspicious for**: Selfless service, charitable work, spiritual practices. Remedies include Diti pacification and serving others unconditionally.",
        "rule": "27th of 27 Nitya Yogas calculated from combined Sun-Moon longitude (346°40'-360°). Ruled by Diti. Challenging.",
    },
}

for k, v in NITYA_YOGAS.items():
    if k not in ENRICHED_DATA:
        ENRICHED_DATA[k] = v

# Rule-Based / Nadi Matching - ONLY SPECIAL NAMED YOGAS
# Generic "Planet1-Planet2 Yoga" combinations are NOT included.
NADI_DATA = {
    # ===== TWO-PLANET SPECIAL NAMED YOGAS =====
    "sun mercury": {
        "name": "Budhaditya Yoga",
        "description": "The famous Budhaditya Yoga (also called Nipuna Yoga) is formed when Sun and Mercury conjoin. The native is highly intelligent, articulate, and skilled in communication, mathematics, or administration. They have a bright, logical mind and often excel in governmental or scholarly pursuits.",
        "rule": "Conjunction of Sun and Mercury",
    },
    "moon mars": {
        "name": "Chandra-Mangala Yoga",
        "description": "Chandra-Mangala Yoga makes the native enterprising, wealthy, and financially shrewd. The Moon's mind combined with Mars' drive creates a person who earns through their own efforts. They have strong emotions but are prone to restlessness or conflict with women/mother.",
        "rule": "Conjunction of Moon and Mars",
    },
    "moon jupiter": {
        "name": "Gajakesari Yoga",
        "description": "The auspicious Gajakesari Yoga ('Elephant-Lion') is formed when Moon and Jupiter conjoin or aspect each other from Kendras. The native is virtuous, wealthy, famous, and long-lived. They have a stable mind, good reputation, and protection from enemies.",
        "rule": "Conjunction of Moon and Jupiter",
    },
    "moon saturn": {
        "name": "Punarbhoo Yoga (Vish Yoga)",
        "description": "Moon and Saturn together create Punarbhoo Yoga, also known as Vish (Poison) Yoga. It creates deep thoughtfulness, seriousness, and potential melancholy. The native is disciplined and dutiful but may feel emotionally restricted or lonely. Good for spiritual detachment.",
        "rule": "Conjunction of Moon and Saturn",
    },
    "mars jupiter": {
        "name": "Guru-Mangala Yoga",
        "description": "Guru-Mangala Yoga is a powerful combination of energy guided by wisdom. Mars provides the drive and Jupiter provides the direction. The native is enterprising, enthusiastic, and successful in leadership. They have good judgment in action and often excel in law, military, or sports.",
        "rule": "Conjunction of Mars and Jupiter",
    },
    "mars venus": {
        "name": "Bhrigu-Mangala Yoga",
        "description": "Bhrigu-Mangala Yoga creates intense passion and creativity. The native is romantic, artistic, and physically attractive. They pursue their desires with energy. Can indicate mixed results in marriage due to the fiery nature, but excellent for arts and performance.",
        "rule": "Conjunction of Mars and Venus",
    },
    "mars saturn": {
        "name": "Agni-Maruta Yoga",
        "description": "Agni-Maruta Yoga (Fire-Wind) is a difficult combination of opposing forces. It creates immense persistence, technical skill, and endurance but causes internal stress, accidents, or conflict. Success comes through long, hard struggle. Common in engineers and surgeons.",
        "rule": "Conjunction of Mars and Saturn",
    },
    "mars rahu": {
        "name": "Angarak Yoga",
        "description": "The explosive Angarak Yoga is formed when Mars and Rahu conjoin. The native has exceptionally high energy, ambition, and potential for aggression. They are rule-breakers and dynamic achievers, but must control their volatility. Can indicate accidents, surgeries, or legal issues if afflicted.",
        "rule": "Conjunction of Mars and Rahu",
    },
    "mars ketu": {
        "name": "Pishacha Yoga",
        "description": "Pishacha Yoga indicates suppressed anger and unusual abilities. The native works like a 'surgical knife' - precise, detached, and uniform. Good for healing, occult, or technical skills requiring minute precision. Prone to sudden outbursts or working in isolation.",
        "rule": "Conjunction of Mars and Ketu",
    },
    "mercury jupiter": {
        "name": "Saraswati Yoga",
        "description": "Saraswati Yoga creates a scholar's combination. The native is wise, learned, effectively communicative, and respected in intellectual circles. Excellent for teachers, lawyers, writers, and astrologers. Blesses with knowledge of multiple subjects.",
        "rule": "Conjunction of Mercury and Jupiter",
    },
    "mercury venus": {
        "name": "Lakshmi-Narayana Yoga",
        "description": "Lakshmi-Narayana Yoga creates a refined, artistic, and polite nature. The native is jovial, wealthy, and skilled in trade or diplomacy. A very auspicious combination for social success, business acumen, and artistic pursuits.",
        "rule": "Conjunction of Mercury and Venus",
    },
    "jupiter venus": {
        "name": "Dwi-Guru Yoga",
        "description": "Dwi-Guru Yoga combines the two teachers - Jupiter (Deva Guru) and Venus (Asura Guru). The native receives knowledge from both material and spiritual realms. They are generous, artistic, wealthy, and spiritually inclined. Excellent for counselors and advisors.",
        "rule": "Conjunction of Jupiter and Venus",
    },
    "jupiter saturn": {
        "name": "Dharma-Karma Adhipati Yoga",
        "description": "Dharma-Karma Adhipati Yoga balances expansion (Jupiter) and contraction (Saturn). The native is dutiful, philosophical, and contributes to society. Success is steady and enduring. Excellent for those in law, politics, or long-term business ventures.",
        "rule": "Conjunction of Jupiter and Saturn",
    },
    "jupiter rahu": {
        "name": "Guru-Chandal Yoga",
        "description": "Guru-Chandal Yoga is formed when Jupiter conjoins Rahu. The native may be skeptical, challenge tradition, and follow their own unique moral code. Can be a reformer, iconoclast, or someone who corrupts wisdom. Results depend heavily on house placement.",
        "rule": "Conjunction of Jupiter and Rahu",
    },
    "jupiter ketu": {
        "name": "Ganesha Yoga",
        "description": "Ganesha Yoga (also called Parampara Yoga) creates deep spiritual knowledge. The native is detached from materialism and may revive ancient traditions. Very wise, often interested in Jyotish, Tantra, or other occult sciences. Excellent for spiritual pursuits.",
        "rule": "Conjunction of Jupiter and Ketu",
    },
    "saturn rahu": {
        "name": "Shrapit Yoga",
        "description": "Shrapit (Cursed) Yoga creates intense karmic struggle. Life feels destined with sudden upheavals and delays. The native has immense endurance for suffering and can achieve greatness through overcoming fate. Often indicates past-life debts being repaid.",
        "rule": "Conjunction of Saturn and Rahu",
    },
    "saturn ketu": {
        "name": "Pitra Dosha",
        "description": "Per Maharishi Parashara, Saturn-Ketu conjunction indicates Pitra Dosha (curse of ancestors). It suggests an ancestral soul may require final rites (Shraddha). A highly karmic combination creating detachment, internal conflict, and spiritual inclination through hardship.",
        "rule": "Conjunction of Saturn and Ketu",
    },
    # ===== THREE-PLANET SPECIAL NAMED YOGAS =====
    "jupiter mercury venus": {
        "name": "Saraswati Yoga",
        "description": "The classical Saraswati Yoga is formed by the conjunction of Jupiter, Mercury, and Venus. The native is a natural teacher, scholar, or advisor. They possess 'Saraswati-like' qualities of eloquence, learning, and artistic grace. Respected, wealthy, and blessed with knowledge.",
        "rule": "Conjunction of Jupiter, Mercury, and Venus",
    },
    "mercury moon sun": {
        "name": "Prakasha Yoga",
        "description": "Prakasha (Illumination) Yoga is formed when Sun, Moon, and Mercury conjoin. The native has great mental acuity and stability. They are observant, communicative, and balanced, able to lead and execute with intelligence.",
        "rule": "Conjunction of Sun, Moon, Mercury",
    },
    "mars saturn sun": {
        "name": "Sanghataka Yoga",
        "description": "Sanghataka (Conflict) Yoga is a harsh combination of Sun, Mars, and Saturn indicating struggle with authority and internal pressure. It gives immense endurance and technical ability but a hard life path.",
        "rule": "Conjunction of Sun, Mars, Saturn",
    },
    "ketu saturn venus": {
        "name": "Tapasvi Yoga",
        "description": "The authentic Tapasvi Yoga is formed by the conjunction of Venus, Saturn, and Ketu. The native is inclined towards rigorous austerities and spiritual practice. They have deep devotion (Venus), discipline (Saturn), and detachment (Ketu). Excellent for sadhana.",
        "rule": "Conjunction of Venus, Saturn, and Ketu",
    },
}

DASHA_ENTRIES = [
    {
        "name": "Ketu Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 7-year period of Ketu Mahadasha acts as a spiritual bridge, forcing detachment from material illusions to focus on the inner self. It is a time of sudden insights, interest in occult sciences (astrology, mantra), and chaotic changes that break ego attachments. While material struggles or confusion can occur, they are divinely ordained for liberation. Health needs care, especially regarding undiagnosable ailments.",
        "rule": "The 7-year major period ruled by the South Node (Ketu), focusing on Moksha and detachment.",
    },
    {
        "name": "Venus Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 20-year period of Venus Mahadasha is the peak of material pleasure, romance, and artistic fruition. It governs relationships, marriage, vehicles, and luxuries. The native often acquires wealth, perfumes, clothes, and enjoys the company of the opposite sex. If afflicted, it can lead to excess indulgence, but generally, it is a period of grace, charm, and social elevation.",
        "rule": "The 20-year major period ruled by Venus (Shukra), focusing on Kama (desire), relationships, and luxury.",
    },
    {
        "name": "Sun Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 6-year period of Sun Mahadasha illuminates the soul and career. It is a period of authority, government favor, and high vitality. The native seeks recognition and may attain leadership positions. Relationships with the father are highlighted. It focuses on the development of the ego, will to power, and public reputation.",
        "rule": "The 6-year major period ruled by the Sun (Surya), focusing on Atma (soul), authority, and career.",
    },
    {
        "name": "Moon Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 10-year period of Moon Mahadasha brings focus to the psyche, emotions, and the home environment. It is a period of fluctuation, travel, and interaction with the public or masses. Mental peace becomes the primary goal. Gains through women or mother figures are likely. The mind becomes sensitive and receptive to environment.",
        "rule": "The 10-year major period ruled by the Moon (Chandra), focusing on Manas (mind), emotions, and public life.",
    },
    {
        "name": "Mars Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 7-year period of Mars Mahadasha is characterized by high energy, drive, and technical accomplishment. This period is excellent for sports, military, engineering, or competitive exams. However, it also brings the risk of accidents, surgeries, or disputes due to impulsiveness. Land and property acquisitions are generally favorable.",
        "rule": "The 7-year major period ruled by Mars (Mangala), focusing on energy, courage, and land.",
    },
    {
        "name": "Rahu Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 18-year period of Rahu Mahadasha is a time of immense ambition and unconventional expansion. The native aims for the sky, often breaking social norms. Foreign travel, interaction with foreigners, and sudden mass-scale success are possible. It can also bring illusions, fears, or obsession if uncontrolled, but offers material growth.",
        "rule": "The 18-year major period ruled by the North Node (Rahu), focusing on material expansion and foreign connection.",
    },
    {
        "name": "Jupiter Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 16-year period of Jupiter Mahadasha is a time of wisdom, expansion, and saturation. It brings divine grace, birth of children, higher education, and respect from elders. The native gravitates towards dharma, teaching, or counseling. It provides stability and optimism, broadening the native's horizon and financial base.",
        "rule": "The 16-year major period ruled by Jupiter (Guru), focusing on Dharma, wisdom, and progeny.",
    },
    {
        "name": "Saturn Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 19-year period of Saturn Mahadasha is the school of patience and karma. It enforces discipline, hard work, and responsibility. Success comes slowly but is long-lasting. It may bring isolation or heavy labor, but it matures the native. Service to the less fortunate, endurance, and structural building are key themes.",
        "rule": "The 19-year major period ruled by Saturn (Shani), focusing on Karma, discipline, and endurance.",
    },
    {
        "name": "Mercury Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 17-year period of Mercury Mahadasha stimulates the intellect, commerce, and communication. It is ideal for students, writers, traders, and astrologers. Networking, humor, and adaptability are heightened. The nervous system is active, and the native seeks to learn and classify information for practical gain.",
        "rule": "The 17-year major period ruled by Mercury (Budha), focusing on intellect, trade, and communication.",
    },
]

NADI_SIGNIFICANCE = {
    "sun": "Authority, Soul, Governance, Father",
    "moon": "Mind, Travel, Change, Mother",
    "mars": "Energy, Logic, Land, Technology",
    "mercury": "Intellect, Business, Speech, Education",
    "jupiter": "Wisdom, Expansion, Life Force, Respect",
    "venus": "Luxury, Art, Beauty, Wealth",
    "saturn": "Karma, Work, Delay, Masses",
    "rahu": "Unconventional, Foreign, Shadow, Amplification",
    "ketu": "Detachment, Spiritual, Obstacles, Liberation",
}


def load_yogas(filepath):
    if not os.path.exists(filepath):
        return []
    with open(filepath, encoding="utf-8") as f:
        return json.load(f)


def save_yogas(filepath, data):
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def clean_name(name):
    # Keep only alphanumeric and standardizes to lower case
    return re.sub(r"[^a-zA-Z0-9]", "", name.lower())


def extract_planets_from_rule(rule):
    bodies = [
        "sun",
        "moon",
        "mars",
        "mercury",
        "jupiter",
        "venus",
        "saturn",
        "rahu",
        "ketu",
    ]
    found = []
    lower_rule = rule.lower()
    for b in bodies:
        if b in lower_rule:
            found.append(b)
    return sorted(list(set(found)))


def synthesize_nadi_description(planets, current_desc):
    # If description is already detailed / manually enriched, leverage it
    # We look for length > 90 as a heuristic for "already good"
    if len(current_desc) > 90 and "unnamed" not in current_desc.lower():
        return current_desc

    sigs = [f"{p.title()} ({NADI_SIGNIFICANCE.get(p, '')})" for p in planets]

    if len(sigs) == 2:
        synthesis = (
            f"This Nadi combination unites the energies of {sigs[0]} and {sigs[1]}."
        )
    elif len(sigs) >= 3:
        synthesis = (
            f"This combination brings together {', '.join(sigs[:-1])}, and {sigs[-1]}."
        )
    else:
        return current_desc

    return f"{current_desc} {synthesis} The native blends these qualities in their life path."


def enrich_data(yogas):
    enriched_count = 0
    final_yogas = []

    # --- DASHA Overwrite Logic ---
    # We want to force update all Dashas with our detailed descriptions
    for dasha in DASHA_ENTRIES:
        # Check if it exists
        found = False
        for i, yoga in enumerate(yogas):
            if yoga.get("name") == dasha["name"] and yoga.get("category") == "Dasha":
                # Overwrite
                yogas[i] = dasha
                enriched_count += 1
                found = True
                break
        if not found:
            yogas.append(dasha)
            enriched_count += 1

    for yoga in yogas:
        original_name = yoga.get("name", "")
        # Skip placeholders
        if "Yoga Name" in original_name or original_name == "Name":
            continue

        key = clean_name(original_name)

        # --- FORCE FIX BAD NAMES ---
        if original_name.strip() == "Veena":
            key = "veena"

        if original_name.strip() == "Kahala" or original_name.strip() == "Kahala Yoga":
            key = "kahala_parashari"

        category = yoga.get("category", "").lower()
        rule_text = yoga.get("rule", "")
        rule_lower = rule_text.lower()

        # --- EXPLICIT OVERRIDES FOR RESIDUAL WEAK ENTRIES ---
        if original_name == "(Unnamed Rajayoga)":
            key = "senadhipa"
        elif original_name == "(Unnamed Agrarian Success)":
            key = "karakamsa_landlord"
        elif original_name == "Dhana Yoga":
            key = "mahadhana"
        elif "Moon-Venus" in original_name:
            key = "yukta"
        elif "Dhenu Yoga" in original_name:
            key = "dhenu"
        # ----------------------------------------------------

        # 1. Alias / Typo Mapping - ROBUST FUZZY MATCHING
        if "maal" in key:
            key = "mala"
        if "hala" in key or key == "hal":
            key = "hala"
        if "sakata" in key or "sakat" in key or "shakra" in key:
            key = "sakata"
        if "yuva" in key or "yava" in key:
            key = "yava"
        if "pasha" in key or "paasha" in key:
            key = "pasha"
        if "damini" in key or "daam" in key:
            key = "damini"
        if "trayeeshwari" in key:
            key = "vasumatiya"
        if "vasumathi" in key:
            key = "vasumatiya"
        if "vasumati" in key:
            key = "vasumatiya"
        if "dharmakarma" in key:
            key = "kendrakonarajayoga"
        if "lagnaadhi" in key or "lagnaadi" in key:
            key = "adhi"
        if "bhadra" in key:
            key = "bhadra"
        if "hamsa" in key or "hansa" in key:
            key = "hamsa"
        if "ruchaka" in key:
            key = "ruchaka"
        if "malavya" in key:
            key = "malavya"
        if "sasa" in key or "shasha" in key:
            key = "sasa"
        if "kamala" in key:
            key = "kamala"
        if "vapi" in key:
            key = "vapi"
        if "gola" in key:
            key = "gola"
        if "yupa" in key:
            key = "yupa"
        if "shara" in key and "arrow" in original_name.lower():
            key = "shara"
        if "shakti" in key:
            key = "shakti"
        if "danda" in key:
            key = "danda"
        if "nauka" in key:
            key = "nauka"
        if "koota" in key:
            key = "koota"
        if "chatra" in key:
            key = "chatra"
        if "chapa" in key:
            key = "chapa"
        if "ardhachandra" in key:
            key = "ardhachandra"
        if "chakra" in key:
            key = "chakra"
        if "samudra" in key:
            key = "samudra"
        if "gola" in key:
            key = "gola"
        if "yuga" in key:
            key = "yuga"
        if "sula" in key:
            key = "sula"
        if "kedara" in key:
            key = "kedara"
        if "pasha" in key:
            key = "pasha"
        if "damini" in key or "veena" in key:
            key = "damini"  # or veena

        if "rajju" in key:
            key = "rajju"
        if "musala" in key:
            key = "musala"
        if "nala" in key:
            key = "nala"

        if "mala" in key and "nabhasa" in category:
            key = "mala"

        # Specific Logic fixes
        if "harihara" in key:
            key = "harihara"
        elif "brahma" in key:
            key = "brahma"

        if "shiva" in key and "nitya" not in key:
            key = "shiva"

        # Named yogas with "Yoga" suffix - map to base names
        if "parvata" in key:
            key = "parvata"
        if "shankha" in key:
            key = "shankha"
        if "kalpadruma" in key or "kalpa" in key and "druma" in key:
            key = "kalpadruma"
        if "parijata" in key:
            key = "kalpadruma"  # Alternate name
        if "daridra" in key:
            key = "daridra"
        if "gajakesari" in key:
            key = "gajakesari"
        if "sunapha" in key:
            key = "sunapha"
        if "anapha" in key:
            key = "anapha"
        if "durdhara" in key or "durudhara" in key:
            key = "durdhara"
        if "amala" in key:
            key = "amala"
        if "chamara" in key:
            key = "chamara"
        if "chatussagara" in key:
            key = "chatussagara"
        if "neechabhanga" in key:
            key = "neechabhanga"
        if "viparita" in key and "raja" in key:
            key = "viparitarajayoga"
        if key == "haritrimurti" or (
            key == "hari" and "trimurti" in original_name.lower()
        ):
            key = "hari"
        if key == "harayoga" or "hara" in key:
            if "harihara" not in key:
                key = "hara"

        # Lunar yogas
        if "vesi" in key or "veshi" in key:
            key = "vesi"
        if "vosi" in key or "vashi" in key:
            key = "vosi"
        if "ubhayachari" in key:
            key = "ubhayachari"

        if "ruchaka" in key:
            key = "ruchaka"
        if "bhadra" in key:
            key = "bhadra"
        if "hamsa" in key:
            key = "hamsa"
        if "malavya" in key:
            key = "malavya"
        if "sasa" in key:
            key = "sasa"

        if "mridanga" in key:
            key = "mridanga"
        if "sreemanta" in key:
            key = "sreemanta"
        if "koteswara" in key:
            key = "koteswara"
        if "garuda" in key:
            key = "garuda"
        if "gandharva" in key:
            key = "gandharva"
        if "mahabhagya" in key:
            key = "mahabhagya"
        if "khadga" in key:
            key = "khadga"
        if "pushkala" in key:
            key = "pushkala"
        if "rajalakshana" in key:
            key = "rajalakshana"
        if "lakshmi" in key and "yoga" in original_name.lower():
            key = "lakshmi"

        if "aputra" in key:
            key = "aputra"
        if "bhraat" in key:
            key = "bhraatruvriddhi"
        if "jaiminirajayoga" in key:
            key = "jaiminirajayoga"
        if "poornargala" in key:
            key = "poornargala"
        if "tripadargala" in key:
            key = "tripadargala"
        if "ardhargala" in key:
            key = "ardhargala"
        if "padargala" in key:
            key = "padargala"
        if "kemadruma" in key:
            key = "kemadruma"

        # New yoga alias mappings
        if "chandramangala" in key or ("chandra" in key and "mangala" in key):
            key = "chandramangala"
        if "guruchandra" in key or (
            "guru" in key and "chandra" in key and "mangala" not in key
        ):
            key = "guruchandra"
        if "harsha" in key and "viparita" not in key and "harshana" not in key:
            key = "harsha"
        if "bahuvidya" in key or ("bahu" in key and "vidya" in key):
            key = "bahuvidya"
        if "dhenu" in key:
            key = "dhenu"
        if "gada" in key and "mace" in original_name.lower():
            key = "gada"
        if "koteswara" in key or "koteeswara" in key:
            key = "koteswara"
        if "sreemanta" in key or "shreemanta" in key:
            key = "sreemanta"

        # Nitya Yoga mappings - handle "XYZ Yoga" -> "xyz" variations
        if "vishkumbha" in key:
            key = "vishkumbha"
        if "priti" in key or "preeti" in key:
            key = "priti"
        if "ayushman" in key:
            key = "ayushman"
        if "saubhagya" in key:
            key = "saubhagya"
        if "shobhana" in key:
            key = "shobhana"
        if "atiganda" in key:
            key = "atiganda"
        if "sukarma" in key:
            key = "sukarma"
        if "dhriti" in key or "diriti" in key:
            key = "dhriti"
        if "shoola" in key or "shool" in key:
            key = "shoola"
        if "ganda" in key and "ati" not in key:
            key = "ganda"
        if "vriddhi" in key:
            key = "vriddhi"
        if "dhruva" in key:
            key = "dhruva"
        if "vyaghata" in key:
            key = "vyaghata"
        if "harshana" in key:
            key = "harshana"
        if (
            "vajra" in key
            and "nitya" in key.lower()
            or "vajra" in key
            and "nitya" in original_name.lower()
        ):
            key = "vajra_nitya"
        if "siddhi" in key:
            key = "siddhi"
        if "vyatipata" in key:
            key = "vyatipata"
        if "variyan" in key:
            key = "variyan"
        if "parigha" in key:
            key = "parigha"
        if "shiva" in key and "nitya" in original_name.lower():
            key = "shiva_nitya"
        if "siddha" in key and "nitya" in original_name.lower():
            key = "siddha_nitya"
        if "sadhya" in key:
            key = "sadhya"
        if "shubha" in key:
            key = "shubha"
        if "shukla" in key:
            key = "shukla"
        if "brahma" in key and "nitya" in original_name.lower():
            key = "brahma_nitya"
        if "indra" in key and "nitya" in original_name.lower():
            key = "indra_nitya"
        if key == "indra" and "Indra" in original_name:
            key = "indra_nitya"
        if "vaidhriti" in key:
            key = "vaidhriti"

        # Other remaining yogas
        if "vishnu" in key:
            key = "vishnu"
        if "koorma" in key or "kurma" in key:
            key = "koorma"
        if "chatussagara" in key:
            key = "chatussagara"
        if "yogada" in key:
            key = "yogada"
        if "gulika" in key:
            key = "gulika"
        if "kalanidhi" in key:
            key = "kalanidhi"
        if "sanyasa" in key or "sannyasa" in key or "pravrajya" in key:
            key = "sanyasa"
        if "vanchana" in key or "chora" in key:
            key = "vanchana"
        if "subhargala" in key:
            key = "subhargala"
        if "parivartana" in key:
            key = "parivartana"

        # Additional yoga alias mappings for remaining short entries
        if "pushkala" in key:
            key = "pushkala"
        if "sreemanta" in key or "srimanta" in key:
            key = "sreemanta"
        if "akamk" in key or ("ak" in key and "amk" in key):
            key = "akamk_rajayoga"
        if "atmakaraka" in key and "amatyakaraka" in key:
            key = "akamk_rajayoga"

        # New Rectification Aliases
        if "kahala" in key:
            key = "kahala_parashari"  # Default to Parashari as it is the Raja Yoga
        if "shakra" in key:
            key = "shakra"
        if "asubha" in key:
            key = "asubha"
        if "bheri" in key:
            key = "bheri"
        if "sarada" in key:
            key = "sarada"
        if "kusuma" in key:
            key = "kusuma"
        if "adhana" in key:
            key = "adhana"
        if "lagnadhi" in key or (
            "lagna" in key and "adhi" in key and "chandra" not in key
        ):
            key = "lagnadhi"
        if "rajalakshana" in key or "rajalaksana" in key:
            key = "rajalakshana"
        if "koteswara" in key or "koteeswara" in key:
            key = "koteswara"
        if "vimala" in key and "viparita" not in key:
            key = "vimala"
        if "adhi" in key and (
            "chandradhi" in key or "chandra" in original_name.lower()
        ):
            key = "adhi_chandradhi"
        if "lagnaadhi" in key or "lagna-adhi" in original_name.lower():
            key = "adhi_chandradhi"
        if "vesi" in key or "vashi" in key:
            key = "vesi"
        if "vasi" in key:
            key = "vosi"  # Vasi is Vosi variant
        if "vasumathi" in key or "vasumati" in key:
            key = "vasumatiya"

        # Moon-Venus often comes without "Yoga" suffix
        if "moon" in key and "venus" in key:
            key = "yukta"
            print(f"DEBUG: Found Moon-Venus. Key set to {key}.")

        if "moonvenus" in key:
            key = "yukta"

        if "dhana" in key:
            if "2" in rule_text and "11" in rule_text:
                key = "mahadhana"
                print(f"DEBUG: Found Maha Dhana. Key set to {key}.")

        if "unnamed" in key:
            print(f"DEBUG: Checking Unnamed: {original_name} rule={rule_lower}")
            if (
                "agriculture" in yoga.get("description", "").lower()
                or "agriculture" in original_name.lower()
            ):
                key = "karakamsa_agriculture"
            elif "2nd" in rule_lower and "4th" in rule_lower and "5th" in rule_lower:
                key = "jaiminirajayoga"
            elif "3rd" in rule_lower and "6th" in rule_lower and "equal" in rule_lower:
                # Matched 'equal or joined by malefics'
                # Previously mapped to karakamsa/agriculture, but 3rd/6th malefics is Senadhipa/Karakamsa Agriculture.
                key = "karakamsa_agriculture"
            elif (
                "agriculture" in yoga.get("description", "").lower()
                or "agriculture" in original_name.lower()
            ):
                key = "karakamsa_agriculture"
            elif "2nd" in rule_lower and "4th" in rule_lower and "5th" in rule_lower:
                key = "jaiminirajayoga"
            elif "3rd" in rule_lower and "6th" in rule_lower and "equal" in rule_lower:
                key = "karakamsa_agriculture"
            elif (
                "9th" in rule_lower
                and "karakamsa" in rule_lower
                and ("guru" in rule_lower or "jupiter" in rule_lower)
            ):
                key = "karakamsa_landlord"

        # New authentic keys
        if "manipravala" in key:
            key = "manipravala"
        if "senapathi" in key or "senadhipa" in key:
            key = "senadhipa"
        if "amatya" in key:
            key = "amatya"
        if "matsya" in key:
            key = "matsya"
        if "koorma" in key:
            key = "koorma"
        if "arudha" in key and "11" in rule_text:
            key = "arudha_wealth"
        if "wealth" in key and "al" in key:
            key = "arudha_wealth"
        if "upapada" in key:
            key = "upapada_happy"

        # --- ENGLISH TO VEDIC MAPPINGS (AGGRESSIVE) ---
        if "wealth" in key and "arudha" not in key and "dhana" not in key:
            if "great" in key or "maha" in key:
                key = "mahadhana"
            else:
                key = "dhana_generic"

        if "poverty" in key and "daridra" not in key:
            key = "daridra"
        if "king" in key or "royal" in key:
            key = "rajayoga_generic"
        if "vehicle" in key:
            key = "karakamsa_4th"
        if "conflict" in key:
            key = "sanghataka"
        if "bird" in key and "vihaga" not in key:
            key = "vihaga"
        if "rope" in key and "rajju" not in key:
            key = "rajju"
        if "serpent" in key and "sarpa" not in key:
            key = "sarpa"
        if "mace" in key and "gada" not in key:
            key = "gada"
        if "cart" in key and "sakata" not in key:
            key = "sakata"
        if "mountain" in key and "shringataka" not in key:
            key = "shringataka"
        if "shringataka" in key or "mountain peak" in original_name.lower():
            key = "shringataka"
        if "plough" in key and "hala" not in key:
            key = "hala"
        if "thunderbolt" in key and "vajra" not in key:
            key = "vajra_nabhasa"
        if "vajra" in key and (
            "akriti" in original_name.lower() or "thunderbolt" in original_name.lower()
        ):
            key = "vajra_nabhasa"
        if "vihaga" in key or "bird" in original_name.lower():
            key = "vihaga"
        if "siddha" in key and "nitya" not in key.lower() and "siddhi" not in key:
            key = "siddha_yoga"
        if "dhenu" in key or "cow" in original_name.lower():
            key = "dhenu"
        if "dhurdhua" in key or "durudhura" in key or "dhurd" in key:
            key = "durdhara"
        if "3rdfromkarakamsa" in key or (
            "3rd" in original_name.lower() and "karakamsa" in original_name.lower()
        ):
            key = "karakamsa 3rd"
        if "7thfromkarakamsa" in key or (
            "7th" in original_name.lower() and "karakamsa" in original_name.lower()
        ):
            key = "karakamsa 7th"
        if (
            "karakamsa" in key
            and "lagna" in original_name.lower()
            and "results" in original_name.lower()
        ):
            key = "karakamsa"
        if "reputation" in key and "al" in original_name.lower():
            key = "arudha_reputation"
        if "kevala" in key:
            key = "kevala"
        if "barley" in key and "yava" not in key:
            key = "yava"
        if "garland" in key and "mala" not in key:
            key = "mala"
        if "stepwell" in key and "vapi" not in key:
            key = "vapi"
        if "staff" in key and "danda" not in key:
            key = "danda"
        if "sphere" in key and "gola" not in key:
            key = "gola"
        if "pair" in key and "yuga" not in key:
            key = "yuga"
        if "trident" in key and "sula" not in key:
            key = "sula"
        if "field" in key and "kedara" not in key:
            key = "kedara"
        if "noose" in key and "pasha" not in key:
            key = "pasha"
        if "sword" in key and "khadga" not in key:
            key = "khadga"
        if "arrow" in key and "shara" not in key:
            key = "shara"
        if "veena" in key:
            key = "veena"
        if "vapi" in key:
            key = "vapi"

        # Specific User Request Mappings
        if "educational" in key and "teacher" in key:
            key = "jupiter mercury venus"  # Saraswati
        if "saraswati" in key and "nadi" in key:
            key = "mercury jupiter"  # Saraswati (Nadi 2 planet)
        if "respectable" in key and "intelligent" in key:
            key = "mercury sun venus"
        if "nasty" in key and "artist" in key:
            key = "mercury moon venus"
        if "intelligent" in key and "calculate" in key:
            key = "mars mercury venus"

        # User Provided Nadi overrides (Explicit String Matching)
        if "life" in key and "power" in key:
            key = "sun mars jupiter"
        if "egoism" in key and "control" in key:
            key = "panchagraha_mars_rahu"  # Custom handling needed or closest 3-planet?
        if "wealth" in key and "extraction" in key:
            key = "arudha benefic 11"
        if "handicapped" in key and "wife" in key:
            key = "panchagraha_mars_moon"
        if "marriage" in key and "abroad" in key:
            key = "panchagraha_venus_saturn"
        if "master" in key and "dictator" in key:
            key = "chatur_mars_rahu"  # 4 planets
        if "good" in key and "family" in key:
            key = "sun moon venus"
        if "courageous" in key and "health" in key:
            key = "sun mars venus"
        if "rupture" in key and "husband" in key:
            key = "mercury sun venus"
        if "educated" in key and "wife" in key:
            key = "sun jupiter venus"
        if "career" in key and "wife" in key:
            key = "sun saturn venus"
        if "fortune" in key and "naga" in key:
            key = "sun rahu venus"
        if "orthopaedic" in key:
            key = "sun ketu venus"
        if "capricious" in key and "travel" in key:
            key = "sun moon venus"
        if "artistic" in key and "accusation" in key:
            key = "moon mars venus"
        if "intuitive" in key and "discord" in key:
            key = "mercury moon venus"
        if "capricious" in key and "guide" in key:
            key = "moon jupiter venus"
        # "Good Natured Distant Career"
        if "distant" in key and "career" in key:
            key = "moon saturn venus"
        if "suicide" in key:
            key = "moon rahu venus"
        if "divine" in key and "capricious" in key:
            key = "moon ketu venus"
        if "stylish" in key and "short-tempered" in key:
            key = "sun mars venus"
        if "hasty" in key and "courage" in key:
            key = "moon mars venus"
        if "perseverant" in key and "intelligent" in key:
            key = "mars mercury venus"
        if "dictatorship" in key and "admin" in key:
            key = "mars jupiter venus"
        if "hard-working" in key and "desperation" in key:
            key = "mars saturn venus"
        if "good" in key and "hasty" in key:
            key = "mars rahu venus"
        if "swallow" in key and "anger" in key:
            key = "mars ketu venus"
        if "intelligent" in key and "business" in key:
            key = "mercury saturn venus"
        if "secret" in key and "affairs" in key:
            key = "mercury rahu venus"
        if "bluff" in key and "master" in key:
            key = "mercury ketu venus"
        if "pious" in key and "attractive" in key:
            key = "sun jupiter venus"
        if "respectable" in key and "travel" in key:
            key = "moon jupiter venus"
        if "proud" in key and "obedient" in key:
            key = "mars jupiter venus"
        if "awaiting" in key:
            key = "jupiter mercury venus"
        if "educated" in key and "righteous" in key:
            key = "jupiter saturn venus"
        if "questionable" in key and "greed" in key:
            key = "jupiter rahu venus"
        if "renunciate" in key:
            key = "jupiter ketu venus"
        # -----------------------------------------------

        # Specific Jaimini / Named checks
        if "dhenu" in key:
            key = "dhenu"
            print(
                f"DEBUG: Found Dhenu. Key set to {key}. Dict has it? {key in ENRICHED_DATA}"
            )

        if "tara" in key and "lagna" in key:
            if "nirdhana" in key or "poverty" in key:
                key = "taralagna_nirdhana"
            else:
                key = "taralagna_dhana"

        if "divya" in key and "lagna" in key:
            key = "divyalagna_raja"
        if "hora" in key and "lagna" in key:
            key = "horalagna_raja"
        if "manipravala" in key:
            key = "manipravala"
        if "senapathi" in key or "senadhipa" in key:
            key = "senadhipa"
        if "amatya" in key:
            key = "amatya"
        if "matsya" in key:
            key = "matsya"
        if "koorma" in key:
            key = "koorma"
        if "arudha" in key and "11th" in rule_text:
            key = "arudha_wealth"
        if "wealth" in key and "al" in key:
            key = "arudha_wealth"
        if "upapada" in key:
            key = "upapada_happy"
        if "karakamsa" in key and "4th" in key:
            key = "karakamsa_4th"
        if "karakamsa" in key and "9th" in key:
            key = "karakamsa_9th"

        # Specific Jaimini checks (Legacy)
        if "karakamsa" in key and "12th" in key:
            key = "karakamsa 12th"
        if "karakamsa" in key and "2nd" in key:
            key = "karakamsa 2nd"

        # 3. Disambiguation
        if key == "vajra":
            if "nabhasa" in category or "akriti" in category:
                key = "vajra_nabhasa"
            else:
                key = "vajra"

        if key == "brahma":
            if "nitya" in category:
                key = "brahma_nitya"
            elif "trimurti" in category or "trimurti" in original_name.lower():
                key = "brahma"

        # 4. Dictionary Lookup
        if key in ENRICHED_DATA:
            data = ENRICHED_DATA[key]
            yoga["description"] = data["description"]
            if "rule" in data:
                yoga["rule"] = data["rule"]
            if "name" in data and (
                "unnamed" in original_name.lower()
                or "yoga name" in original_name.lower()
            ):
                yoga["name"] = data["name"]
            enriched_count += 1

        # 5. Fallback: Nadi Rule Matching & Synthesis
        elif "nadi" in yoga.get("system", "").lower() or "+" in rule_text:
            planets = extract_planets_from_rule(rule_text)
            if planets:
                nadi_key = " ".join(planets)
                if nadi_key in NADI_DATA:
                    data = NADI_DATA[nadi_key]
                    original_desc = yoga.get("description", "")
                    # Prioritize NADI_DATA if original is weak
                    if len(original_desc) < len(data["description"]):
                        yoga["description"] = data["description"]
                        if len(rule_text) < 20:
                            yoga["rule"] = data["rule"]
                        # Standardize name for Nadi entries if unnamed
                        if "unnamed" in original_name.lower():
                            yoga["name"] = data["name"]
                        enriched_count += 1
                else:
                    # Dynamically synthesize detailed description if short
                    current_desc = yoga.get("description", "")
                    new_desc = synthesize_nadi_description(planets, current_desc)
                    if new_desc != current_desc:
                        yoga["description"] = new_desc
                        enriched_count += 1

        if "source_files" in yoga:
            del yoga["source_files"]

        final_yogas.append(yoga)

    # Post-Enrichment Deduplication
    unique_yogas = {}

    # --- Ensure Mandatory BPHS Yogas are Present ---
    mandatory_keys = [
        "kahala_parashari",
        "shakra",
        "asubha",
        "bheri",
        "sarada",
        "kusuma",
        "adhana",
        "lagnadhi",
    ]
    current_names = {y.get("name", "") for y in yogas}

    for m_key in mandatory_keys:
        if m_key in ENRICHED_DATA:
            m_data = ENRICHED_DATA[m_key]
            m_name = m_data["name"]

            # Simple check: if exact name not in list, add it
            if m_name not in current_names:
                print(f"Appended missing yoga: {m_name}")
                yogas.append(
                    {
                        "name": m_name,
                        "category": "Classical/BPHS",
                        "system": "Parashara",
                        "description": m_data["description"],
                        "rule": m_data["rule"],
                    }
                )
                enriched_count += 1

    final_yogas = yogas

    # === COMPREHENSIVE ENGLISH NAME FILTERING ===
    # Remove entries with descriptive English names that are NOT authentic Vedic yoga names
    english_name_keywords = [
        # Descriptive English phrases from the report
        "Career Wife",
        "Bluff Master",
        "Artistic",
        "Accusations",
        "Beautiful Hasty",
        "Capricious",
        "Divine",
        "Guide",
        "Travel",
        "Courageous Wife",
        "Dictatorship",
        "Admin",
        "Educated Wife",
        "Educated Righteous",
        "Educational Teacher",
        "Egoism Control",
        "Fortune Naga",
        "Good Family Background",
        "Good Name",
        "Good Natured",
        "Handicapped Wife",
        "Hard-Working",
        "Desperation",
        "Intelligent Business",
        "Intelligent Calculate",
        "Intelligent Calculative",
        "Intelligent Perseverant",
        "Intuitive Discord",
        "Life + Power",
        "Marriage After",
        "Master/Dictator",
        "Miserly/Purity",
        "Moksha Karma",
        "Non-Concordant",
        "Suicide",
        "Orthopaedic",
        "Debility",
        "Pious Attractive",
        "Proud Obedient",
        "Questionable Greed",
        "Respect Elders",
        "Respectable Intelligent",
        "Respectable Travel",
        "Royal Yogas",
        "Rupture Husband",
        "Short-Tempered",
        "Stylish",
        "Swallows Anger",
        "Wealth Extraction",
        "Wealth from AL",
        "Awaiting Opportunities",
        "Secret Affairs",
        "Nasty-Minded",
        # Generic patterns
        "3-Planet",
        "Multi-Planet",
        "Unnamed",
        "(Unnamed",
    ]

    # Generic planet name patterns to filter out
    generic_patterns = [
        "Moon-",
        "Sun-",
        "Mars-",
        "Mercury-",
        "Jupiter-",
        "Venus-",
        "Saturn-",
        "Rahu-",
        "Ketu-",
        "Surya-",
        "Chandra-",
        "Mangala-",
        "Budha-",
        "Guru-",
        "Shukra-",
        "Shani-",
    ]

    # Authentic Vedic names to KEEP (whitelist)
    authentic_names = [
        # Special two-planet yogas
        "Chandra-Mangala",
        "Guru-Mangala",
        "Bhrigu-Mangala",
        "Agni-Maruta",
        "Guru-Chandal",
        "Dharma-Karma",
        "Lakshmi-Narayana",
        # Nabhasa yogas (false positives - these are authentic despite English translations)
        "Gada",
        "Sakata",
        "Vihaga",
        "Shringataka",
        "Hala",
        "Vajra",
        "Yava",
        "Kamala",
        "Mala",
        "Sarpa",
        "Rajju",
        "Nala",
        "Damini",
        "Pasha",
        "Kedara",
        "Shula",
        "Yuga",
        # Authentic yogas with English keywords in report
        "Sukarma",
        "Gulika",
        "Sarpa Dosha",
        "Dharma Karmadhipati",
        "Dharma-Karmadhipati",
        "Daridra",
        "Karma Bhanga",
        "Adhana",
    ]

    for y in final_yogas:
        n = y.get("name", "").strip()
        key = n.lower()

        if not n:
            continue  # Skip empty names

        # Check if this is an authentic name we should KEEP
        is_authentic = any(auth.lower() in n.lower() for auth in authentic_names)

        # Check if name contains English keywords to REMOVE
        has_english_keyword = any(
            kw.lower() in n.lower() for kw in english_name_keywords
        )

        # Check for generic "Planet1-Planet2 Yoga" patterns
        is_generic_planet = False
        for pattern in generic_patterns:
            if pattern in n and "Yoga" in n:
                if not is_authentic:
                    is_generic_planet = True
                    break

        # Filter decision: Skip if has English keywords or is generic (unless authenticated)
        if (has_english_keyword or is_generic_planet) and not is_authentic:
            continue  # Skip this entry

        if key in unique_yogas:
            old = unique_yogas[key]
            # Keep the longer description
            if len(y.get("description", "")) > len(old.get("description", "")):
                unique_yogas[key] = y
        else:
            if n:  # Skip empty names
                unique_yogas[key] = y

    final_yogas = list(unique_yogas.values())

    return final_yogas, enriched_count


def main():
    # Cross-platform path resolution - use script location to find project root
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(script_dir)  # Go up from tools/ to project root
    json_path = os.path.join(root, "all_yogas_cleaned.json")  # Input file
    output_path = os.path.join(root, "all_yogas_cleaned.json")  # Output (same file)

    yogas = load_yogas(json_path)
    print(f"Loaded {len(yogas)} yogas.")

    final_yogas, count = enrich_data(yogas)
    print(f"Enriched/Added/Cleaned {count} entries.")

    save_yogas(output_path, final_yogas)
    print(f"Saved enriched JSON to {output_path}.")


if __name__ == "__main__":
    main()
