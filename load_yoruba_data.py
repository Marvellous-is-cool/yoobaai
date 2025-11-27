from datasets import load_dataset, load_from_disk
from colorama import Fore, Style, init
import gzip
init(autoreset=True)


print(Fore.BLUE + "\n=== Yoruba Dataset Loading Phase (C3 + JW300 ===\n")

#=== Load Yoruba C3 (local) ===
yoruba_c3_path = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/data/yo_C3_large_clean_plus_noisy.txt.gz"

yoruba_c3_texts =  []
print(Fore.YELLOW + ">> Loading Yoruba C3 locally...")

with gzip.open(yoruba_c3_path, 'rt', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if line:
            yoruba_c3_texts.append(line)
            
print(Fore.GREEN + f">> Yoruba C3 Loaded Successfully: ({len(yoruba_c3_texts):,} sentences) - Sample[{yoruba_c3_texts[:5]}]\n")

#=== save yoruba_c3 to plain_text ===
output_path = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/plain_text_yoruba_c3.txt"
print(Fore.YELLOW + f">> Saving Yoruba C3 to plain_text at: {output_path} ...")
with open(output_path, 'w', encoding='utf-8') as f:
    for line in yoruba_c3_texts:
        f.write(line + '\n')
        
print(Fore.GREEN + ">> Yoruba C3 saved to plain_text successfully.\n")
