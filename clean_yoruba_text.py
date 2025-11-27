import re 
from colorama import Fore, Style, init
init(autoreset=True)

input_path = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/plain_text_yoruba_c3.txt"
output_path = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/cleaned_yoruba_c3.txt"

def clean_yoruba_text(line):
    # Remove unwanted characters (numbers, stray punctuation, etc.)
    line = re.sub(r"[^A-Za-zÀ-ỹ’' \-.,?!]", " ", line)
    
    # remove extra spaces
    line = re.sub(r"\s+", " ", line).strip()
    
    # Ensure Yoruba tone marks remain intact
    return line

print(Fore.BLUE + " ==== Yoruba C3 Cleaning Phase ====")
with open(input_path, "r", encoding="utf-8") as f:
    lines = f.readlines()
    
cleaned_lines = [clean_yoruba_text(line) for line in lines if len(line.strip()) > 3]
cleaned_lines = list(dict.fromkeys(cleaned_lines)) # Remove duplicates

with open(output_path, "w", encoding="utf-8") as f:
    for line in cleaned_lines:
        f.write(line + "\n")
        
print(Fore.GREEN + f" ==== Cleaning Completed: {len(cleaned_lines):,} cleaned sentences saved to {output_path} ====")
