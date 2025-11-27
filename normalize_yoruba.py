from colorama import Fore, Style, init
init(autoreset=True)

input_file = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/cleaned_yoruba_c3.txt"

output_file = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/normalized_yoruba_c3.txt"

print(Fore.BLUE + "\n==== Yoruba C3 Normalization Phase ====\n")

def normalize_line(line):
    # step 1:  lowercase
    line = line.lower()
    
    # step 2: fix spacing
    line = ' '.join(line.split())
    
    # step 3: unify punctuation
    replacements = {
        "’": "'", "“": '"', "”": '"', "–": "-", "—": "-",
        "…": "...", "´": "'", "‘": "'", "-": "-", " ": " "
    }
    for old, new in replacements.items():
        line = line.replace(old, new)
    
    
    return line.strip()
normalized_lines = []

with open(input_file, "r", encoding="utf-8") as f:
    for i, line in enumerate(f):
        clean_line = normalize_line(line)
        if clean_line:
            normalized_lines.append(clean_line)
        if (i + 1) % 50000 == 0:
            print(Fore.YELLOW + f"Processed {i + 1:,} lines...")
            
with open(output_file, "w", encoding="utf-8") as fin:
    fin.write('\n'.join(normalized_lines))
    
print(Fore.GREEN + f"\n==== Normalization Completed: {len(normalized_lines):,} normalized sentences saved to {output_file} ====\n")