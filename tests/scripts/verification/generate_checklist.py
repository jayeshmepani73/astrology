
import json
import os

def generate_checklist():
    input_file = '/home/shreesoftech/projects/astrology/tests/data/yogas_merged_comprehensive.json'
    # Use absolute artifact path or project path. Using project path for visibility.
    output_file = '/home/shreesoftech/projects/astrology/tests/docs/verification_checklist.md'
    
    # Ensure dir exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    with open(input_file, 'r') as f:
        data = json.load(f)
        
    yogas = data.get('yogas', [])
    
    with open(output_file, 'w') as f:
        f.write("# Master Verification Checklist (149 Yogas)\n\n")
        f.write("| Index | Yoga Name | System | Source Text | Chapter/Section | Status | Notes |\n")
        f.write("| :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n")
        
        for i, yoga in enumerate(yogas, 1):
            name = yoga.get('name', 'Unknown')
            system = yoga.get('system', 'Unknown')
            
            # Source Check
            sources = yoga.get('sources', [])
            if not sources:
                src_text = "MISSING"
                src_chap = "MISSING"
                status = "🔴"
                note = "No source defined"
            else:
                src_text = sources[0].get('text', 'Unknown')
                src_chap = sources[0].get('chapter', 'Unknown')
                
                # Validation Logic
                is_valid = True
                note = ""
                
                # Check for Vague Chapters
                msg_chap = str(src_chap).lower()
                if not src_chap or any(x in msg_chap for x in ['unspecified', 'unknown', 'null']):
                    is_valid = False
                    note += "Unspecified Chapter. "
                
                # Check for Vague Texts
                msg_text = str(src_text).lower()
                if any(x in msg_text for x in ['unspecified', 'unknown']):
                    is_valid = False
                    note += "Vague Text. "
                
                # Specific check for "Classical" texts
                if "classical" in msg_text and not "bphs" in msg_text:
                     # Warn but maybe valid for Rajalakshana if accepted
                     if name != "Rajalakshana": 
                         note += "Generic Classical Text. "
                         # Keep as warning

                # Check Rule/Desc
                if len(yoga.get('rule', '')) < 5:
                    is_valid = False
                    note += "Rule too short. "
                if len(yoga.get('description', '')) < 20:
                    is_valid = False
                    note += "Desc too short. "

                status = "✅" if is_valid and note == "" else "⚠️"
            
            # Format row
            name = name.replace("|", "/")
            src_text = str(src_text).replace("|", "/")
            src_chap = str(src_chap).replace("|", "/")
            
            f.write(f"| {i} | {name} | {system} | {src_text} | {src_chap} | {status} | {note} |\n")
            
    print(f"Checklist generated at: {output_file}")
    print(f"Total Yogas Processed: {len(yogas)}")

if __name__ == "__main__":
    generate_checklist()
