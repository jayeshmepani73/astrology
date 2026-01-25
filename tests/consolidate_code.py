import os

def consolidate_files():
    base_dir = r"e:\project\astrology\vedic_astrology"
    output_file = os.path.join(base_dir, "output", "consolidated_code.txt")
    
    # Specific files requested by user
    files_to_read = [
        "astrology/constants.py",
        "astrology/core.py",
        "astrology/divisional.py",
        "astrology/relationships.py",
        "astrology/yogas/utils.py",
        "astrology/bhava_chalit.py",
        "astrology/shadbala.py",
        "astronomy/ephemeris.py",
        "astronomy/sun_times.py"
    ]
    
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    with open(output_file, 'w', encoding='utf-8') as outfile:
        for rel_path in files_to_read:
            full_path = os.path.join(base_dir, rel_path)
            
            outfile.write(f"\n\n{'='*80}\n")
            outfile.write(f"# Code from: {rel_path}\n")
            outfile.write(f"{'='*80}\n\n")
            
            if os.path.exists(full_path):
                with open(full_path, 'r', encoding='utf-8') as infile:
                    outfile.write(infile.read())
            else:
                outfile.write(f"# ERROR: File not found: {full_path}\n")
                
    print(f"All code written to {output_file}")

if __name__ == "__main__":
    consolidate_files()
