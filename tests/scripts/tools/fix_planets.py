with open('vivah_researches/master.md', 'r') as f:
    content = f.read()

# Make sure we add a line about 1st, 5th, and 9th trines (Dharma Trikona) for relationship blessings and 
# expand the houses table one more time to just make it visually perfect.
# Wait, looking at the code I already did this in the last step.

print("File has", len(content.split('\n')), "lines.")
