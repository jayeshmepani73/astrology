with open("vivah_researches/master.md") as f:
    content = f.read()

# Let's add the remaining Nadi specific planets since the current file only has 8 planets in the table.
# Oh wait, the table has Venus, Jupiter, Mars, Moon, Saturn, Mercury, Sun, Rahu / Ketu. That's all 9!

# Let's just do a final review of the tables to ensure nothing was lost and everything from the knowledge base is perfectly represented.
print(
    "Houses table length:",
    len(
        content.split("### **3. Houses for Relationships (Bhavas)**")[1]
        .split("###")[0]
        .split("\n")
    ),
)
print(
    "Signs table length:",
    len(
        content.split("### **2. Signs (Rāśi) in the 7th House**")[1]
        .split("###")[0]
        .split("\n")
    ),
)
print(
    "Nakshatras table length:",
    len(
        content.split(
            "### **1. Nakshatras (Lunar Mansions) for 7th Lord & Spouse Traits**"
        )[1]
        .split("###")[0]
        .split("\n")
    ),
)
print(
    "Planets table length:",
    len(
        content.split(
            "### **4. Planets for Relationships (Including Advanced Nāḍī & Classical Context)**"
        )[1]
        .split("---")[0]
        .split("\n")
    ),
)
