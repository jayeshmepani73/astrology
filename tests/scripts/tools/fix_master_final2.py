with open("vivah_researches/master.md") as f:
    content = f.read()

# Let's ensure the 27 Nakshatras are beautifully laid out.
nakshatra_start = content.find(
    "### **1. Nakshatras (Lunar Mansions) for 7th Lord & Spouse Traits**"
)
if nakshatra_start != -1:
    print("Found Nakshatras section.")

# I just want to make sure I got all 27. Let's count them in the file.
naks = [
    "Ashwini",
    "Bharani",
    "Krittika",
    "Rohini",
    "Mrigashira",
    "Ardra",
    "Punarvasu",
    "Pushya",
    "Ashlesha",
    "Magha",
    "Purva Phalguni",
    "Uttara Phalguni",
    "Hasta",
    "Chitra",
    "Swati",
    "Vishakha",
    "Anuradha",
    "Jyeshtha",
    "Mula",
    "Purva Ashadha",
    "Uttara Ashadha",
    "Shravana",
    "Dhanishta",
    "Shatabhisha",
    "Purva Bhadrapada",
    "Uttara Bhadrapada",
    "Revati",
]

missing = []
for n in naks:
    if n not in content[nakshatra_start:]:
        missing.append(n)

if missing:
    print("Missing Nakshatras:", missing)
else:
    print("All 27 Nakshatras present!")
