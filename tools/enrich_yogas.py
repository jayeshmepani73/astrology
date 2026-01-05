
import json
import os
import re

# Comprehensive Data Dictionaries - DEEP RESEARCH UPDATE
ENRICHED_DATA = {
    # --- Special Named Yogas (Overrides) ---
    "yukta": {
        "name": "Yukta Yoga",
        "description": "Yukta Yoga is formed by the conjunction of Moon and Venus. The native is charming, artistic, and blessed with beauty and comfort. They enjoy life's pleasures, have a refined sensibility, and are generally fortunate in romance and social life. This is an auspicious combination for wealth through public dealings or arts.",
        "rule": "Conjunction of Moon and Venus"
    },
    # --- Nabhasa Yogas (Akriti - Diagrammatical) ---
    "gada": {
        "description": "Gada Yoga ('Mace') is an Akriti Nabhasa Yoga formed when all planets occupy two adjacent Kendras (1st and 4th, 4th and 7th, etc.). Natives are strong, determined, and mentally balanced. They are wealthy, capable in religious rites, skillful in scriptures and music, and generally live a prosperous life dedicated to higher pursuits. They possess a protective and commanding presence.",
        "rule": "All planets occupy two adjacent Kendras."
    },
    "sakata": {
        "description": "Sakata Yoga ('Cart') is an Akriti Nabhasa Yoga formed when all planets are in the 1st and 7th houses. Natives may face significant life fluctuations, resilience issues, or financial instability ('wheel of fortune'). They might engage in transport trades, hard labor, or travel-heavy professions. Relationships may be stressed due to the opposition of planetary forces.",
        "rule": "All planets occupy the 1st and 7th houses (Lagna and Descendant) only."
    },
    "vihaga": {
        "description": "Vihaga Yoga ('Bird') is an Akriti Nabhasa Yoga where all planets are in the 4th and 10th houses. Natives have a restless, wandering spirit and are fond of roaming. They may work as messengers, pilots, or wanderers. They can be prone to disputes or shameless behavior and generally lead a nomadic or unsettled life, constantly seeking new horizons.",
        "rule": "All planets occupy the 4th and 10th houses only."
    },
    "shringataka": {
        "description": "Shringataka Yoga ('Mountain Peak' or 'Horn') is an Akriti Nabhasa Yoga where all planets occupy the Trikonas (1, 5, 9). Natives are blessed with noble spouses, wealth, and happiness. They are often natural leaders, courageous, and dear to authority figures (kings). The formation resembles a mountain peak, giving them stability and high status.",
        "rule": "All planets occupy the Trikonas (1st, 5th, 9th houses)."
    },
    "hala": {
        "description": "Hala Yoga ('Plough') is an Akriti Nabhasa Yoga formed when planets occupy trines from a house other than Lagna (e.g., 2, 6, 10). Natives are often agriculturists, land-owners, or managers of resources. They are wealthy but their life is restricted to their routine or land. They may be gluttonous or liked by friends, grounded in material reality.",
        "rule": "All planets occupy triangular houses other than the 1/5/9 set (e.g., 2, 6, 10)."
    },
    "vajra_nabhasa": {
        "description": "Vajra Yoga ('Thunderbolt') is an Akriti Nabhasa Yoga where benefics occupy 1st and 7th, and malefics occupy 4th and 10th. Natives are brave, handsome, and happy in early and late life, but may face challenges or lack of desire in the middle. They are resilient like a diamond but may suffer from internal contradictions.",
        "rule": "Benefics in 1st and 7th; Malefics in 4th and 10th houses."
    },
    "yava": {
        "description": "Yava Yoga ('Barley') is an Akriti Nabhasa Yoga where malefics occupy 1st and 7th, and benefics occupy 4th and 10th. Natives observe fasts, perform auspicious acts, are happy, wealthy, and have good sons. Success often peaks in mid-life. They are charitable and firm in disposition.",
        "rule": "Malefics in 1st and 7th; Benefics in 4th and 10th houses."
    },
    "kamala": {
        "description": "Kamala Yoga ('Lotus') is an Akriti Nabhasa Yoga where all planets occupy the four Kendras. Natives are highly virtuous, long-lived, famous, and command respect like a king. They are pure in heart and deed, enjoying wide renown and administrative capability. Their presence is graceful and commanding.",
        "rule": "All planets occupy the four Kendras (1st, 4th, 7th, 10th)."
    },
    "vapi": {
        "description": "Vapi Yoga ('Stepwell') is an Akriti Nabhasa Yoga where all planets occupy Panapharas (2,5,8,11) or Apoklimas (3,6,9,12). Natives are skilled in accumulating wealth, enjoy lasting happiness, and are free from eye troubles. They hoard money and are capable custodians, providing depth and sustenance to others.",
        "rule": "All planets occupy signs other than angles (Kendras)."
    },
    "yupa": {
        "description": "Yupa Yoga ('Sacrificial Post') is an Akriti Nabhasa Yoga where all planets occupy four continuous houses starting from Lagna. Natives are spiritually learned, perform sacrifices/rituals, are self-controlled, and distinct in their virtues. They uphold dharma and tradition.",
        "rule": "All planets occupy four continuous houses starting from the Lagna."
    },
    "shara": {
        "description": "Shara Yoga ('Arrow') is an Akriti Nabhasa Yoga where all planets occupy four continuous houses starting from the 4th house. Natives are skilled in manufacturing (traditionally arrows), can be cruel or sharp-tongued, and may be prone to conflict. They are focused on career and partnerships.",
        "rule": "All planets occupy four continuous houses starting from the 4th house."
    },
    "shakti": {
        "description": "Shakti Yoga ('Power' or 'Spear') is an Akriti Nabhasa Yoga where all planets occupy four continuous houses starting from the 7th house. Natives may be poor, lazy, or unhappy, but can be long-lived and skilled in war or conflict. They struggle for wealth but possess endurance.",
        "rule": "All planets occupy four continuous houses starting from the 7th house."
    },
    "danda": {
        "description": "Danda Yoga ('Staff') is an Akriti Nabhasa Yoga where all planets occupy four continuous houses starting from the 10th house. Natives may be separated from their families, facing servitude or lack of independence. However, they may be spiritually inclined or disciplined workers.",
        "rule": "All planets occupy four continuous houses starting from the 10th house."
    },
    "nauka": {
        "description": "Nauka Yoga ('Boat') is an Akriti Nabhasa Yoga formed when all planets occupy the seven houses from Lagna continuously. Natives rely on water-related livelihoods, trade, or transport. They are wealthy but may be miserly or greedy, navigating the waters of commerce effectively.",
        "rule": "All planets occupy the seven houses from Lagna consecutively (1-7)."
    },
    "koota": {
        "description": "Koota Yoga ('Fort') is an Akriti Nabhasa Yoga where all planets occupy the seven houses from the 4th house continuously. Natives may be untruthful, jailers or living in fortresses/hills, and possibly poor. They are guarded and secretive.",
        "rule": "All planets occupy the seven houses from the 4th house consecutively."
    },
    "chatra": {
        "description": "Chatra Yoga ('Umbrella') is an Akriti Nabhasa Yoga where all planets occupy the seven houses from the 7th house continuously. Natives help their kin, are kind, dear to kings, and enjoy a long, happy life. They provide protection and shelter to others.",
        "rule": "All planets occupy the seven houses from the 7th house consecutively."
    },
    "chapa": {
        "description": "Chapa Yoga ('Bow') is an Akriti Nabhasa Yoga where all planets occupy the seven houses from the 10th house continuously. Natives may be skilled in stealth, keeping secrets, or wandering. They can be brave but unpredictable.",
        "rule": "All planets occupy the seven houses from the 10th house consecutively."
    },
    "ardhachandra": {
        "description": "Ardhachandra Yoga ('Half Moon') is an Akriti Nabhasa Yoga where all planets occupy seven continuous houses starting from a Panaphara or Apoklima. Natives are leaders of armies, splendid, strong, and honored by kings. They have a magnetic personality and command respect.",
        "rule": "All planets occupy seven continuous houses starting from a non-Kendra house."
    },
    "chakra": {
        "description": "Chakra Yoga ('Wheel') is an Akriti Nabhasa Yoga where all planets occupy six alternate houses starting from Lagna (odd houses). Natives become emperors or highly revered leaders, wearing symbols of authority. They have a commanding, royal presence.",
        "rule": "All planets occupy six alternate signs commencing from the Lagna."
    },
    "samudra": {
        "description": "Samudra Yoga ('Ocean') is an Akriti Nabhasa Yoga where all planets occupy six alternate houses starting from the 2nd (even houses). Natives are wealthy, possess gems and stones, are popular, and enjoy pleasures. They are emotionally deep and universally liked.",
        "rule": "All planets occupy six alternate signs commencing from the 2nd house."
    },

    # --- Nabhasa Yogas (Sankhya - Numerical) ---
    "gola": {
        "description": "Gola Yoga ('Sphere') is a Sankhya Nabhasa Yoga formed when all planets occupy only one sign. Natives are destitute, indolent, short-lived, and devoid of relatives and wealth. They may rely on others for support and lack direction.",
        "rule": "All planets occupy only one sign."
    },
    "yuga": {
        "description": "Yuga Yoga ('Pair') is a Sankhya Nabhasa Yoga formed when all planets occupy only two signs. It suggests a life of struggle, contradictory values, and social alienation. Natives may be heretical or devoid of wealth.",
        "rule": "All planets occupy only two signs."
    },
    "sula": {
        "description": "Sula Yoga ('Trident') is a Sankhya Nabhasa Yoga formed when all planets occupy only three signs. Natives are sharp, aggressive, often lazy or devoid of wealth, but can be brave in battles or confrontations. They have a piercing intellect.",
        "rule": "All planets occupy only three signs."
    },
    "kedara": {
        "description": "Kedara Yoga ('Field') is a Sankhya Nabhasa Yoga formed when all planets occupy only four signs. These individuals are helpful, truthful, and often wealthy through agriculture or land ownership. They are grounded and productive.",
        "rule": "All planets occupy only four signs."
    },
    "pasha": {
        "description": "Pasha Yoga ('Noose') is a Sankhya Nabhasa Yoga formed when all planets occupy only five signs. Natives are talkative, skillful, and have many servants or followers, but may face imprisonment or restricting emotional bonds.",
        "rule": "All planets occupy only five signs."
    },
    "damini": {
        "description": "Damini Yoga ('Garland') is a Sankhya Nabhasa Yoga formed when all planets occupy only six signs. Natives are helpful, wealthy in livestock or assets, famous, and enjoy many pleasures. They are generous and well-liked.",
        "rule": "All planets occupy only six signs."
    },
    "veena": {
        "description": "Veena Yoga ('Lute') is a Sankhya Nabhasa Yoga formed when all planets occupy seven signs. Natives are fond of music and fine arts, wealthy, happy, learned, and friendly. They are culturally refined and skilled.",
        "rule": "All seven planets occupy seven distinct signs."
    },

    # --- Nabhasa Yogas (Asraya - Positional) ---
    "rajju": {
        "description": "Rajju Yoga ('Rope') is an Asraya Nabhasa Yoga formed when all planets occupy Movable (Chara) signs. Natives are fond of travel, ambitious, and charming, but may exhibit restlessness or cruelty. They traverse many lands and seek to expand their horizons constantly.",
        "rule": "All seven classical planets occupy Movable signs (Aries, Cancer, Libra, Capricorn)."
    },
    "musala": {
        "description": "Musala Yoga ('Pestle') is an Asraya Nabhasa Yoga formed when all planets occupy Fixed (Sthira) signs. Individuals are stable, determined, trustworthy, and firm in their convictions. They accumulate wealth, are honored by authority, and enjoy family happiness.",
        "rule": "All seven classical planets occupy Fixed signs (Taurus, Leo, Scorpio, Aquarius)."
    },
    "nala": {
        "description": "Nala Yoga ('Reed') is an Asraya Nabhasa Yoga formed when all planets occupy Dual (Mutable) signs. Natives are versatile, adaptable, and skillful. They are helpful to relatives and generally charming, though their fortunes may vary.",
        "rule": "All seven classical planets occupy Dual signs (Gemini, Virgo, Sagittarius, Pisces)."
    },

    # --- Nabhasa Yogas (Dala - Bilateral) ---
    "mala": {
        "description": "Mala Yoga ('Garland') is a Dala Nabhasa Yoga formed when only benefic planets occupy the Kendras. This yoga confers a life of splendor, luxury, and happiness. The native is virtuous, respected, and enjoys good food, clothes, and vehicles.",
        "rule": "Benefics (Mercury, Jupiter, Venus, Moon) in Kendras; no Malefics in Kendras."
    },
    "sarpa": {
        "description": "Sarpa Yoga ('Serpent') is a Dala Nabhasa Yoga formed when only malefic planets occupy the Kendras. This indicates a challenging life where the native may be miserable, destitute, or cruel. They often depend on others and face numerous hardships.",
        "rule": "Malefics (Sun, Mars, Saturn) in Kendras; no Benefics in Kendras."
    },

    # --- Pancha Mahapurusha Yogas (5 Great Personality Yogas from BPHS) ---
    "ruchaka": {
        "description": "Ruchaka Yoga is one of the five Pancha Mahapurusha Yogas, formed when Mars occupies a Kendra (1st, 4th, 7th, or 10th house) in its own sign (Aries or Scorpio) or exaltation sign (Capricorn). This powerful yoga bestows exceptional courage, fearlessness, and physical strength upon the native. They possess a muscular, well-built physique with strong immunity and abundant energy. Individuals with Ruchaka Yoga are natural leaders—bold, ambitious, and determined—with an innate ability to inspire others through their confidence and decisive action. They excel in competitive fields requiring authority: military service, police, sports, politics, corporate leadership, engineering, and surgery. Mars being the planet of war and action, these natives are skilled warriors or commanders who achieve victory over enemies and command respect through valor. They accumulate wealth, property, and land, enjoying high reputation and fame. The yoga is strongest when Mars is exalted (Capricorn) and between 5-25 degrees. Effects may be diminished if Mars is afflicted by Saturn, Rahu, or is combust. Classical texts describe them as fierce in battle, protectors of the weak, and living to around 70 years.",
        "rule": "Mars in own signs (Aries, Scorpio) or exaltation (Capricorn) in a Kendra house (1st, 4th, 7th, or 10th) from Lagna."
    },
    "bhadra": {
        "description": "Bhadra Yoga is one of the five Pancha Mahapurusha Yogas, formed when Mercury occupies a Kendra (1st, 4th, 7th, or 10th house) in its own sign (Gemini or Virgo) or exaltation sign (Virgo). This highly auspicious yoga bestows exceptional intellectual abilities, eloquence, and business acumen. Natives possess sharp analytical minds, excellent communication and writing skills, refined speech, and a thoughtful, diplomatic personality. They have strong memory, quick decision-making abilities, and remarkable learning capacity. Mercury being the planet of intellect and commerce, these individuals excel in professions requiring mental agility: business, finance, literature, teaching, information technology, media, advertising, law, consulting, journalism, and motivational speaking. They are articulate, witty, and influential public speakers or writers. The yoga grants a charming, youthful appearance, graceful demeanor, and high moral standards. Natives maintain a balanced, methodical approach to life and are generally humble and kind. They achieve financial success through strategic thinking, adaptability, and effective resource management. Classical texts describe them as living to around 80 years, enjoying servants, wealth, and fame. Effects are strongest when Mercury is unafflicted and between 5-25 degrees.",
        "rule": "Mercury in own signs (Gemini, Virgo) or exaltation (Virgo) in a Kendra house (1st, 4th, 7th, or 10th) from Lagna."
    },
    "hamsa": {
        "description": "Hamsa Yoga is one of the five Pancha Mahapurusha Yogas, formed when Jupiter occupies a Kendra (1st, 4th, 7th, or 10th house) in its own sign (Sagittarius or Pisces) or exaltation sign (Cancer). The name 'Hamsa' means 'swan,' symbolizing purity, wisdom, and grace—qualities embodied by natives of this yoga. According to Brihat Parashara Hora Shastra (BPHS), these individuals have a voice like a swan, handsome appearance with well-developed nose, king-like demeanor, honey-colored eyes, red nails, sharp intelligence, and marks of sacred symbols (fish, conch, lotus) on their hands and feet. Jupiter being the planet of wisdom, dharma, and higher knowledge, Hamsa natives are blessed with exceptional wisdom, righteousness, and moral integrity. They are confident, compassionate, generous, and make excellent teachers, philosophers, or spiritual guides. They possess strong intuition, value knowledge over wealth, and maintain high ethical standards. The yoga grants social respect, influence, and often high political or government positions. Natives enjoy spiritual growth, harmonious relationships, a loving spouse, obedient children, and material prosperity during Jupiter's Dasha. They may be fond of water-related activities. Effects may be moderated if Jupiter is afflicted or if Sun/Moon are weak.",
        "rule": "Jupiter in own signs (Sagittarius, Pisces) or exaltation (Cancer) in a Kendra house (1st, 4th, 7th, or 10th) from Lagna."
    },
    "malavya": {
        "description": "Malavya Yoga is one of the five Pancha Mahapurusha Yogas, formed when Venus occupies a Kendra (1st, 4th, 7th, or 10th house) in its own sign (Taurus or Libra) or exaltation sign (Pisces). This highly auspicious yoga grants exceptional beauty, wealth, artistic talent, and harmonious relationships. Venus being the planet of love, beauty, and luxury, natives possess captivating physical attractiveness with refined features, alluring charm, and a magnetic personality that draws others to them. They have an inherent appreciation for aesthetics and excel in creative fields: arts, music, dance, writing, acting, fashion, and entertainment. The yoga ensures financial prosperity and a luxurious lifestyle, with natives acquiring wealth through artistic endeavors or beauty-related industries. They enjoy exquisite fashion, travel, grand residences, and fine vehicles. Malavya Yoga profoundly influences relationships, granting harmonious marriages, deep emotional connections, and loving, devoted spouses. When formed in the 7th house, marital bliss is especially pronounced. Classical texts describe these natives as strong-limbed, wealthy, full of vigor, and living up to 70 years. The yoga is strongest when Venus is between 5-25 degrees and unafflicted by Mars, Ketu, or Saturn.",
        "rule": "Venus in own signs (Taurus, Libra) or exaltation (Pisces) in a Kendra house (1st, 4th, 7th, or 10th) from Lagna."
    },
    "sasa": {
        "description": "Sasa Yoga is one of the five Pancha Mahapurusha Yogas, formed when Saturn occupies a Kendra (1st, 4th, 7th, or 10th house) in its own sign (Capricorn or Aquarius) or exaltation sign (Libra). This powerful yoga bestows discipline, perseverance, authority, and long-term success through sustained effort. Saturn being the planet of karma, responsibility, and time, natives are characterized by strong determination, practicality, and a hardworking nature. They are self-made individuals who overcome obstacles through patience and conscientiousness. Sasa Yoga grants power, authority, and high social status—natives become leaders of masses, senior bureaucrats, or influential figures in their communities. They excel in professions requiring strategic thinking and management: law, engineering, politics, real estate, and governance. The yoga brings financial stability and wealth through the native's own efforts, often including ownership of lands and properties. Classical texts describe these individuals as potentially harsh but authoritative, with servant armies, knowledge of scriptures, and good health. Saturn's influence provides protection during challenging periods like Sade Sati. Effects are amplified when Saturn is associated with Yogakaraka planets and particularly favorable for Aries, Taurus, Libra, Capricorn, and Aquarius ascendants.",
        "rule": "Saturn in own signs (Capricorn, Aquarius) or exaltation (Libra) in a Kendra house (1st, 4th, 7th, or 10th) from Lagna."
    },

    # --- Additional Named Raja Yogas ---
    "mridanga": {
        "description": "Mridanga Yoga raises the native to a royal status. They possess authority, are happy, and command respect. The name implies a life filled with the 'music' of celebration and fame. They are influential and enjoy the support of rulers.",
        "rule": "Lagna Lord strong, and other planets in own/exaltation signs in Kendras/Trikonas."
    },
    "sreemanta": {
        "description": "Sreemanta Yoga bestows immense wealth, ensuring the native is 'born with a golden spoon'. They are intelligent, highly prosperous, and play a significant role in society. Wealth comes effortlessly.",
        "rule": "Arudha Lagna in Kendra/Kona; OR Lord of 2nd in Lagna/7th."
    },
    "koteswara": {
        "description": "Koteswara Yoga is a 'Millionaire Yoga'. The native accumulates vast riches and is learned. Success often comes through higher knowledge or leadership. They build substantial assets.",
        "rule": "Sun and Jupiter in mutual Kendras; or Jupiter and Ketu conjunction."
    },
    "garuda": {
        "description": "Garuda Yoga makes the native brave, bold, and feared by enemies. They are strong-willed, but may face danger from poison or weapons. They achieve success through valor and swift action, much like the divine eagle.",
        "rule": "Lord of the Navamsa occupied by the Moon is exalted; usually requires day birth in Shukla Paksha."
    },
    "gandharva": {
        "description": "Gandharva Yoga bestows unparalleled skill in music, dance, and fine arts. The native is sensuous, loves luxury and fine clothing, and gains fame through artistic pursuits. They live a life of enjoyment and fame.",
        "rule": "10th Lord in a Kama Trikona (3, 7, 11), Sun exalted, Moon in the 9th house."
    },
    "mahabhagya": {
        "description": "Mahabhagya Yoga ('Great Fortune') causes the native to be extremely lucky, generous, famous, and king-like. They give freely and enjoy high status and the favor of superiors. Destiny strongly supports them.",
        "rule": "Male: Sun, Moon, Lagna in odd signs, day birth. Female: Sun, Moon, Lagna in even signs, night birth."
    },
    "khadga": {
        "description": "Khadga Yoga ('Sword') makes the native brave, learned, and powerful. They destroy enemies, possess good fortune, and success comes through bold actions. They are influential and skilled in political maneuvering.",
        "rule": "2nd Lord in 9th, 9th Lord in 2nd, and Lagna Lord in a Kendra."
    },
    "pushkala": {
        "description": "Pushkala Yoga makes the native eloquent, wealthy, and famous. They are honored by kings or government and possess a magnetic personality. The yoga signifies speech and status.",
        "rule": "Lord of the sign occupied by the Moon intersects with the Lagna Lord in a Kendra or Trikona, and Lagna is strong."
    },
    "rajalakshana": {
        "description": "Rajalakshana Yoga endows the native with the qualities and bearing of a king. They are dignified, wealthy, and command respect naturally.",
        "rule": "Benefics (Jupiter, Venus, Mercury, Moon) in Kendras."
    },
    "lakshmi": {
        "name": "Lakshmi Yoga",
        "description": "Lakshmi Yoga is a highly auspicious Dhana Yoga named after Goddess Lakshmi, deity of wealth and abundance. Per BPHS: 'If 9th's Lord is in a Kendra identical with his Moolatrikona, own Rāśi, or exaltation, while Lagna's Lord is endowed with strength.' Per Phaladeepika: '9th Lord and Venus placed in their own or exalted signs in Trine or Kendra to Lagna.' **Formation conditions**: (1) 9th house lord (fortune, dharma) in Kendra (1st/4th/7th/10th) in own sign, Moolatrikona, or exaltation; (2) Lagna lord must be strong (exalted, own sign, or with benefics). **Effects**: Immense wealth and financial prosperity through ethical (dharmic) means; high status, authority, leadership, and prominence in society-wide recognition; virtuous nature, ethical principles, generosity; wisdom, learning, pleasing appearance, charisma; happy family life, peace, and joy; wealth used for positive purposes including charity. When 9th lord is exalted in Kendra, effects are significantly amplified (doubled/tripled). Planets should not be afflicted by malefics or placed in dusthanas. Effects manifest strongly during Lagna lord or 9th lord Dasha periods. The yoga brings lifelong financial security and ensures enduring, righteous wealth acquisition.",
        "rule": "9th Lord in Kendra in own sign, Moolatrikona, or exalted; Lagna Lord is strong. (BPHS/Phaladeepika)"
    },
    "dharmakarmadhipati": {
        "name": "Dharma Karmadhipati Yoga",
        "description": "Dharma Karmadhipati Yoga is one of the most eminent Raja Yogas, formed by the association of 9th house lord (Dharma - righteous conduct, fortune, wisdom, father) and 10th house lord (Karma - actions, profession, career, public image). Also called Kendra-Trikona Raja Yoga or Lakshmi-Vishnu Yoga. **Formation**: (1) Conjunction - 9th and 10th lords in same house; (2) Mutual Aspect - lords aspect each other; (3) Exchange (Parivartana Yoga) - 9th lord in 10th, 10th lord in 9th (strongest form). **Best placements**: Kendra houses (1st/4th/7th/10th) or Trikona houses (1st/5th/9th); conjunction in 10th house gives best results. **Effects per BPHS principles**: Significant success, recognition, high position in career/public life; wealth and prosperity through profession; strong sense of duty, righteousness, fulfillment of life's purpose; job satisfaction and fulfilling professional life; spiritual inclination, deep knowledge; virtuous qualities and strong moral compass; government service or high authority positions. **Strength factors**: Planets should be strong (own sign/exalted/Moolatrikona), free from affliction; effects manifest during 9th/10th lord Dasha/Antardasha periods; evaluate from Lagna and Chandra-Lagna. Unites divine grace (Dharma) with righteous action (Karma).",
        "rule": "Lords of 9th and 10th houses in conjunction, mutual aspect, or exchange (Parivartana Yoga)."
    },
    "shakata": {
        "name": "Shakata Yoga",
        "description": "Shakata Yoga ('Bullock Cart' or 'Wheel') is formed when Moon and Jupiter are in the 6th, 8th, or 12th houses from each other. Per BPHS principles, these are dusthana positions indicating instability. The name symbolizes uneven progress like a cart wheel on rough terrain. **Primary Effect - Financial Instability**: Frequent wealth fluctuations, potential poverty, debt, and difficulty retaining money. **Other Effects**: Emotional highs and lows, mood swings, overthinking; slow career progress with delays and obstacles; strained relationships, lack of family/friend support; constant hard work with limited rewards; detachment and unstable living situations. **Position-Specific Effects**: Jupiter in 6th from Moon—debt, toil, inconsistent fortune; Jupiter in 8th from Moon—chronic struggles, ill-health, detachment; Jupiter in 12th from Moon—losses, opposition from loved ones, earnings slip away. **Shakata-Bhanga (Cancellation)**: Mitigated if Moon or Jupiter is in Kendra from Lagna; Moon in exaltation or own sign; Moon in Jupiter-owned house; or Jupiter is strong. Even with Shakata Yoga, overall chart strength and other planetary influences modify results. The yoga encourages perseverance and developing inner resources despite external fluctuations.",
        "rule": "Moon and Jupiter in 6th, 8th, or 12th house positions from each other."
    },
    "amala": {
        "name": "Amala Yoga",
        "description": "Amala Yoga ('Pure' or 'Spotless') is formed when a natural benefic planet (Jupiter, Venus, Mercury, or strong waxing Moon) occupies the 10th house from either Lagna or Moon. Per BPHS: 'If exclusively a benefic resides in the 10th from Lagna or Moon, the native attains fame that endures as long as Moon and stars exist.' Per Phaladeepika: 'A spotless, stainless combination when benefic is in 10th, ideally unaspected by malefic.' **Effects**: Lasting fame, recognition, and admiration in society; financial prosperity and material success through profession; virtuous conduct, charitable nature, spotless character; progressive and successful career with leadership positions; balanced life with emotional satisfaction. **Planet-Specific Effects**: Jupiter in 10th—wise, influential leader, excellent speaker, respected profession; Venus in 10th—success in creative arts, fashion, diplomacy, glamour industries; Mercury in 10th—analytical/communication skills, success in finance, writing, journalism. **Strength Factors**: Planet should be strong (own sign/exalted/friendly sign), unafflicted by malefics (Saturn, Rahu, Ketu, Mars). Multiple benefics in 10th significantly amplify results. Strong Ascendant and well-placed Moon enhance effectiveness.",
        "rule": "Natural benefic planet (Jupiter, Venus, Mercury, or strong Moon) in 10th house from Lagna or Moon."
    },
    "sunapha": {
        "name": "Sunapha Yoga",
        "description": "Sunapha Yoga is formed when any planet except Sun, Rahu, or Ketu occupies the 2nd house from Moon. Per BPHS: 'A person with Sunapha will be a king or equal to a king, endowed with intelligence, wealth, fame, and self-earned wealth.' Per Phaladeepika and Varahamihira, this yoga signifies 'prosperous' or 'rich.' **Primary Effect - Self-Made Wealth**: Natives earn respect and wealth through their own efforts, not inheritance. Strong financial prosperity, monetary gains, and effective resource management. Long-term material security. **Planet-Specific Effects**: Mars in 2nd from Moon—courage, leadership, success in military/sports/politics; Mercury—intelligence, communication skills, business success; Jupiter—extremely rich, wise, respected, success in teaching/law/spirituality (most auspicious); Venus—creativity, charm, luxury, artistic success, wealth; Saturn—discipline, patience, hard work leading to wealth, possible delays. **Considerations**: Effects diminished if Moon is weak/afflicted, forming planet is combust/retrograde, or malefics aspect the placement. Multiple strong benefics increase potency.",
        "rule": "Any planet except Sun, Rahu, or Ketu in the 2nd house from Moon."
    },
    "anapha": {
        "name": "Anapha Yoga",
        "description": "Anapha Yoga is formed when any planet except Sun, Rahu, or Ketu occupies the 12th house from Moon. Per BPHS: 'One with Anapha will be like a king, free from diseases, virtuous, famous, charming, and happy.' Per Phaladeepika: 'Those born with Anapha are powerful, healthy, sweet-tempered, enjoy fame, worldly comforts, are well-dressed, contented, and happy.' **Effects**: Commanding presence with leadership qualities; mental strength, self-reliance, emotional stability; physical and moral strength with virtue; material comforts and financial stability; charismatic, pleasant, attractive personality. Considered a Raja Yoga for wealth, success, and high status. **Planet-Specific Effects**: Mars—bold, brave leadership, sometimes haughty/wrathful, success in sports/leadership; Mercury—well-read, good communication, artistic talents, influential speaker; Jupiter—truthful, energetic, affluent, success in finance/banking/education; Venus—charming, intelligent, wealthy, refined, success in arts/luxury; Saturn—disciplined, hardworking, spiritual, possibly isolated if afflicted. This yoga emphasizes inner strength and calm mind, compared to Sunapha's material prosperity focus.",
        "rule": "Any planet except Sun, Rahu, or Ketu in the 12th house from Moon."
    },
    "durudhara": {
        "name": "Durudhara Yoga",
        "description": "Durudhara Yoga is formed when planets (except Sun, Rahu, Ketu) occupy both the 2nd and 12th houses from Moon simultaneously. This is a combination of Sunapha (2nd) and Anapha (12th) yogas. Per BPHS principles, Moon is 'attended' by planets on both sides, supporting lunar energies (mind/psyche). **Effects**: Financial stability and wealth accumulation; mental strength and emotional balance; courage, virtue, popularity; resilience to navigate challenges. **Planet Combinations**: Jupiter+Venus—wealthy, dignified, learned, calm, attractive, 'royal mien'; Mercury+Venus—learned, artistic, multilingual, poetic, sweet voice; Mercury+Jupiter—faithful, knowledgeable in scriptures, charitable, good speaker; Mars+Mercury—clever, rich, resourceful; Jupiter+Saturn—humble, sweet-tongued, wealthy, learned, calm. **Considerations**: Moon should not be afflicted; planets should not be combust/retrograde; absence of planets on either side creates Kemadruma Dosha (lack of support). Benefic planets amplify positive results; malefic planets introduce complexities. This balanced yoga provides comprehensive life support.",
        "rule": "Planets (except Sun, Rahu, Ketu) in both 2nd and 12th houses from Moon simultaneously."
    },
    "vesi": {
        "name": "Vesi Yoga (Veshi Yoga)",
        "description": "Vesi Yoga is formed when a planet (except Moon, Rahu, Ketu) occupies the 2nd house from the Sun. Per BPHS Chapter 38: 'A person with Vesi will be truthful, long-bodied, indolent, happy.' Later interpretations expand: **Effects**: Increased willpower and confidence; sharp analytical abilities and intellect; optimism with clear goals; enhanced communication and eloquence; financial stability and prosperity. **Planet-Specific Effects**: Mars—logical thinking, firm convictions, clarity, decisive actions, energetic wealth pursuit; Mercury—practical thinking, adaptability, excellent communication skills, eloquence; Jupiter—fortune, prosperity, abundance, wisdom, success in education/law/finance; Venus—artistic attraction, soft nature, good wealth, reputation, luxury; Saturn—if strong: strong morals, honesty; if afflicted: detachment, reserved nature, loose morals. **Considerations**: Malefic or poorly placed planets may cause excessive material focus, neglecting relationships/spirituality, lack of emotional expression. The 2nd house position supports the Sun's vitality with planetary resources.",
        "rule": "Any planet except Moon, Rahu, or Ketu in the 2nd house from Sun."
    },
    "vosi": {
        "name": "Vosi Yoga (Vashi Yoga)",
        "description": "Vosi Yoga is formed when a planet (except Moon, Rahu, Ketu) occupies the 12th house from the Sun. Per BPHS Chapter 38: 'A person with Vosi will be skillful, charitable, endowed with fame, learning, and strength.' **Effects**: Remarkable oratory skills; spiritual inclination; excellent memory; genuine nature; ability to make positive first impressions; physical strength; charitable activities; fame and prosperity. **Benefic vs Malefic**: Benefics forming Vosi indicate liberal nature, comfort, wealth, happiness, popularity. Malefics can lead to cruelty, weak eyesight, imbalanced mental states, untruthfulness. **Planet-Specific Effects**: Venus—virtuousness, diplomatic skills, charm, grace, success in arts/creative fields; Jupiter—strength, intelligence, wisdom, religious, respects traditions/relationships; Mercury—sweet speech, beauty, obedience, thoughtfulness, practicality; Saturn—good behavior but possibly hard-skinned, may struggle with loneliness or public disgrace if afflicted. This yoga emphasizes skills and charitable nature from behind-the-scenes planetary support.",
        "rule": "Any planet except Moon, Rahu, or Ketu in the 12th house from Sun."
    },

    "neddibheda": {
        "name": "Nedi (Neddibheda) Yoga",
        "description": "Neddibheda indicates instability and fluctuation. The planetary formation ('pierced pot') suggests difficulty in retaining wealth, but the native may still experience bursts of fortune. Requires careful management.",
        "rule": "Planets clustered in two adjacent signs (variation of Yuga) not in Kendras."
    },

    # --- Viparita Raja Yogas (Adversity to Success) ---
    "harsha": {
        "name": "Harsha Yoga",
        "description": "Harsha Yoga is a powerful Viparita Raja Yoga formed when the lord of the 6th house (enemies, diseases, debts) is placed in the 6th, 8th, or 12th house. The term 'Viparita' means 'opposite' or 'reversed,' indicating that challenges and adversities are transformed into sources of strength and success—essentially, a 'negative of a negative becomes positive.' Natives with Harsha Yoga achieve victory over enemies and adversaries, excel in legal battles and litigation, and possess remarkable resilience to face and overcome challenges. They typically enjoy robust health, strong immunity, and enhanced physical vitality. The yoga brings financial prosperity, often through unexpected or adverse events, including potential inheritances. Socially, these individuals earn recognition, respect, and influence, and may attract support from powerful allies. They maintain moral integrity and often develop spiritual inclinations. The yoga is particularly powerful during the Dasha periods of the involved planets. Effects are amplified when the 6th lord is naturally malefic (Mars, Saturn, Rahu, Ketu) as it strengthens resistance and resilience.",
        "rule": "Lord of the 6th house placed in the 6th, 8th, or 12th house from Lagna."
    },
    "sarala": {
        "name": "Sarala Yoga",
        "description": "Sarala Yoga is a significant Viparita Raja Yoga formed when the lord of the 8th house (sudden changes, transformations, hidden matters, longevity) is placed in the 6th, 8th, or 12th house. This configuration transforms the challenging 8th house significations into beneficial outcomes. When the 8th lord is in the 6th house, natives achieve victory over enemies and obstacles, often excelling in healing professions (doctors, surgeons, emergency responders) where they deal with critical situations. They possess remarkable resilience, thriving under pressure with strong willpower to handle crises. This placement also indicates longevity and potential gains through litigation. When the 8th lord is in the 12th house, natives develop deep spiritual inclinations and interest in occult sciences, metaphysics, and past-life studies. It intensifies intuition, dreams, and psychic abilities. They may gain from foreign connections, multinational corporations, or overseas ventures. Classical texts like Phaladeepika and Kalamritam describe these natives as achieving good character, wisdom, and success in enterprises through transforming adversities.",
        "rule": "Lord of the 8th house placed in the 6th, 8th, or 12th house from Lagna."
    },
    "vimala": {
        "name": "Vimala Yoga",
        "description": "Vimala Yoga is a transformative Viparita Raja Yoga formed when the lord of the 12th house (losses, expenditure, isolation, foreign lands, spirituality) is placed in the 6th or 8th house. This yoga represents the ability to convert initial disadvantages and hardships into significant achievements and personal growth. Natives experience sudden unexpected gains, often arising from adverse events—such as winning after initial losses or gaining through risky ventures. They develop strong resilience, overcoming challenges to emerge stronger. When the 12th lord is in the 6th house, there's victory over enemies, protection from losses, controlled expenses, and potential for foreign prosperity in business. When in the 8th house, major positive transformations occur following difficulties, meditation leads to spiritual enlightenment, and financial protection from setbacks is enhanced. The yoga fosters discipline, self-control, inner resilience, and an independent, comfortable life. Natives earn a good name and respect in society, developing humility and authority. Effects manifest strongly during benefic planetary Dashas, though initial challenges may arise during the Dasha of the 12th lord before eventual gains.",
        "rule": "Lord of the 12th house placed in the 6th or 8th house from Lagna."
    },

    # --- Major Doshas (Challenging Combinations) ---
    "kemadruma": {
        "name": "Kemadruma Dosha",
        "description": "Kemadruma Dosha, known as 'Lonely Moon Yoga,' is a significant affliction occurring when the Moon is isolated in the birth chart—specifically when no planets (excluding Rahu/Ketu) occupy the 2nd and 12th houses from the Moon, and no planets conjoin or aspect the Moon. Since the Moon governs mind, emotions, intuition, and mental stability, this isolation profoundly impacts emotional and material well-being. Natives may experience emotional turbulence, frequent mood swings, anxiety, depression, and difficulty regulating emotions. A persistent feeling of loneliness, isolation, and disconnection is common. Relationships suffer from communication problems, trust issues, and instability. Financial challenges include hurdles in wealth accumulation, unstable income, and losses. Career obstacles manifest as lack of recognition, frequent job changes, and difficulty achieving promotions. However, Kemadruma is canceled (Kemadruma Bhanga) if: the Moon is conjunct/aspected by Jupiter, Venus, or Mercury; the Moon is exalted or in own sign; the Moon is in a Kendra or Trikona from Lagna; or strong Raja Yogas exist. Remedies include worshipping Lord Shiva, chanting Moon mantras ('Om Som Somaya Namah'), wearing Pearl gemstone, observing Monday fasts, and donating white items.",
        "rule": "No planets in the 2nd and 12th houses from Moon; no planets conjunct or directly aspecting Moon."
    },
    "kalasarpa": {
        "name": "Kala Sarpa Dosha",
        "description": "Kala Sarpa Dosha is a significant astrological condition occurring when all seven major planets (Sun, Moon, Mercury, Venus, Mars, Jupiter, Saturn) are positioned between Rahu (North Node) and Ketu (South Node), creating a 'serpent-like' hemming alignment. This is believed to bring various challenges linked to past karma, with effects depending on which houses Rahu and Ketu occupy—creating 12 distinct types: **Anant** (Rahu 1st, Ketu 7th) - mental unrest, relationship strain, slow career; **Kulik** (Rahu 2nd, Ketu 8th) - financial instability, family disputes, health concerns; **Vasuki** (Rahu 3rd, Ketu 9th) - sibling disputes, blocked destiny; **Shankhpal** (Rahu 4th, Ketu 10th) - domestic unhappiness, career obstacles; **Padam** (Rahu 5th, Ketu 11th) - education struggles, partnership issues; **Mahapadam** (Rahu 6th, Ketu 12th) - litigation, hidden enemies; **Takshak** (Rahu 7th, Ketu 1st) - marital discord; **Karkotak** (Rahu 8th, Ketu 2nd) - wealth accumulation difficulty, career hindrances; **Shankhchood** (Rahu 9th, Ketu 3rd) - lack of elder support; **Ghatak** (Rahu 10th, Ketu 4th) - professional setbacks; **Vishdhar** (Rahu 11th, Ketu 5th) - foreign success; **Sheshnag** (Rahu 12th, Ketu 6th) - sleep issues, hidden enemies. Remedies include Kaal Sarp Dosh Shanti Puja at temples like Trimbakeshwar.",
        "rule": "All seven planets hemmed between Rahu and Ketu in the birth chart."
    },

    # --- Major Classical Yogas (BPHS, Phaladeepika, Mansagari) ---
    "gajakesari": {
        "name": "Gajakesari Yoga",
        "description": "Gajakesari Yoga is one of the most auspicious and renowned yogas in Vedic astrology, formed when Jupiter (Guru) occupies a Kendra (1st, 4th, 7th, or 10th house) from the Moon (Chandra), or when they are in conjunction or mutual aspect. The name derives from 'Gaja' (elephant—symbolizing wisdom, royalty, strength) and 'Kesari' (lion—symbolizing courage, valor, leadership). As described in Brihat Parashara Hora Shastra and Mansagari, this yoga bestows substantial financial prosperity, steady wealth growth, property acquisition, and overall abundance. The yoga grants profound wisdom, sharp intellect, strong intuition, and excellent reasoning abilities—natives often excel in education, research, teaching, or spiritual studies. It confers dignity, fame, social respect, leadership qualities, and good communication skills. Natives enjoy emotional balance, harmonious relationships, and are seen as guides and motivators. Effects vary by house: 1st house gives leadership and overall prosperity; 4th gives domestic happiness and vehicles; 7th gives marital bliss and business success; 10th gives fame and career growth. Benefits manifest especially during Moon-Jupiter Dasha periods. For full effects, both planets should be strong, unafflicted, and not debilitated or combust.",
        "rule": "Jupiter in a Kendra (1st, 4th, 7th, or 10th) from the Moon, or in conjunction/mutual aspect with Moon."
    },
    "budhaditya": {
        "name": "Budhaditya Yoga",
        "description": "Budhaditya Yoga is one of the most intellectually potent planetary combinations in Vedic astrology, formed when the Sun (Aditya/Surya) and Mercury (Budha) conjoin in the same house. This yoga represents the powerful fusion of the Sun's radiance, authority, and leadership with Mercury's intellect, communication skills, and analytical abilities. Natives possess exceptionally sharp minds, quick wit, remarkable analytical prowess, strong logical thinking, and superior problem-solving abilities. The yoga enhances learning capacity, memory retention, and creates a natural thirst for knowledge—enabling effortless grasp of complex concepts and academic success. Mercury's influence grants eloquent, persuasive, and articulate communication—making natives effective speakers, writers, and debaters. The Sun provides confidence and authority to present ideas convincingly. Mental resilience and clarity are enhanced, transforming the individual into an 'intellectual powerhouse' whose advice is sought after. For optimal results, the yoga should form in Kendra or Trikona houses (not 6th, 8th, or 12th), both planets should be strong and unafflicted, and Mercury should not be combust (ideally 7-14 degrees from Sun). Natives excel in business, law, literature, teaching, IT, media, journalism, and leadership roles.",
        "rule": "Conjunction of Sun and Mercury in the same house, ideally in Kendra or Trikona, with Mercury not combust."
    },
    "saraswati": {
        "name": "Saraswati Yoga",
        "description": "Saraswati Yoga is a highly auspicious planetary combination named after Goddess Saraswati—the deity of wisdom, learning, music, and arts. It forms when three benefic planets—Jupiter (Guru), Mercury (Budha), and Venus (Shukra)—are all strong, well-placed, and unafflicted, ideally in Kendra (1st, 4th, 7th, 10th), Trikona (1st, 5th, 9th), or the 2nd house. Jupiter must be strong (in own sign Sagittarius/Pisces, exalted in Cancer, or friendly sign), Mercury supports intellect and logic, and Venus enhances creative expression and aesthetics. The combination should be free from afflictions by Rahu, Ketu, Saturn, or Mars, and not debilitated or combust. Natives achieve unmatched academic brilliance with enhanced grasping power, learning speed, and memory—excelling in studies and competitive exams. They possess supreme wisdom, exceptional intelligence, and natural aptitude for complex subjects. Artistic and creative brilliance flourishes in writing, poetry, music, painting, and classical arts. They develop refined communication skills, eloquence in speech and writing, becoming effective teachers and scholars. Deep interest in classical studies, scriptures, philosophy, and spiritual learning is common. The yoga brings respect, recognition, financial rewards through knowledge-based professions, and a dignified personality that attracts admiration.",
        "rule": "Jupiter, Mercury, and Venus all strong and well-placed in Kendra, Trikona, or 2nd house, unafflicted and not debilitated."
    },
    "neechabhangaraja": {
        "name": "Neecha Bhanga Raja Yoga",
        "description": "Neecha Bhanga Raja Yoga is a highly transformative yoga where the debilitation (Neecha) of a planet is canceled (Bhanga), converting weakness into exceptional strength (Raja Yoga). As described in Phaladeepika and BPHS principles, 'Neecha' means debilitated/fallen, 'Bhanga' means cancellation, and 'Raja' signifies royal results. This yoga often leads to success and recognition even more profound than from an exalted planet, especially after initial struggles. Cancellation conditions include: (1) Dispositor (lord of debilitation sign) in Kendra from Lagna or Moon; (2) Planet exalted in that sign is in Kendra from Lagna/Moon; (3) Debilitated planet and dispositor in mutual exchange or conjunction; (4) Debilitated planet is exalted in Navamsa chart; (5) Retrograde debilitated planet (acts like exaltation); (6) Debilitated planet aspected by its dispositor or exaltation lord; (7) Debilitated planet conjunct an exalted or own-sign planet. Effects include success from adversity, strong comebacks after failures, sudden improvements in finances and reputation, victory in legal/political/career matters, fame, spiritual progress, and rise from humble beginnings to high positions. Effects activate especially during the Mahadasha of the involved planet. Mere Neecha Bhanga doesn't guarantee Raja Yoga—the planet must possess sufficient strength for 'royal' results.",
        "rule": "A debilitated planet meets cancellation conditions (dispositor in Kendra, exaltation lord in Kendra, mutual exchange, exalted in Navamsa, etc.)."
    },
    "adhiyoga": {
        "name": "Adhi Yoga (Chandra Adhi Yoga)",
        "description": "Adhi Yoga, specifically 'Chandra Adhi Yoga,' is a significant planetary combination from Brihat Parashara Hora Shastra, Phaladeepika, and Uttar Kalamrit, formed when natural benefic planets (Mercury, Jupiter, and/or Venus) occupy the 6th, 7th, and/or 8th houses from the Moon. The yoga's strength increases with more benefics involved and their individual strength. Effects include: **Leadership and Authority**—natives become commanders, ministers, or rulers with ability to influence others (Kalikadasa states one benefic creates a leader, two creates greater authority, three can create a king); **Prosperity and Wealth**—financial abundance, luxurious life, sudden riches, and philanthropic nature; **Victory Over Enemies and Health**—freedom from adversaries and major diseases (6th house effect); **Longevity**—long life free from debts, mishaps, and miseries; **Emotional Stability**—benefics supporting Moon provide mental strength, resilience, calm, and balanced decision-making under pressure; **Harmonious Relationships**—7th house benefics contribute to happy marriage and relationship harmony; **Fame and Respect**—social recognition and good reputation. House-specific effects: 6th house gives victory over enemies and powerful support; 7th house gives marital bliss and freedom from misfortune; 8th house gives fame, respect, and significant wealth. For effectiveness, benefics should be strong, unafflicted, and the Moon should be reasonably placed.",
        "rule": "Benefic planets (Mercury, Jupiter, Venus) occupy the 6th, 7th, and/or 8th houses from the Moon."
    },
    "chandramangala": {
        "name": "Chandra Mangala Yoga",
        "description": "Chandra Mangala Yoga (also called Shashi Mangal Yoga or Mahabhagya Yoga) is a powerful planetary combination formed when Moon (Chandra) and Mars (Mangal) conjoin in the same house or mutually aspect each other. Moon represents emotions, mind, intuition, and peace; Mars signifies energy, action, courage, and determination. Their blending creates a dynamic, potent aspect combining emotional depth with assertive energy. **Positive Effects**: Enhanced willpower and determination; confidence, courage, and risk-taking ability; dynamic, vibrant, passionate personality; strong financial prosperity and wealth generation (widely considered a 'Dhan Yoga' or 'Mahabhagya Yoga'); leadership qualities, entrepreneurial spirit, and strategic thinking; mental toughness and quick intuitive decisions; protective and loyal nature; success, popularity, and fame. **Negative Effects** (if afflicted): Aggression and short temper; emotional volatility and mood swings; impulsive decisions; relationship difficulties; potential financial instability; mental stress if Moon is weak; blood-related health issues. **House Effects**: 1st house—assertive, bold personality, leadership, success in politics/defense; 2nd house—potential millionaire, luxury, strong communication; 4th house—automobiles, property, family stability; 5th house—intense romance, creative success; 10th house—ambition, fame, career recognition. Most potent in Kendra/Trikona houses among Jupiter's beneficial influence, which purifies effects.",
        "rule": "Moon and Mars in conjunction in the same house, or in mutual aspect (7th house aspect)."
    },
    "guruchandal": {
        "name": "Guru Chandal Yoga",
        "description": "Guru Chandal Yoga is a significant and complex planetary combination formed when Jupiter (Guru) and Rahu conjoin in the same house. Jupiter represents wisdom, knowledge, spirituality, righteousness, and morality; Rahu represents illusion, materialism, obsession, unconventional behavior, and desire to break boundaries ('Chandal' refers to outcaste qualities). This conjunction creates conflicting energies where Rahu's materialistic nature interacts with Jupiter's ethical guidance. **Generally Negative Effects**: Confusion and decision-making difficulty; moral and ethical conflicts (struggle distinguishing right from wrong); impulsiveness, recklessness, and anger issues; relationship problems and immature behavior; interruptions in higher education or falling under false gurus; spiritual delusion—claiming advancement without genuine transformation; legal and financial issues if in 6th/8th/12th houses; weakening of Jupiter's karakatvas (noble character, wealth, wisdom). **Potential Positive Effects** (under certain conditions): Strong desire for knowledge and personal growth; rebellious, independent, innovative thinking; research and scientific aptitude; mysterious and occult knowledge; success (though methods may be questionable). Effects depend heavily on house/sign placement, planetary strength, and aspects. The closer the conjunction (within 8 degrees), the more potent effects. **Classical Note**: Some debate whether this yoga appears explicitly in ancient texts or is a modern interpretation. **Remedies**: Worship Lord Shiva, chant Vishnu Sahastranaam, Guru Mantra, strengthen Jupiter with yellow sapphire, pacify Rahu with specific pujas.",
        "rule": "Jupiter and Rahu in conjunction in the same house of the birth chart."
    },
    "angarak": {
        "name": "Angarak Yoga",
        "description": "Angarak Yoga is formed when Mars (Mangal) and Rahu conjoin in the same house, creating one of the most intense planetary combinations in Vedic astrology. The name 'Angarak' means 'burning ember' or 'fiery coal,' reflecting the intensified fiery energy when Rahu amplifies Mars's already aggressive nature. According to BPHS principles, Rahu strengthens the planet it associates with, making Mars's effects felt more powerfully. **Negative Effects**: Heightened aggression, short temper, difficulty controlling anger; impulsive and rash behavior; risk-taking and rebelliousness; frequent conflicts, arguments, and legal disputes; propensity for accidents, injuries, and blood-related disorders; unconventional thinking that may lead to unethical practices; strained relationships with family, friends, and partners; career instability due to conflicts and rash decisions. **Positive Effects** (if channeled constructively): Immense drive, courage, and determination; fearlessness and ambition in competitive fields (sports, military, engineering, politics); ability to break barriers and achieve extraordinary success. Effects depend heavily on house and zodiac sign placement—fiery signs or Capricorn (Mars exalted) lend to courage and ambition; watery signs heighten emotional turmoil. Benefic aspects can mitigate negative effects. The conjunction is particularly challenging in houses 1, 4, 7, 8, and 12.",
        "rule": "Mars and Rahu in conjunction in the same house of the birth chart."
    },
    "pitradosha": {
        "name": "Pitra Dosha (Grahan Yoga)",
        "description": "Pitra Dosha, often associated with Sun-Rahu conjunction (Grahan Yoga - 'eclipse yoga'), signifies ancestral karmic debts from unfulfilled duties, improper rituals, or wrongdoing by or against ancestors. The Sun represents soul, father, authority, and self-confidence; Rahu represents desires, illusions, and materialism. When conjoined, Rahu's illusory nature overshadows Sun's natural brilliance. **Effects by House**: 1st house—desire for fame, dominance, identity conflicts; 5th/9th houses—strongest indicators of Pitra Dosha, suggesting karmic blockage from paternal ancestors; 7th house—partner overshadowing, marital problems; 8th house—unexpected events, fraudulent behavior potential; 10th house—career stress, reputation issues. **General Effects**: Internal conflict between true self and projected image; double-faced personality; delays in marriage, career growth, or childbirth; financial losses; family disputes; chronic illnesses; mental distress. **Remedies**: Perform Shraddh and Tarpan during Pitra Paksha; respect living elders and parents; donate food, clothes to Brahmins, poor, and cows; worship Lord Vishnu (as Sri Ram) or Lord Shiva; offer water to Sun at sunrise (Surya Arghya); chant Gayatri Mantra, Aditya Hridayam Stotra; worship Peepal tree; perform Narayan Bali or Naag Bali at holy places like Trimbakeshwar for ancestors who died unnaturally.",
        "rule": "Sun and Rahu in conjunction (Grahan Yoga), or Rahu in 5th/9th house indicating ancestral karmic debts."
    },
    "shrapit": {
        "name": "Shrapit Yoga (Cursed Yoga)",
        "description": "Shrapit Yoga is formed when Saturn (Shani) and Rahu conjoin in the same house, or when Saturn aspects Rahu. The term 'Shrapit' means 'cursed,' indicating karmic debts from past lives. BPHS describes various 'Shapa' (curses) attributed to past-life karmas, and the Saturn-Rahu combination manifests as one of the most challenging. **General Effects**: Life-long struggles to enjoy comforts; unresolved karmic patterns manifesting as prolonged suffering; mental stress, anxiety, restlessness; negative thoughts, feeling unlucky; cancellation or weakening of other beneficial yogas. **Relationship Effects**: Family disputes, marital discord, divorce, separation; issues with children (conception difficulties, miscarriages). **Career/Financial**: Career obstacles, business failures, delayed wealth accumulation, job instability. **Health**: Chronic illnesses, recurring physical/mental issues. **House-Specific Effects**: 1st house—physical/mental trauma; 2nd—family disputes, financial instability; 4th—domestic unhappiness, accidents; 5th—children problems (strongest indicator); 7th—severe marital issues; 8th—health challenges, interest in occult; 10th—career ups and downs; 12th—foreign residence, being cheated. **Positive potential**: If Saturn is strong (6th/10th/11th house or exalted), can lead to success in unconventional fields, resilience, spiritual growth. **Remedies**: Chant 'Om Sham Shanaishcharaya Namah' and 'Om Bhram Bhreem Bhroum Rahave Namah'; Maha Mrityunjaya Mantra; Hanuman Chalisa; perform Shani Rahu Shrapit Dosh Nivaran Puja; Rudrabhishek for ancestors; feed crows and fish on Saturdays; worship Lord Hanuman and Shiva.",
        "rule": "Saturn and Rahu conjoin in the same house, or Saturn aspects Rahu."
    },
    "daridra": {
        "name": "Daridra Yoga (Poverty Yoga)",
        "description": "Daridra Yoga is formed when the lord of the 11th house (gains, income, fulfillment) is placed in dusthana houses (6th, 8th, or 12th). The term 'Daridra' from Sanskrit means 'poverty' or 'lack,' indicating difficulty in accumulating or maintaining wealth. Per Phaladeepika principles, the 11th house governs gains and desires, while dusthanas represent obstacles. **11th Lord in 6th House**: Income may arise from dealing with obstacles, disputes, diseases (legal, medical, service careers); financial fluctuations; potential debts or conflicts; loss of profit due to litigation if afflicted. **11th Lord in 8th House**: Sudden financial losses; difficulty retaining wealth; financial instability; possible unexpected gains/inheritance but also fraud/speculation losses; obstacles hindering profit accumulation. **11th Lord in 12th House**: Lower earnings coupled with higher expenses; unstable finances throughout life; income from foreign sources possible; significant expenditures, business losses, savings challenges. **Important**: The whole chart must be considered—planet strength, aspects, conjunctions. If 11th lord also rules a dusthana and is strong, it can contribute to Viparita Raja Yoga (converting negatives to positives). **Remedies**: Spiritual practices; Lakshmi mantra chanting; specific yagnas; focus on good karma; these practices lessen impact and build resilience.",
        "rule": "Lord of the 11th house placed in the 6th, 8th, or 12th house (dusthana houses)."
    },

    "yukta": {
        "name": "Yukta Yoga (Moon-Venus)",
        "description": "Yukta Yoga, formed by the conjunction of the Moon and Venus, is a powerful configuration for social magnetism and material comfort. The Moon (mind) and Venus (desire/beauty) blending together creates a native who is inherently charming, artistic, and skilled in navigating human relationships. They often enjoy a life filled with luxuries, fine clothes, and vehicles. While it can indicate a fluctuating mind or romantic indulgences, it generally ensures that the native is never without support or resources. It is a signature of popularity and grace.",
        "rule": "Conjunction of Moon and Venus."
    },
    "mahadhana": {
        "name": "Maha Dhana Yoga",
        "description": "Maha Dhana Yoga involving the lords of the 2nd (accumulated wealth) and 11th (gains) houses is one of the most potent indicators of financial success. When these two lords conjoin or mutually aspect, they create a 'circuit of wealth' where earnings are effectively retained and multiplied. The native possesses an innate acumen for handling money, banking, or commercial ventures. Unlike simple Dhana yogas, this combination often suggests wealth that grows continuously throughout life.",
        "rule": "Conjunction or mutual aspect of 2nd and 11th Lords."
    },

    # --- Vimsottari Dasha System (5 Levels from BPHS) ---
    "mahadasha": {
        "name": "Mahadasha (Major Period - Level 1)",
        "description": "The Mahadasha is the primary ruling period in the Vimsottari Dasha system from Brihat Parashara Hora Shastra, spanning 6-20 years depending on the planet. It sets the overarching 'climate' and major life theme for its duration. The Vimsottari system operates on a 120-year cycle with nine planets governing specific periods: **Sun (6 years)**, **Moon (10 years)**, **Mars (7 years)**, **Rahu (18 years)**, **Jupiter (16 years)**, **Saturn (19 years)**, **Mercury (17 years)**, **Ketu (7 years)**, **Venus (20 years)**. The sequence is fixed: Sun → Moon → Mars → Rahu → Jupiter → Saturn → Mercury → Ketu → Venus. **Interpretation**: Effects depend on the Mahadasha lord's strength (exaltation, debilitation, own sign), placement (Kendra/Trikona favorable; 6th/8th/12th challenging), house ownership, and associations. **Favorable conditions**: Strong, exalted Mahadasha lord in Kendra/Trikona brings positive outcomes—a well-placed Jupiter Mahadasha grants sovereignty, riches, respect, and property. **Unfavorable conditions**: Weak, debilitated, or afflicted Mahadasha lord in dusthana houses causes difficulties—a weak Mercury Mahadasha brings agony, anxiety, disease, and loss of wealth. The Mahadasha lord dictates major life events, character expression, and even physical appearance during its period.",
        "rule": "Primary life period determined by Moon's Nakshatra at birth. Formula: (Elapsed degree of Nakshatra / 13°20') × Planet's Years."
    },
    "antardasha": {
        "name": "Antardasha (Sub-Period/Bhukti - Level 2)",
        "description": "The Antardasha (also called Bhukti) is the second level of the Vimsottari Dasha system, lasting 3-24 months. Within each Mahadasha, there are nine Antardashas ruled by each planet in the fixed sequence. The Antardasha represents the 'seasonal' change within the major life theme, modifying and refining the Mahadasha effects. **Calculation**: (Mahadasha Years × Antardasha Planet's Years) / 120 = Duration in years. Example: Jupiter Mahadasha (16 yrs) with Saturn Antardasha (19 yrs) = (16×19)/120 = 2.53 years ≈ 2 years, 6 months. **Interpretation**: The Antardasha lord modifies Mahadasha results based on: (1) Placement relative to Mahadasha lord (Kendra/Trikona favorable; 6th/8th/12th challenging); (2) Natural friendship/enmity between the planets; (3) Strength and dignity of the Antardasha lord. A challenging combination like Rahu Mahadasha with Saturn Antardasha may cause mental stress, delays, and confusion. Conversely, benefic Antardasha lords well-placed and friendly to the Mahadasha lord bring success, happiness, and fulfillment. Effects are often more acutely felt due to shorter duration compared to Mahadasha.",
        "rule": "Sub-period calculation: (MD Years × AD Years) / 120. Sequence follows the fixed planetary order starting from Mahadasha lord."
    },
    "pratyantardasha": {
        "name": "Pratyantardasha (Sub-Sub-Period - Level 3)",
        "description": "The Pratyantardasha is the third level of Vimsottari Dasha, lasting 3 days to 6 months. It further subdivides the Antardasha and represents 'monthly' events and specific shifts within the sub-period. **Purpose**: The Pratyantardasha lord acts as a trigger for events, specifying *when* a particular outcome indicated by the Mahadasha and Antardasha will manifest. It provides crucial precision for timing specific events like job changes, marriage proposals, health incidents, travel, or important decisions. **Calculation**: (Antardasha months × Pratyantardasha Planet's Years) / 120. **Interpretation**: Effects depend on: (1) Strength and nature of the Pratyantardasha lord; (2) Relationship with Mahadasha and Antardasha lords; (3) Placement in the natal chart. For example, a Ketu Pratyantardasha can bring detachment, spiritual growth, or confusion depending on its chart placement. The Pratyantardasha helps astrologers pinpoint specific timing within broader dasha predictions.",
        "rule": "Sub-sub-period calculation: (AD duration × PD Years) / 120. Spans 3 days to 6 months depending on planets involved."
    },
    "sookshmadasha": {
        "name": "Sookshmadasha (Sub-Sub-Sub-Period - Level 4)",
        "description": "The Sookshmadasha is the fourth level of Vimsottari Dasha, lasting hours to days. It provides highly detailed and immediate results, offering insights into day-to-day or week-to-week circumstances. **Purpose**: Sookshmadasha explains sudden emotional shifts, mood changes, and rapid events that broader dasha levels cannot capture. It is used for micro-event predictions such as marriage proposals, job changes, health issues, accidents, or childbirth timing. **Calculation**: Divide the Pratyantardasha duration by the planet's proportion of 120 years. Requires precision of Julian Days and seconds for accuracy. **Interpretation**: Effects are determined by the ruling planet and its chart placement. A well-placed Jupiter Sookshmadasha might bring spiritual growth or financial gain, while a Rahu Sookshmadasha could lead to confusion or unexpected events. The Sookshmadasha is essential for understanding daily mood and immediate actions.",
        "rule": "Sub-sub-sub-period calculation: (PD duration × SD Years) / 120. Spans hours to a few days. Requires Julian Day precision."
    },
    "pranadasha": {
        "name": "Pranadasha (Smallest Unit - Level 5)",
        "description": "The Pranadasha is the fifth and smallest unit of the Vimsottari Dasha system, operating within the Sookshmadasha. It lasts only minutes to hours and represents the 'hourly vibration' or 'moment of breath.' **Purpose**: Pranadasha offers the most granular view of life, breaking down periods into specific moments. It is critical for: (1) Understanding nuances of very immediate future events; (2) Precise timing of specific activities (optimal moment for business launch, surgery, important meetings); (3) Muhurta (auspicious timing) selection for ceremonies. **Interpretation**: While extremely brief, Pranadasha influence can be profound—during a Sun Pranadasha, one might experience physical distress or danger; during a Moon Pranadasha, enjoyment and comfort are favored. Astrologers use this level to advise on the best times to undertake or avoid certain actions, maximizing favorable outcomes during crucial moments. **Precision Note**: A 1-minute error in birth time can shift Pranadasha by several minutes, potentially changing predicted event timing. Accurate birth time and Lahiri Ayanamsa (approximately 24°13'10\" as of 2026) are essential.",
        "rule": "Smallest dasha unit calculation: (SD duration × PrD Years) / 120. Spans minutes to hours. Essential for Muhurta timing."
    },

    # --- Nine Planet Mahadasha Effects (BPHS-based) ---
    "sun_mahadasha": {
        "name": "Sun (Surya) Mahadasha",
        "description": "Sun Mahadasha lasts 6 years per BPHS and is ruled by Surya, the soul, ego, authority, and life force. **Positive Effects (strong Sun)**: Intense personal growth, intellectual brilliance, success, increased fame; career advancement and public recognition; leadership positions, administrative roles, politics; promotions, government jobs, business growth; enhanced self-confidence, willpower, assertiveness; improved health, vitality, natural healing; spiritual growth, self-awareness, deeper connection to inner values. **Negative Effects (weak/afflicted Sun)**: Overconfidence, ego issues, arrogance, dominance; conflicts with authority figures/superiors; heart, eye, and bone health concerns; family tensions, separation from family; stress, anxiety, body pains. **Career**: Favorable for public recognition, government positions, authority roles. **Health**: Strong Sun improves vitality; weak Sun causes heart/eye/bone issues. **Spirituality**: Enhanced spiritual articulation and clarity. Effects depend on Sun's house placement, sign dignity, and aspects.",
        "rule": "Duration: 6 years. Significations: Soul, father, authority, government, health, self-confidence, leadership."
    },
    "moon_mahadasha": {
        "name": "Moon (Chandra) Mahadasha",
        "description": "Moon Mahadasha lasts 10 years per BPHS and is ruled by Chandra, governing the mind, emotions, intuition, and mental health. **Positive Effects (strong Moon)**: Heightened emotional sensitivity, compassion, intuition; mental peace, clarity, inner tranquility; enhanced emotional intelligence and empathy; boosted creativity, imagination, artistic expression (music, art, writing); deepened familial bonds, especially with mother; meaningful relationships with increased empathy. **Negative Effects (weak/afflicted Moon)**: Emotional highs and lows, frequent mood swings; mental unrest, anxiety, depression, restlessness; psychological tension, sleep disturbances, overthinking; confused or impulsive decision-making; over-dependency on others for emotional support. **Mind**: Strong Moon brings peace; weak Moon causes mental instability. **Creativity**: Significantly boosted imagination and artistic talents. **Relationships**: Deepened family bonds, nurturing environment. Effects depend on Moon's phases (waxing favored), house placement, and aspects.",
        "rule": "Duration: 10 years. Significations: Mind, mother, emotions, public, fluids, mental peace, intuition, creativity."
    },
    "mars_mahadasha": {
        "name": "Mars (Mangal) Mahadasha",
        "description": "Mars Mahadasha lasts 7 years per BPHS and is ruled by Mangal, embodying energy, courage, ambition, and action. **Positive Effects (strong Mars)**: Significant career advancement and success; surge in ambition, determination, bold actions; leadership positions, entrepreneurial ventures; success in defense, military, law enforcement, engineering, sports, real estate; promotions, rapid career growth; increased confidence, willpower, fearless attitude; risk-taking and initiative leading to success. **Negative Effects (weak/afflicted Mars)**: Career instability, workplace conflicts, obstacles; impulsiveness leading to financial losses; aggression, short temper, anger issues; arguments, strained relationships, legal disputes; accidents, injuries, surgeries. **Career**: Highly favorable for leadership, competitive fields. **Courage**: Notable rise in self-esteem and mental strength. **Health**: Strong Mars gives energy; weak Mars causes accidents/surgeries. Per BPHS, strong Mars in Kendra/Trikona brings 'splendor due to grace of ruler,' governmental recognition, wealth and land gains.",
        "rule": "Duration: 7 years. Significations: Brothers, courage, energy, property, surgery, military, sports, action, drive."
    },
    "rahu_mahadasha": {
        "name": "Rahu Mahadasha",
        "description": "Rahu Mahadasha lasts 18 years per BPHS and is ruled by Rahu, the shadow planet of illusion, obsession, and desires. **General Effects**: Period of intense desires and ambitions; Rahu amplifies unfulfilled desires and material cravings; strong drive for success, wealth, recognition; obsession with particular outcomes, bypassing rules. **Positive Effects (well-placed Rahu)**: Sudden career growth, unexpected wealth, foreign travel, luxury, name, and fame; success in unconventional fields, technology. **Negative Effects (afflicted Rahu)**: Confusion, difficulty distinguishing right from wrong; bad habits, addictions, self-destructive behaviors; mental stress, anxiety, restlessness; financial problems, relationship turmoil; health issues (nervous system, digestion); deceit and mirage in life. **Per BPHS**: Rahu in Cancer, Scorpio, Virgo, Sagittarius, or 3rd/6th/10th/11th houses, or with Yoga Karaka in exaltation = happiness, wealth, recognition. Rahu in 8th/12th or with Maraka = troubles, mental agony, loss of position. Nine Antardashas within modify the 18-year effects significantly.",
        "rule": "Duration: 18 years. Significations: Obsession, foreign, illusion, unconventional, technology, desires, materialism."
    },
    "jupiter_mahadasha": {
        "name": "Jupiter (Guru) Mahadasha",
        "description": "Jupiter Mahadasha lasts 16 years per BPHS and is ruled by Guru/Brihaspati, the planet of wisdom, expansion, and fortune. **Positive Effects (strong Jupiter)**: Intellectual elevation, clarity of thought, academic success; heightened interest in philosophy, law, religion; deep moral and ethical responsibility; financial gains, new job opportunities, promotions; business expansion, increased recognition; spiritual awakening, meditation, higher consciousness; happy married life, good family bonding; blessings with children (if in 5th house); strong immunity, positive thinking, peace of mind. **Negative Effects (weak/afflicted Jupiter)**: Over-optimism, unrealistic expectations; impractical decisions, overindulgence; financial instability, delays in promotions, job stress; conflicts in relationships. **Career**: Booster for teaching, law, finance, counseling. **Spirituality**: Strong inclination toward spiritual growth. Per BPHS, strong Jupiter in friendly signs (Sagittarius, Pisces, Cancer) or exalted brings immense positivity, wealth, wisdom, and spiritual alignment.",
        "rule": "Duration: 16 years. Significations: Wisdom, children, fortune, spirituality, teachers, expansion, dharma, higher learning."
    },
    "saturn_mahadasha": {
        "name": "Saturn (Shani) Mahadasha",
        "description": "Saturn Mahadasha lasts 19 years per BPHS and is ruled by Shani, the planet of discipline, responsibility, karma, and longevity. **Positive Effects (strong Saturn)**: Stable career growth through consistent effort; promotions in administration, government, law, real estate, mining, engineering, judiciary; immense wealth and financial stability through long-term planning; strong foundation for future success; humility, endurance, moral strength. **Negative Effects (weak/afflicted Saturn)**: Career stagnation, job delays, increased workload; pressure to fulfill duties and karmic debts; conflict with colleagues/superiors, job loss possible; chronic illnesses, delays, setbacks. **Karma**: The 'Karmic Judge' (Karma Ka Karta) - consequences of past actions manifest; karmic retribution and difficult lessons. **Discipline**: Enforces patience, structure, self-reflection, introspection. **Spirituality**: Spiritual growth, detachment from material pleasures, increased morality. Per BPHS, exalted Saturn or in own sign brings recognition, opulence, fame, success; debilitated Saturn brings distress and obstacles.",
        "rule": "Duration: 19 years. Significations: Karma, longevity, discipline, servants, delays, chronic issues, hard work, perseverance."
    },
    "mercury_mahadasha": {
        "name": "Mercury (Budha) Mahadasha",
        "description": "Mercury Mahadasha lasts 17 years per BPHS and is ruled by Budha, governing intelligence, communication, logic, and analytical abilities. **Positive Effects (strong Mercury)**: Enhanced speaking, writing, expressive abilities; sharp intellect, analytical prowess, quick wit; increased desire to learn, academic success; creativity, imagination, success in media, business, technology, teaching, marketing; logical thinking, strategic problem-solving, career advancement; networking and social engagement. **Negative Effects (weak/afflicted Mercury)**: Miscommunication, misunderstandings, speech difficulties; overthinking, restlessness, anxiety, confusion; poor decision-making, financial losses; deceptive tendencies or being misled; nervous system issues, skin problems, psychosomatic symptoms. **Communication**: 'Vaani Karkaa' - brings speaking abilities. **Intellect**: Fosters keen intelligence and mental growth. Per BPHS Chapter 60, strong Mercury in exaltation, own sign, or favorable houses brings wealth, reputation, knowledge, and happiness; challenging placements bring anxiety, disease, and loss.",
        "rule": "Duration: 17 years. Significations: Intelligence, communication, business, education, writing, speech, adaptability, youth."
    },
    "ketu_mahadasha": {
        "name": "Ketu Mahadasha",
        "description": "Ketu Mahadasha lasts 7 years per BPHS and is ruled by Ketu, the shadow planet of spirituality, detachment, and past-life karma. **Spiritual Growth**: Strong pull toward spirituality, self-discovery, meditation; enhanced intuition, psychic abilities, connection to higher realms; deep interest in philosophy, mysticism, occult sciences; spiritual liberation (moksha) and enlightenment tendencies. **Detachment**: Release of attachments to material possessions, ego-based desires; shedding repetitive karmic patterns; relationships undergo changes, lessons in unconditional love; natural withdrawal from worldly involvement. **Challenges**: Confusion, lack of motivation, career instability; sudden losses, health issues (anxiety, nervous system, eye, skin); feelings of loneliness, being ignored; emotional intensity. **Well-placed Ketu (9th/12th house, Kendra/Trikona)**: Peaceful spiritual transformation, wisdom, auspicious results. **Ill-placed Ketu**: Isolation, health problems, significant losses. The period guides toward profound spiritual insights, self-realization, and inner contentment.",
        "rule": "Duration: 7 years. Significations: Spirituality, moksha, detachment, past karma, isolation, intuition, occult, renunciation."
    },
    "venus_mahadasha": {
        "name": "Venus (Shukra) Mahadasha",
        "description": "Venus Mahadasha lasts 20 years per BPHS (the longest), ruled by Shukra, the planet of love, beauty, wealth, and luxury. **Positive Effects (strong Venus)**: Enhanced harmonious relationships with family, friends, partners; new romantic connections or deepened existing bonds; increased domestic harmony, understanding, mutual respect; significant financial growth, acquisition of luxury items; improved lifestyle, high-return investments; career advancement in beauty, fashion, entertainment, luxury goods; enhanced artistic abilities, creative expression; social popularity, charm, charisma. **Negative Effects (weak/afflicted Venus)**: Infidelity, lack of commitment, emotional unrest, marital discord; economic difficulties, poor financial decisions, excessive expenditure; overindulgence, addiction to pleasures, vanity; health issues (reproductive organs, skin, kidneys). **Love**: Higher likelihood of finding suitable partner; married individuals enjoy harmony. **Wealth**: Strongly linked to financial prosperity and material comforts. Per BPHS, strong Venus promises 'all enjoyment, like those of a king'; unfavorable sub-periods bring 'agony' or 'quarrels.'",
        "rule": "Duration: 20 years. Significations: Love, marriage, beauty, wealth, luxury, arts, vehicles, pleasures, creativity."
    },

    # --- Jaimini Yogas ---

    "aputra": {
        "name": "Aputra Yoga",
        "description": "Aputra Yoga in Jaimini astrology indicates challenges regarding progeny. It may signify few children, delay in childbirth, or worries concerning children. This is typically analyzed through the Putrakaraka and 5th house.",
        "rule": "Affliction to Putrakaraka or 5th house from Atmakaraka."
    },
    "bhraatruvriddhi": {
        "name": "Bhraatruvriddhi Yoga",
        "description": "Bhraatruvriddhi Yoga signifies the prosperity and growth of siblings. The native's brothers and sisters are successful, support the native, and add to family strength. Analyzed through the Bhatrikaraka.",
        "rule": "Strong Bhatrikaraka or 3rd house from Atmakaraka receiving benign aspects."
    },
    "dhanah": {
        "name": "Dhana Yoga (Jaimini)",
        "description": "Jaimini Dhana Yoga indicates great wealth formation. It involves the interaction of the Atmakaraka, Hora Lagna, and the 2nd house. The native accumulates substantial financial resources.",
        "rule": "Association of Atmakaraka, 2nd Lord, or Hora Lagna."
    },
    "jaiminirajayoga": {
        "name": "Jaimini Raja Yoga",
        "description": "Jaimini Raja Yoga confers high political or executive power. It is formed by the mutual aspect or conjunction of the Atmakaraka and Putrakaraka, or Atmakaraka and Amatyakaraka. It indicates a rise to leadership.",
        "rule": "Conjunction/Aspect of Atmakaraka with Putrakaraka, Amatyakaraka, or 5th Lord."
    },
    "poornargala": {
        "name": "Poornargala Raja Yoga",
        "description": "Poornargala ('Full Intervention') is a powerful Jaimini Raja Yoga. It forms when a Yogada planet receives beneficial Argala (support) from three sources (signs 2, 4, 11). It grants unobstructed success, immense wealth, and national/international distinction. The native faces no barriers to their rise.",
        "rule": "Yogada in a movable sign receiving Argala from 2nd, 4th, and 11th houses."
    },
    "tripadargala": {
        "name": "Tripadargala Raja Yoga",
        "description": "Tripadargala represents a 'Three-Quarter' intensity intervention. The native enjoys significant wealth, a well-placed life, and high status, though barriers may exist compared to Poornargala. Success is substantial and enduring.",
        "rule": "Yogada in a fixed sign receiving Argala from two sources."
    },
    "ardhargala": {
        "name": "Ardhargala Raja Yoga",
        "description": "Ardhargala represents a 'Half' intensity intervention. It ensures a good position and reputation, providing a stable foundation for success. The native is respected but may need to exert more effort than higher Argala types.",
        "rule": "Yogada in a dual sign receiving Argala from one source."
    },
    "padargala": {
        "name": "Padargala Raja Yoga",
        "description": "Padargala or Basic Argala indicates the initial catalyst for reputation and success. It shows support from family or environment. While less intense than others, it provides the essential support structure for life achievements.",
        "rule": "Planets in 2nd, 4th, or 11th from a significator."
    },
    "karakamsa 12th": {
        "name": "Karakamsa (12th House)",
        "description": "Placement of planets in the 12th from Karakamsa indicates the nature of spiritual liberation (Moksha) or post-death trajectory. Benefics here (like Ketu) suggest high spiritual attainment.",
        "rule": "Planets in the 12th house from Karakamsa."
    },
    "karakamsa 2nd": {
        "name": "Karakamsa (2nd House)",
        "description": "Placement in the 2nd from Karakamsa indicates the source of livelihood and wealth. Specific planets give specific careers (e.g., Sun: Government, Moon: Arts/Liquid).",
        "rule": "Planets in the 2nd house from Karakamsa."
    },

    # --- Named Yogas ---
    "amala": {
        "name": "Amala Yoga",
        "description": "Amala Yoga ('Pure') is formed when a natural benefic occupies the 10th house from Lager or Moon. It makes the native virtuous, pious, kind-hearted, and honored by the state. They enjoy lasting fame and a spotless reputation.",
        "rule": "Benefic planet (Jupiter, Venus, Mercury) in the 10th house from Moon or Lagna."
    },
    "chamara": {
        "name": "Chamara Yoga",
        "description": "Chamara Yoga is a Raja Yoga that makes the native grow in prosperity like a waxing moon. They are philosophical, eloquent, and born to rule or lead. Longevity and fame are assured. They possess the fly-whisk (Chamara) of royalty.",
        "rule": "Lagna Lord exalted/own sign in Kendra, aspected by Jupiter."
    },
    "dhenu": {
        "name": "Dhenu Yoga",
        "description": "Dhenu Yoga ('Cow') signifies abundance and plenty. It is a Dhana Yoga formed involving the 2nd lord. The native possesses gold, grains, and wealth, commands a large family, and lives a luxurious life.",
        "rule": "Benefic 2nd Lord associated with other benefics in good houses."
    },
    "shaurya": {
        "name": "Shaurya Yoga",
        "description": "Shaurya Yoga ('Valor') makes the native exceptionally brave, courageous, and famous. They excel in competitive fields, military, or leadership roles where boldness is required. They are admired by siblings and society.",
        "rule": "Benefic influence on the 3rd house or strong 3rd Lord."
    },
    "jalaya": {
        "name": "Jaladhi Yoga",
        "description": "Jaladhi Yoga ('Ocean') brings material prosperity, agricultural wealth, and happiness. The native owns lands, cattle, and vehicles. Their home life is peaceful, and they are emotionally stable and generous.",
        "rule": "Benefics in/aspecting 4th house; 4th Lord strong."
    },
    "chhatra": {
        "name": "Chhatra Yoga",
        "description": "Chhatra Yoga ('Umbrella') provides the native with a protective canopy of fortune. They are responsible, intellectual, and enjoy a comfortable, high-status life. They offer protection to their dependents and family.",
        "rule": "Benefics influencing the 5th house or continuous planetary placement from 7th to 1st."
    },
    "mitra": {
        "name": "Mitra Yoga",
        "description": "Mitra Yoga ('Friend') signifies that the native is a true friend, reliable, and surrounded by a loyal circle. They are skillful, wealthy, and have a pleasing personality that attracts support from others.",
        "rule": "Planets in friendly signs or specific Nakshatra alignments."
    },
     "srinatha": {
        "name": "Shrinatha Yoga",
        "description": "Shrinatha Yoga is a powerful Raja Yoga associated with Lord Vishnu. It bestows immense fame, wealth, and spiritual merit. The native achieves a high position, is virtuous, and is favored by the divine.",
        "rule": "7th Lord exalted in 10th and 9th Lord/10th Lord conjunction."
    },
    "adhi": {
        "name": "Lagna Adhi Yoga",
        "description": "Lagna Adhi Yoga creates a leader and a scholar. The native is long-lived, victorious over enemies, and enjoys high status. It signifies a rise to power through intelligence and strategy.",
        "rule": "Benefics (Jupiter, Mercury, Venus) in 6th, 7th, and 8th from Lagna."
    },
    "bahuvidya": {
        "name": "Bahu Vidya Yoga",
        "description": "Bahu Vidya Yoga grants knowledge in multiple disciplines. The native is versatile, intelligent, and may be skilled in languages, sciences, or arts. It indicates a restless but brilliant mind.",
        "rule": "Conjunction or aspect of Mercury and Rahu."
    },

    # --- Jaimini Yogada / Lagna Specific ---
    "taralagna_dhana": {
        "name": "Dhana Yoga (Tara Lagna)",
        "description": "This Dhana Yoga is reckoned from the Tara Lagna (Nakshatra Lagna). It indicates specific sources of wealth and financial stability coming from the direction of the Moon's influence. Benefic associations here promise easy accumulation of assets and liquid wealth.",
        "rule": "Benefics in the 11th from Tara Lagna or favorable associations with the Tara Lagna Lord."
    },
    "taralagna_nirdhana": {
        "name": "Nirdhana Yoga (Tara Lagna)",
        "description": "A poverty (Nirdhana) combination reckoned from Tara Lagna. When the Tara Lagna or its lord is afflicted by enemies or depleted planets, it indicates financial drains, loss of assets, or difficulty in retaining wealth despite earnings.",
        "rule": "Tara Lagna occupied by inimical planets or its lord in Debilitation/Enemy sign."
    },
    "divyalagna_raja": {
        "name": "Raja Yoga (Divya Lagna)",
        "description": "Divya Lagna ('Divine Ascendant') is a special calculation used to assess high-level power. A Raja Yoga formed in relation to this point indicates politically or spiritually significant leadership, often 'divinely ordained' or coming with great suddenness.",
        "rule": "Divya Lagna Lord exalted or associated with Yogada planets."
    },
    "horalagna_raja": {
        "name": "Raja Yoga (Hora Lagna)",
        "description": "Hora Lagna is the seat of financial power and longevity. Raja Yogas occurring from the Hora Lagna grant immense material status, administrative capability, and the power to sustain large organizations or governments.",
        "rule": "Benefics or Yogadas aspecting the Hora Lagna."
    },
    "karakamsa_landlord": {
        "name": "Karakamsa-Guru Krishi Yoga",
        "description": "This yoga is derived from Jaimini Sutras (1.2.67: 'Same gurow viseshena'). When Jupiter (Guru) occupies the 9th house ('Same') from the Karakamsa Lagna, it creates a powerful yoga for success in agriculture and land ownership. The native becomes a distinguished landlord, possessing vast tracts of land or managing substantial agricultural resources. It signifies prosperity derived directly from the earth and a righteous, expanding influence in their domain.",
        "rule": "Jupiter in the 9th house from Karakamsa."
    },
    "karakamsa_agriculture": {
        "name": "Karakamsa Agriculture Yoga",
        "description": "Karakamsa Agriculture Yoga is formed when malefics occupy the 3rd and 6th houses from the Karakamsa or Atmakaraka. While typically these positions give valor (Senadhipa), in the context of livelihood, Jaimini Sutras indicate success in agriculture, farming, or physically demanding professions involving the earth. The native works hard and reaps the rewards of the soil.",
        "rule": "Malefics in 3rd and 6th from Karakamsa/Atmakaraka."
    },
    "karakamsa_4th": {
        "name": "Karakamsa Vahan Yoga",
        "description": "Planetary influence on the 4th house from Karakamsa determines the native's residence and vehicles. Moon and Venus here promise palatial mansions; exalted planets give high-rise buildings. It defines the quality of one's physical comfort and home.",
        "rule": "Planets in the 4th house from Karakamsa."
    },
    "karakamsa_9th": {
        "name": "Karakamsa Dharma Yoga",
        "description": "The 9th house from Karakamsa dictates one's spiritual path and Dharma. Benefics here make the native truthful, devoted to Gurus, and righteous. Malefics may indicate an ungrateful nature or a difficult spiritual journey regardless of material success.",
        "rule": "Planets in the 9th house from Karakamsa."
    },
    "amatya": {
        "name": "Amatya Yoga",
        "description": "Amatya Yoga involves the Amatyakaraka (Career Significator). It raises the native to the level of a minister or high advisor. The person becomes a key decision-maker, valued for their intellect and administrative skills.",
        "rule": "Amatyakaraka strong in Kendra/Trikona or associated with Atmakaraka."
    },
    "senadhipa": {
        "name": "Senadhipa Yoga",
        "description": "Senadhipa Yoga creates a 'Commander of Forces'. Formed by malefics in the 3rd and 6th houses (Upachayas) from the Lagna or 7th Lord, it gives the grit, tactical mind, and physical valor required to lead armies or large teams.",
        "rule": "Malefics in 3rd or 6th from Ascendant or 7th Lord."
    },
    "manipravala": {
        "name": "Manipravala Raja Yoga",
        "description": "Manipravala ('Gem & Coral') is a rare Jaimini Raja Yoga described by Raghava Bhatta. It is formed when benefics and malefics take specific positions (like 2nd, 3rd, 4th from AK). It bestows royal status, diverse talents, and the ability to unite different factions.",
        "rule": "Benefics and Malefics in specific sequence (2, 3, 4, etc.) from Atmakaraka or Lagna."
    },
    "matsya": {
        "name": "Matsya Yoga",
        "description": "Matsya Yoga ('Fish') makes the native kind, powerful, and an ocean of love. They occupy a unique position in society, often related to astrology, occult, or spiritual counseling. They navigate life's waters with intuition.",
        "rule": "Benefics in Lagna/9th, Malefics in 4th/8th, mixed planets in 5th."
    },
    "koorma": {
        "name": "Koorma Yoga",
        "description": "Koorma Yoga ('Tortoise') gives stability, righteousness, and happy domestic life. The native is steadfast, reliable, and rises slowly but permanently to a position of fame and leadership.",
        "rule": "Benefics in 5th, 6th, and 7th houses in own/exaltation signs."
    },
    "arudha_wealth": {
        "name": "Dhana Yoga (Arudha Lagna)",
        "description": "Planetary gains reckoned from the Arudha Lagna (AL) show how the world perceives the native's wealth. Benefics in the 11th from AL indicate distinct sources of visible income and societal recognition of status.",
        "rule": "Benefics in the 11th from Arudha Lagna."
    },
    "upapada_happy": {
        "name": "Upapada Happiness Yoga",
        "description": "The Upapada Lagna (UL) signifies marriage. Benefic influences on the UL ensure a happy, stable marriage and a noble spouse. It creates harmony in the domestic sphere.",
        "rule": "Benefics in the Upapada Lagna or aspecting it."
    },

    "brahma": {
        "name": "Brahma Yoga",
        "description": "Brahma Yoga confers great wisdom, learning, and longevity. The native is respected by scholars and priests, possesses a pure nature, and enjoys good health. It indicates a life dedicated to higher knowledge and spiritual truth, often leading to fame in educational fields.",
        "rule": "Jupiter/Venus in Kendras from 9th/11th Lords; Mercury in Kendra from Lagna/10th."
    },
    "shiva": {
        "name": "Shiva Yoga",
        "description": "Shiva Yoga makes the native a conqueror and a commander of forces. They are virtuous, possess deep spiritual insight, and are often victorious in battles or litigation. The native is wealthy, holds a high position in government or military, and has a commanding presence.",
        "rule": "5th Lord in 9th, 9th Lord in 10th, 10th Lord in 5th."
    },
    "harihara": {
        "name": "Harihara Brahma Yoga",
        "description": "Harihara Brahma Yoga combines the preservation and destruction aspects of divinity, creating a truthful, eminent scholar. The native is influential, persuasive in speech, and desires to do good for the world. They may establish institutions or be master debaters.",
        "rule": "Benefics in 8th/12th from 2nd Lord; OR Jupiter/Moon/Mercury in 4th/9th/8th from 7th Lord."
    },

    # --- Solar/Lunar/Nitya (Preserved/Enhanced) ---


    "ubhayachari": {
        "description": "Ubhayachari Yoga is a solar yoga where planets (other than Moon) occupy both the 2nd and 12th houses from the Sun. The native is balanced, wealthy, famous, and has a strong physique. They are liked by all and enjoy kingly comforts.",
        "rule": "Planets (excluding Moon) in both 2nd and 12th from Sun."
    },
     "vesi": {
        "description": "Vesi Yoga is formed when planets (excluding Moon) occupy the 2nd house from the Sun. The native is truthful, lazy but happy, and possesses long sight or good vision. Results vary by planet.",
        "rule": "Planets (excluding Moon) in 2nd from Sun."
    },
    "vosi": {
        "description": "Vosi Yoga is formed when planets (excluding Moon) occupy the 12th house from the Sun. The native is charitable, famous, and learned, but effects vary by the specific planet involved.",
        "rule": "Planets (excluding Moon) in 12th from Sun."
    },
    "sunapha": {
        "description": "Sunapha Yoga is a lunar yoga where planets (excluding Sun) are in the 2nd house from the Moon. This brings self-made wealth, intelligence, and fame. The native enjoys a comfortable life.",
        "rule": "Planets (excluding Sun) in 2nd from Moon."
    },
    "anapha": {
        "description": "Anapha Yoga is a lunar yoga where planets (excluding Sun) are in the 12th house from the Moon. The native is healthy, polite, renowned, and enjoys sensory pleasures and peace of mind.",
        "rule": "Planets (excluding Sun) in 12th from Moon."
    },
    "durdhara": {
        "description": "Durdhara Yoga is formed when planets (excluding Sun) occupy both the 2nd and 12th from the Moon. The native enjoys abundance of wealth and vehicles, is charitable, and has loyal attendants.",
        "rule": "Planets (excluding Sun) in both 2nd and 12th from Moon."
    },
    "kemadruma": {
        "description": "Kemadruma Yoga happens when no planets are in the 2nd or 12th from the Moon. It cancels other yogas and can cause poverty or struggle, but is often cancelled by planetary presence in Kendras.",
        "rule": "No planets (excluding Sun) in 2nd or 12th from Moon."
    },
}

