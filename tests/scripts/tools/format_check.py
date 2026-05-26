with open("vivah_researches/master.md") as f:
    content = f.read()

# I notice the planets section is cut short due to the "---" split in the check, let's look at the actual text to be absolutely sure.
print(
    content.split(
        "### **4. Planets for Relationships (Including Advanced Nāḍī & Classical Context)**"
    )[1][:1000]
)