# Add Nitya Yogas to ENRICHED_DATA
NITYA_YOGAS = {
    "vishkumbha": "1st Nitya Yoga: Vishkumbha. Though literally 'poison pot', natives are often financially secure and influential, overcoming initial hurdles to achieve success.",
    "priti": "2nd Nitya Yoga: Priti. The native is lively, inquisitive, appreciates beauty, and enjoys harmonious relationships and success.",
    "ayushman": "3rd Nitya Yoga: Ayushman. Blesses the native with long life, wealth, physical strength, and leadership qualities.",
    "saubhagya": "4th Nitya Yoga: Saubhagya. Indicates amazing fortune, talents, attractiveness, and a significant impact on others.",
    "shobhana": "5th Nitya Yoga: Shobhana. The native is beautiful, prudent, thorough in tasks, and has a virtuous spouse.",
    "atiganda": "6th Nitya Yoga: Atiganda. A difficult yoga indicating emotional instability and obstacles, but fostering deep resilience and artistic sensitivity.",
    "sukarma": "7th Nitya Yoga: Sukarma. The native is religious, compassionate, a decent worker, and earns respect through righteous deeds.",
    "dhriti": "8th Nitya Yoga: Dhriti. Grants patience, sound health, wisdom, and a peaceful family life.",
    "shoola": "9th Nitya Yoga: Shoola. Indicates challenges and obstacles, but also bravery and spiritual depth.",
    "ganda": "10th Nitya Yoga: Ganda. A challenging yoga indicating health worries and obstacles, but potential for spiritual growth through adversity.",
    "vriddhi": "11th Nitya Yoga: Vriddhi. Signifies growth, expansion, intelligence, and financial prowess.",
    "dhruva": "12th Nitya Yoga: Dhruva. Implies stability, permanence, steadfastness, and reliability.",
    "vyaghata": "13th Nitya Yoga: Vyaghata. Indicates sudden disruptions and hurdles, but builds great resilience and multi-talentedness.",
    "harshana": "14th Nitya Yoga: Harshana. A highly benefic yoga making the native happy, intelligent, and dominant.",
    "vajra": "15th Nitya Yoga: Vajra. Bestows immense physical strength and stamina, though it may bring some harshness. Distinct from the Nabhasa Vajra.",
    "siddhi": "16th Nitya Yoga: Siddhi. Brings success, accomplishment, divine blessings, and mastery.",
    "vyatipata": "17th Nitya Yoga: Vyatipata. Generally inauspicious for material undertakings, indicating spiritual potential through calamity. Excellent for meditation.",
    "variyan": "18th Nitya Yoga: Variyan. A highly auspicious yoga ruled by Kubera. It indicates wealth, luxury, and artistic talent.",
    "parigha": "19th Nitya Yoga: Parigha. Signifies a 'Barrier'. The native faces obstacles but develops immense strength to break them. Problem-solver.",
    "shiva": "20th Nitya Yoga: Shiva. Represents higher wisdom, leadership, victory, and spiritual growth.",
    "siddha": "21st Nitya Yoga: Siddha. Brings fame, wealth, religious merit, and a sincere nature.",
    "sadhya": "22nd Nitya Yoga: Sadhya. Makes the native determined, patient, diplomatic, and successful.",
    "shubha": "23rd Nitya Yoga: Shubha. Blesses with truthfulness, beauty, righteousness, and health.",
    "shukla": "24th Nitya Yoga: Shukla. Indicates dependability, artistic talent, and a pure, bright nature.",
    "brahma_nitya": "25th Nitya Yoga: Brahma. Symbolizes great wisdom, virtue, ambition, and respect.",
    "indra": "26th Nitya Yoga: Indra. Signifies courage, authority, leadership, and king-like status.",
    "vaidhriti": "27th Nitya Yoga: Vaidhriti. An inauspicious yoga indicating weakness or lack of support, but gives a helpful spirit and capacity for selfless service."
}

for k, v in NITYA_YOGAS.items():
    if k not in ENRICHED_DATA:
         ENRICHED_DATA[k] = {"description": v}

# Rule-Based / Nadi Matching - ONLY SPECIAL NAMED YOGAS
# Generic "Planet1-Planet2 Yoga" combinations are NOT included.
NADI_DATA = {
    # ===== TWO-PLANET SPECIAL NAMED YOGAS =====
    "sun mercury": {
        "name": "Budhaditya Yoga",
        "description": "The famous Budhaditya Yoga (also called Nipuna Yoga) is formed when Sun and Mercury conjoin. The native is highly intelligent, articulate, and skilled in communication, mathematics, or administration. They have a bright, logical mind and often excel in governmental or scholarly pursuits.",
        "rule": "Conjunction of Sun and Mercury"
    },
    "moon mars": {
        "name": "Chandra-Mangala Yoga",
        "description": "Chandra-Mangala Yoga makes the native enterprising, wealthy, and financially shrewd. The Moon's mind combined with Mars' drive creates a person who earns through their own efforts. They have strong emotions but are prone to restlessness or conflict with women/mother.",
        "rule": "Conjunction of Moon and Mars"
    },
    "moon jupiter": {
        "name": "Gajakesari Yoga",
        "description": "The auspicious Gajakesari Yoga ('Elephant-Lion') is formed when Moon and Jupiter conjoin or aspect each other from Kendras. The native is virtuous, wealthy, famous, and long-lived. They have a stable mind, good reputation, and protection from enemies.",
        "rule": "Conjunction of Moon and Jupiter"
    },
    "moon saturn": {
        "name": "Punarbhoo Yoga (Vish Yoga)",
        "description": "Moon and Saturn together create Punarbhoo Yoga, also known as Vish (Poison) Yoga. It creates deep thoughtfulness, seriousness, and potential melancholy. The native is disciplined and dutiful but may feel emotionally restricted or lonely. Good for spiritual detachment.",
        "rule": "Conjunction of Moon and Saturn"
    },
    "mars jupiter": {
        "name": "Guru-Mangala Yoga",
        "description": "Guru-Mangala Yoga is a powerful combination of energy guided by wisdom. Mars provides the drive and Jupiter provides the direction. The native is enterprising, enthusiastic, and successful in leadership. They have good judgment in action and often excel in law, military, or sports.",
        "rule": "Conjunction of Mars and Jupiter"
    },
    "mars venus": {
        "name": "Bhrigu-Mangala Yoga",
        "description": "Bhrigu-Mangala Yoga creates intense passion and creativity. The native is romantic, artistic, and physically attractive. They pursue their desires with energy. Can indicate mixed results in marriage due to the fiery nature, but excellent for arts and performance.",
        "rule": "Conjunction of Mars and Venus"
    },
    "mars saturn": {
        "name": "Agni-Maruta Yoga",
        "description": "Agni-Maruta Yoga (Fire-Wind) is a difficult combination of opposing forces. It creates immense persistence, technical skill, and endurance but causes internal stress, accidents, or conflict. Success comes through long, hard struggle. Common in engineers and surgeons.",
        "rule": "Conjunction of Mars and Saturn"
    },
    "mars rahu": {
        "name": "Angarak Yoga",
        "description": "The explosive Angarak Yoga is formed when Mars and Rahu conjoin. The native has exceptionally high energy, ambition, and potential for aggression. They are rule-breakers and dynamic achievers, but must control their volatility. Can indicate accidents, surgeries, or legal issues if afflicted.",
        "rule": "Conjunction of Mars and Rahu"
    },
    "mars ketu": {
        "name": "Pishacha Yoga",
        "description": "Pishacha Yoga indicates suppressed anger and unusual abilities. The native works like a 'surgical knife' - precise, detached, and uniform. Good for healing, occult, or technical skills requiring minute precision. Prone to sudden outbursts or working in isolation.",
        "rule": "Conjunction of Mars and Ketu"
    },
    "mercury jupiter": {
        "name": "Saraswati Yoga",
        "description": "Saraswati Yoga creates a scholar's combination. The native is wise, learned, effectively communicative, and respected in intellectual circles. Excellent for teachers, lawyers, writers, and astrologers. Blesses with knowledge of multiple subjects.",
        "rule": "Conjunction of Mercury and Jupiter"
    },
    "mercury venus": {
        "name": "Lakshmi-Narayana Yoga",
        "description": "Lakshmi-Narayana Yoga creates a refined, artistic, and polite nature. The native is jovial, wealthy, and skilled in trade or diplomacy. A very auspicious combination for social success, business acumen, and artistic pursuits.",
        "rule": "Conjunction of Mercury and Venus"
    },
    "jupiter venus": {
        "name": "Dwi-Guru Yoga",
        "description": "Dwi-Guru Yoga combines the two teachers - Jupiter (Deva Guru) and Venus (Asura Guru). The native receives knowledge from both material and spiritual realms. They are generous, artistic, wealthy, and spiritually inclined. Excellent for counselors and advisors.",
        "rule": "Conjunction of Jupiter and Venus"
    },
    "jupiter saturn": {
        "name": "Dharma-Karma Adhipati Yoga",
        "description": "Dharma-Karma Adhipati Yoga balances expansion (Jupiter) and contraction (Saturn). The native is dutiful, philosophical, and contributes to society. Success is steady and enduring. Excellent for those in law, politics, or long-term business ventures.",
        "rule": "Conjunction of Jupiter and Saturn"
    },
    "jupiter rahu": {
        "name": "Guru-Chandal Yoga",
        "description": "Guru-Chandal Yoga is formed when Jupiter conjoins Rahu. The native may be skeptical, challenge tradition, and follow their own unique moral code. Can be a reformer, iconoclast, or someone who corrupts wisdom. Results depend heavily on house placement.",
        "rule": "Conjunction of Jupiter and Rahu"
    },
    "jupiter ketu": {
        "name": "Ganesha Yoga",
        "description": "Ganesha Yoga (also called Parampara Yoga) creates deep spiritual knowledge. The native is detached from materialism and may revive ancient traditions. Very wise, often interested in Jyotish, Tantra, or other occult sciences. Excellent for spiritual pursuits.",
        "rule": "Conjunction of Jupiter and Ketu"
    },
    "saturn rahu": {
        "name": "Shrapit Yoga",
        "description": "Shrapit (Cursed) Yoga creates intense karmic struggle. Life feels destined with sudden upheavals and delays. The native has immense endurance for suffering and can achieve greatness through overcoming fate. Often indicates past-life debts being repaid.",
        "rule": "Conjunction of Saturn and Rahu"
    },
    "saturn ketu": {
        "name": "Pitra Dosha",
        "description": "Per Maharishi Parashara, Saturn-Ketu conjunction indicates Pitra Dosha (curse of ancestors). It suggests an ancestral soul may require final rites (Shraddha). A highly karmic combination creating detachment, internal conflict, and spiritual inclination through hardship.",
        "rule": "Conjunction of Saturn and Ketu"
    },

    # ===== THREE-PLANET SPECIAL NAMED YOGAS =====
    "jupiter mercury venus": {
        "name": "Saraswati Yoga",
        "description": "The classical Saraswati Yoga is formed by the conjunction of Jupiter, Mercury, and Venus. The native is a natural teacher, scholar, or advisor. They possess 'Saraswati-like' qualities of eloquence, learning, and artistic grace. Respected, wealthy, and blessed with knowledge.",
        "rule": "Conjunction of Jupiter, Mercury, and Venus"
    },
    "mercury moon sun": {
        "name": "Prakasha Yoga",
        "description": "Prakasha (Illumination) Yoga is formed when Sun, Moon, and Mercury conjoin. The native has great mental acuity and stability. They are observant, communicative, and balanced, able to lead and execute with intelligence.",
        "rule": "Conjunction of Sun, Moon, Mercury"
    },
    "mars saturn sun": {
        "name": "Sanghataka Yoga",
        "description": "Sanghataka (Conflict) Yoga is a harsh combination of Sun, Mars, and Saturn indicating struggle with authority and internal pressure. It gives immense endurance and technical ability but a hard life path.",
        "rule": "Conjunction of Sun, Mars, Saturn"
    },
    "ketu saturn venus": {
        "name": "Tapasvi Yoga",
        "description": "The authentic Tapasvi Yoga is formed by the conjunction of Venus, Saturn, and Ketu. The native is inclined towards rigorous austerities and spiritual practice. They have deep devotion (Venus), discipline (Saturn), and detachment (Ketu). Excellent for sadhana.",
        "rule": "Conjunction of Venus, Saturn, and Ketu"
    }
}

DASHA_ENTRIES = [
    {
        "name": "Ketu Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 7-year period of Ketu Mahadasha acts as a spiritual bridge, forcing detachment from material illusions to focus on the inner self. It is a time of sudden insights, interest in occult sciences (astrology, mantra), and chaotic changes that break ego attachments. While material struggles or confusion can occur, they are divinely ordained for liberation. Health needs care, especially regarding undiagnosable ailments.",
        "rule": "The 7-year major period ruled by the South Node (Ketu), focusing on Moksha and detachment."
    },
    {
        "name": "Venus Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 20-year period of Venus Mahadasha is the peak of material pleasure, romance, and artistic fruition. It governs relationships, marriage, vehicles, and luxuries. The native often acquires wealth, perfumes, clothes, and enjoys the company of the opposite sex. If afflicted, it can lead to excess indulgence, but generally, it is a period of grace, charm, and social elevation.",
        "rule": "The 20-year major period ruled by Venus (Shukra), focusing on Kama (desire), relationships, and luxury."
    },
    {
        "name": "Sun Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 6-year period of Sun Mahadasha illuminates the soul and career. It is a period of authority, government favor, and high vitality. The native seeks recognition and may attain leadership positions. Relationships with the father are highlighted. It focuses on the development of the ego, will to power, and public reputation.",
        "rule": "The 6-year major period ruled by the Sun (Surya), focusing on Atma (soul), authority, and career."
    },
    {
        "name": "Moon Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 10-year period of Moon Mahadasha brings focus to the psyche, emotions, and the home environment. It is a period of fluctuation, travel, and interaction with the public or masses. Mental peace becomes the primary goal. Gains through women or mother figures are likely. The mind becomes sensitive and receptive to environment.",
        "rule": "The 10-year major period ruled by the Moon (Chandra), focusing on Manas (mind), emotions, and public life."
    },
    {
        "name": "Mars Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 7-year period of Mars Mahadasha is characterized by high energy, drive, and technical accomplishment. This period is excellent for sports, military, engineering, or competitive exams. However, it also brings the risk of accidents, surgeries, or disputes due to impulsiveness. Land and property acquisitions are generally favorable.",
        "rule": "The 7-year major period ruled by Mars (Mangala), focusing on energy, courage, and land."
    },
    {
        "name": "Rahu Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 18-year period of Rahu Mahadasha is a time of immense ambition and unconventional expansion. The native aims for the sky, often breaking social norms. Foreign travel, interaction with foreigners, and sudden mass-scale success are possible. It can also bring illusions, fears, or obsession if uncontrolled, but offers material growth.",
        "rule": "The 18-year major period ruled by the North Node (Rahu), focusing on material expansion and foreign connection."
    },
    {
        "name": "Jupiter Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 16-year period of Jupiter Mahadasha is a time of wisdom, expansion, and saturation. It brings divine grace, birth of children, higher education, and respect from elders. The native gravitates towards dharma, teaching, or counseling. It provides stability and optimism, broadening the native's horizon and financial base.",
        "rule": "The 16-year major period ruled by Jupiter (Guru), focusing on Dharma, wisdom, and progeny."
    },
    {
        "name": "Saturn Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 19-year period of Saturn Mahadasha is the school of patience and karma. It enforces discipline, hard work, and responsibility. Success comes slowly but is long-lasting. It may bring isolation or heavy labor, but it matures the native. Service to the less fortunate, endurance, and structural building are key themes.",
        "rule": "The 19-year major period ruled by Saturn (Shani), focusing on Karma, discipline, and endurance."
    },
    {
        "name": "Mercury Mahadasha",
        "category": "Dasha",
        "system": "Vimshottari",
        "description": "The 17-year period of Mercury Mahadasha stimulates the intellect, commerce, and communication. It is ideal for students, writers, traders, and astrologers. Networking, humor, and adaptability are heightened. The nervous system is active, and the native seeks to learn and classify information for practical gain.",
        "rule": "The 17-year major period ruled by Mercury (Budha), focusing on intellect, trade, and communication."
    }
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
    "ketu": "Detachment, Spiritual, Obstacles, Liberation"
}


def load_yogas(filepath):
    if not os.path.exists(filepath):
        return []
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_yogas(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def clean_name(name):
    # Keep only alphanumeric and standardizes to lower case
    return re.sub(r'[^a-zA-Z0-9]', '', name.lower())


def extract_planets_from_rule(rule):
    bodies = ["sun", "moon", "mars", "mercury",
        "jupiter", "venus", "saturn", "rahu", "ketu"]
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
        synthesis = f"This Nadi combination unites the energies of {sigs[0]} and {sigs[1]}."
    elif len(sigs) >= 3:
        synthesis = f"This combination brings together {', '.join(sigs[:-1])}, and {sigs[-1]}."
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
             if yoga.get('name') == dasha['name'] and yoga.get('category') == 'Dasha':
                 # Overwrite
                 yogas[i] = dasha
                 enriched_count += 1
                 found = True
                 break
        if not found:
             yogas.append(dasha)
             enriched_count += 1

    for yoga in yogas:
        original_name = yoga.get('name', '')
        # Skip placeholders
        if "Yoga Name" in original_name or original_name == "Name":
            continue

        key = clean_name(original_name)
        category = yoga.get('category', '').lower()
        rule_text = yoga.get('rule', '')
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
        if "maal" in key: key = "mala"
        if "hala" in key or key == "hal": key = "hala"
        if "sakata" in key or "sakat" in key or "shakra" in key: key = "sakata"
        if "yuva" in key or "yava" in key: key = "yava"
        if "pasha" in key or "paasha" in key: key = "pasha"
        if "damini" in key or "daam" in key: key = "damini"
        if "trayeeshwari" in key: key = "vasumatiya"
        if "vasumathi" in key: key = "vasumatiya"
        if "vasumati" in key: key = "vasumatiya"
        if "dharmakarma" in key: key = "kendrakonarajayoga"
        if "lagnaadhi" in key or "lagnaadi" in key: key = "adhi"
        if "bhadra" in key: key = "bhadra"
        if "hamsa" in key or "hansa" in key: key = "hamsa"
        if "ruchaka" in key: key = "ruchaka"
        if "malavya" in key: key = "malavya"
        if "sasa" in key or "shasha" in key: key = "sasa"
        if "kamala" in key: key = "kamala"
        if "vapi" in key: key = "vapi"
        if "gola" in key: key = "gola"
        if "yupa" in key: key = "yupa"
        if "shara" in key and "arrow" in original_name.lower(): key = "shara"
        if "shakti" in key: key = "shakti"
        if "danda" in key: key = "danda"
        if "nauka" in key: key = "nauka"
        if "koota" in key: key = "koota"
        if "chatra" in key: key = "chatra"
        if "chapa" in key: key = "chapa"
        if "ardhachandra" in key: key = "ardhachandra"
        if "chakra" in key: key = "chakra"
        if "samudra" in key: key = "samudra"
        if "gola" in key: key = "gola"
        if "yuga" in key: key = "yuga"
        if "sula" in key: key = "sula"
        if "kedara" in key: key = "kedara"
        if "pasha" in key: key = "pasha"
        if "damini" in key or "veena" in key: key = "damini"  # or veena

        if "rajju" in key: key = "rajju"
        if "musala" in key: key = "musala"
        if "nala" in key: key = "nala"

        if "mala" in key and "nabhasa" in category: key = "mala"

        # Specific Logic fixes
        if "harihara" in key:
            key = "harihara"
        elif "brahma" in key:
            key = "brahma"

        if "shiva" in key: key = "shiva"

        if "ruchaka" in key: key = "ruchaka"
        if "bhadra" in key: key = "bhadra"
        if "hamsa" in key: key = "hamsa"
        if "malavya" in key: key = "malavya"
        if "sasa" in key: key = "sasa"

        if "mridanga" in key: key = "mridanga"
        if "sreemanta" in key: key = "sreemanta"
        if "koteswara" in key: key = "koteswara"
        if "garuda" in key: key = "garuda"
        if "gandharva" in key: key = "gandharva"
        if "mahabhagya" in key: key = "mahabhagya"
        if "khadga" in key: key = "khadga"
        if "pushkala" in key: key = "pushkala"
        if "rajalakshana" in key: key = "rajalakshana"
        if "lakshmi" in key and "yoga" in original_name.lower(): key = "lakshmi"

        if "aputra" in key: key = "aputra"
        if "bhraat" in key: key = "bhraatruvriddhi"
        if "jaiminirajayoga" in key: key = "jaiminirajayoga"
        if "poornargala" in key: key = "poornargala"
        if "tripadargala" in key: key = "tripadargala"
        if "ardhargala" in key: key = "ardhargala"
        if "padargala" in key: key = "padargala"
        if "kemadruma" in key: key = "kemadruma"

        # Moon-Venus often comes without "Yoga" suffix
        if "moon" in key and "venus" in key:
             key = "yukta"
             print(f"DEBUG: Found Moon-Venus. Key set to {key}.")

        if "moonvenus" in key: key = "yukta"

        if "dhana" in key:
            if "2" in rule_text and "11" in rule_text:
                key = "mahadhana"
                print(f"DEBUG: Found Maha Dhana. Key set to {key}.")

        if "unnamed" in key:
            print(
                f"DEBUG: Checking Unnamed: {original_name} rule={rule_lower}")
            if "agriculture" in yoga.get('description', '').lower() or "agriculture" in original_name.lower():
                key = "karakamsa_agriculture"
            elif "2nd" in rule_lower and "4th" in rule_lower and "5th" in rule_lower:
                key = "jaiminirajayoga"
            elif "3rd" in rule_lower and "6th" in rule_lower and "equal" in rule_lower:
                 # Matched 'equal or joined by malefics'
                 # Previously mapped to karakamsa/agriculture, but 3rd/6th malefics is Senadhipa/Karakamsa Agriculture.
                 key = "karakamsa_agriculture"
            elif "agriculture" in yoga.get('description', '').lower() or "agriculture" in original_name.lower():
                 key = "karakamsa_agriculture"
            elif "2nd" in rule_lower and "4th" in rule_lower and "5th" in rule_lower:
                 key = "jaiminirajayoga"
            elif "3rd" in rule_lower and "6th" in rule_lower and "equal" in rule_lower: 
                 key = "karakamsa_agriculture"
            elif "9th" in rule_lower and "karakamsa" in rule_lower and ("guru" in rule_lower or "jupiter" in rule_lower):
                 key = "karakamsa_landlord"
             
        # New authentic keys
        if "manipravala" in key: key = "manipravala"
        if "senapathi" in key or "senadhipa" in key: key = "senadhipa"
        if "amatya" in key: key = "amatya"
        if "matsya" in key: key = "matsya"
        if "koorma" in key: key = "koorma"
        if "arudha" in key and "11" in rule_text: key = "arudha_wealth"
        if "wealth" in key and "al" in key: key = "arudha_wealth" 
        if "upapada" in key: key = "upapada_happy"
        
        # --- ENGLISH TO VEDIC MAPPINGS (AGGRESSIVE) ---
        if "wealth" in key and "arudha" not in key and "dhana" not in key: 
            if "great" in key or "maha" in key: key = "mahadhana"
            else: key = "dhana_generic" 
        
        if "poverty" in key and "daridra" not in key: key = "daridra"
        if "king" in key or "royal" in key: key = "rajayoga_generic" 
        if "vehicle" in key: key = "karakamsa_4th" 
        if "conflict" in key: key = "sanghataka"
        if "bird" in key and "vihaga" not in key: key = "vihaga"
        if "rope" in key and "rajju" not in key: key = "rajju"
        if "serpent" in key and "sarpa" not in key: key = "sarpa"
        if "mace" in key and "gada" not in key: key = "gada"
        if "cart" in key and "sakata" not in key: key = "sakata"
        if "mountain" in key and "shringataka" not in key: key = "shringataka"
        if "plough" in key and "hala" not in key: key = "hala"
        if "thunderbolt" in key and "vajra" not in key: key = "vajra_nabhasa"
        if "barley" in key and "yava" not in key: key = "yava"
        if "garland" in key and "mala" not in key: key = "mala"
        if "stepwell" in key and "vapi" not in key: key = "vapi"
        if "staff" in key and "danda" not in key: key = "danda"
        if "sphere" in key and "gola" not in key: key = "gola"
        if "pair" in key and "yuga" not in key: key = "yuga"
        if "trident" in key and "sula" not in key: key = "sula"
        if "field" in key and "kedara" not in key: key = "kedara"
        if "noose" in key and "pasha" not in key: key = "pasha"
        if "sword" in key and "khadga" not in key: key = "khadga"
        if "arrow" in key and "shara" not in key: key = "shara"
        
        # Specific User Request Mappings
        if "educational" in key and "teacher" in key: key = "jupiter mercury venus" # Saraswati
        if "saraswati" in key and "nadi" in key: key = "mercury jupiter" # Saraswati (Nadi 2 planet)
        if "respectable" in key and "intelligent" in key: key = "mercury sun venus"
        if "nasty" in key and "artist" in key: key = "mercury moon venus"
        if "intelligent" in key and "calculate" in key: key = "mars mercury venus"
        
        # User Provided Nadi overrides (Explicit String Matching)
        if "life" in key and "power" in key: key = "sun mars jupiter"
        if "egoism" in key and "control" in key: key = "panchagraha_mars_rahu" # Custom handling needed or closest 3-planet?
        if "wealth" in key and "extraction" in key: key = "arudha benefic 11" 
        if "handicapped" in key and "wife" in key: key = "panchagraha_mars_moon"
        if "marriage" in key and "abroad" in key: key = "panchagraha_venus_saturn"
        if "master" in key and "dictator" in key: key = "chatur_mars_rahu" # 4 planets
        if "good" in key and "family" in key: key = "sun moon venus"
        if "courageous" in key and "health" in key: key = "sun mars venus"
        if "rupture" in key and "husband" in key: key = "mercury sun venus"
        if "educated" in key and "wife" in key: key = "sun jupiter venus"
        if "career" in key and "wife" in key: key = "sun saturn venus"
        if "fortune" in key and "naga" in key: key = "sun rahu venus"
        if "orthopaedic" in key: key = "sun ketu venus"
        if "capricious" in key and "travel" in key: key = "sun moon venus"
        if "artistic" in key and "accusation" in key: key = "moon mars venus"
        if "intuitive" in key and "discord" in key: key = "mercury moon venus"
        if "capricious" in key and "guide" in key: key = "moon jupiter venus"
        # "Good Natured Distant Career"
        if "distant" in key and "career" in key: key = "moon saturn venus"
        if "suicide" in key: key = "moon rahu venus"
        if "divine" in key and "capricious" in key: key = "moon ketu venus"
        if "stylish" in key and "short-tempered" in key: key = "sun mars venus"
        if "hasty" in key and "courage" in key: key = "moon mars venus"
        if "perseverant" in key and "intelligent" in key: key = "mars mercury venus"
        if "dictatorship" in key and "admin" in key: key = "mars jupiter venus"
        if "hard-working" in key and "desperation" in key: key = "mars saturn venus"
        if "good" in key and "hasty" in key: key = "mars rahu venus"
        if "swallow" in key and "anger" in key: key = "mars ketu venus"
        if "intelligent" in key and "business" in key: key = "mercury saturn venus"
        if "secret" in key and "affairs" in key: key = "mercury rahu venus"
        if "bluff" in key and "master" in key: key = "mercury ketu venus"
        if "pious" in key and "attractive" in key: key = "sun jupiter venus"
        if "respectable" in key and "travel" in key: key = "moon jupiter venus"
        if "proud" in key and "obedient" in key: key = "mars jupiter venus"
        if "awaiting" in key: key = "jupiter mercury venus"
        if "educated" in key and "righteous" in key: key = "jupiter saturn venus"
        if "questionable" in key and "greed" in key: key = "jupiter rahu venus"
        if "renunciate" in key: key = "jupiter ketu venus"
        # -----------------------------------------------

        # Specific Jaimini / Named checks
        if "dhenu" in key: 
            key = "dhenu"
            print(f"DEBUG: Found Dhenu. Key set to {key}. Dict has it? {key in ENRICHED_DATA}")

        if "tara" in key and "lagna" in key:
            if "nirdhana" in key or "poverty" in key:
                key = "taralagna_nirdhana"
            else:
                key = "taralagna_dhana"
        
        if "divya" in key and "lagna" in key: key = "divyalagna_raja"
        if "hora" in key and "lagna" in key: key = "horalagna_raja"
        if "manipravala" in key: key = "manipravala"
        if "senapathi" in key or "senadhipa" in key: key = "senadhipa"
        if "amatya" in key: key = "amatya"
        if "matsya" in key: key = "matsya"
        if "koorma" in key: key = "koorma"
        if "arudha" in key and "11th" in rule_text: key = "arudha_wealth"
        if "wealth" in key and "al" in key: key = "arudha_wealth" 
        if "upapada" in key: key = "upapada_happy"
        if "karakamsa" in key and "4th" in key: key = "karakamsa_4th"
        if "karakamsa" in key and "9th" in key: key = "karakamsa_9th"

        # Specific Jaimini checks (Legacy)
        if "karakamsa" in key and "12th" in key: key = "karakamsa 12th"
        if "karakamsa" in key and "2nd" in key: key = "karakamsa 2nd"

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
            yoga['description'] = data['description']
            if 'rule' in data:
                yoga['rule'] = data['rule']
            if 'name' in data and ("unnamed" in original_name.lower() or "yoga name" in original_name.lower()):
                yoga['name'] = data['name']
            enriched_count += 1
        
        # 5. Fallback: Nadi Rule Matching & Synthesis
        elif "nadi" in yoga.get('system', '').lower() or "+" in rule_text:
            planets = extract_planets_from_rule(rule_text)
            if planets:
                nadi_key = " ".join(planets)
                if nadi_key in NADI_DATA:
                    data = NADI_DATA[nadi_key]
                    original_desc = yoga.get('description', '')
                    # Prioritize NADI_DATA if original is weak
                    if len(original_desc) < len(data['description']):
                         yoga['description'] = data['description']
                         if len(rule_text) < 20: 
                             yoga['rule'] = data['rule']
                         # Standardize name for Nadi entries if unnamed
                         if "unnamed" in original_name.lower():
                             yoga['name'] = data['name']
                         enriched_count += 1
                else:
                    # Dynamically synthesize detailed description if short
                    current_desc = yoga.get('description', '')
                    new_desc = synthesize_nadi_description(planets, current_desc)
                    if new_desc != current_desc:
                         yoga['description'] = new_desc
                         enriched_count += 1
                    
        if 'source_files' in yoga:
            del yoga['source_files']
            
        final_yogas.append(yoga)

    # Post-Enrichment Deduplication
    unique_yogas = {}
    
    # === COMPREHENSIVE ENGLISH NAME FILTERING ===
    # Remove entries with descriptive English names that are NOT authentic Vedic yoga names
    english_name_keywords = [
        # Descriptive English phrases from the report
        'Career Wife', 'Bluff Master', 'Artistic', 'Accusations', 'Beautiful Hasty',
        'Capricious', 'Divine', 'Guide', 'Travel', 'Courageous Wife', 'Dictatorship',
        'Admin', 'Educated Wife', 'Educated Righteous', 'Educational Teacher',
        'Egoism Control', 'Fortune Naga', 'Good Family Background', 'Good Name',
        'Good Natured', 'Handicapped Wife', 'Hard-Working', 'Desperation',
        'Intelligent Business', 'Intelligent Calculate', 'Intelligent Calculative',
        'Intelligent Perseverant', 'Intuitive Discord', 'Life + Power', 'Marriage After',
        'Master/Dictator', 'Miserly/Purity', 'Moksha Karma', 'Non-Concordant', 'Suicide',
        'Orthopaedic', 'Debility', 'Pious Attractive', 'Proud Obedient', 'Questionable Greed',
        'Respect Elders', 'Respectable Intelligent', 'Respectable Travel', 'Royal Yogas',
        'Rupture Husband', 'Short-Tempered', 'Stylish', 'Swallows Anger', 'Wealth Extraction',
        'Wealth from AL', 'Awaiting Opportunities', 'Secret Affairs', 'Nasty-Minded',
        # Generic patterns
        '3-Planet', 'Multi-Planet', 'Unnamed', '(Unnamed',
    ]
    
    # Generic planet name patterns to filter out
    generic_patterns = ['Moon-', 'Sun-', 'Mars-', 'Mercury-', 'Jupiter-', 'Venus-', 'Saturn-', 'Rahu-', 'Ketu-',
                        'Surya-', 'Chandra-', 'Mangala-', 'Budha-', 'Guru-', 'Shukra-', 'Shani-']
    
    # Authentic Vedic names to KEEP (whitelist)
    authentic_names = [
        # Special two-planet yogas
        'Chandra-Mangala', 'Guru-Mangala', 'Bhrigu-Mangala', 'Agni-Maruta', 
        'Guru-Chandal', 'Dharma-Karma', 'Lakshmi-Narayana',
        # Nabhasa yogas (false positives - these are authentic despite English translations)
        'Gada', 'Sakata', 'Vihaga', 'Shringataka', 'Hala', 'Vajra', 'Yava', 'Kamala',
        'Mala', 'Sarpa', 'Rajju', 'Nala', 'Damini', 'Pasha', 'Kedara', 'Shula', 'Yuga',
        # Authentic yogas with English keywords in report  
        'Sukarma', 'Gulika', 'Sarpa Dosha', 'Dharma Karmadhipati', 'Dharma-Karmadhipati',
        'Daridra', 'Karma Bhanga', 'Adhana',
    ]
    
    for y in final_yogas:
        n = y.get('name', '').strip()
        key = n.lower()
        
        if not n:
            continue  # Skip empty names
            
        # Check if this is an authentic name we should KEEP
        is_authentic = any(auth.lower() in n.lower() for auth in authentic_names)
        
        # Check if name contains English keywords to REMOVE
        has_english_keyword = any(kw.lower() in n.lower() for kw in english_name_keywords)
        
        # Check for generic "Planet1-Planet2 Yoga" patterns
        is_generic_planet = False
        for pattern in generic_patterns:
            if pattern in n and 'Yoga' in n:
                if not is_authentic:
                    is_generic_planet = True
                    break
        
        # Filter decision: Skip if has English keywords or is generic (unless authenticated)
        if (has_english_keyword or is_generic_planet) and not is_authentic:
            continue  # Skip this entry
        
        if key in unique_yogas:
            old = unique_yogas[key]
            # Keep the longer description
            if len(y.get('description', '')) > len(old.get('description', '')):
                unique_yogas[key] = y
        else:
            if n: # Skip empty names
                 unique_yogas[key] = y
            
    final_yogas = list(unique_yogas.values())

    return final_yogas, enriched_count

def main():
    root = "e:\\project\\astrology\\vedic_astrology"
    json_path = os.path.join(root, "all_yogas_consolidated.json")
    output_path = os.path.join(root, "all_yogas_cleaned.json")
    
    yogas = load_yogas(json_path)
    print(f"Loaded {len(yogas)} yogas.")
    
    final_yogas, count = enrich_data(yogas)
    print(f"Enriched/Added/Cleaned {count} entries.")
    
    save_yogas(output_path, final_yogas)
    print(f"Saved enriched JSON to {output_path}.")

if __name__ == "__main__":
    main()
