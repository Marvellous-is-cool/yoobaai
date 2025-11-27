import re
import json
from collections import defaultdict
from colorama import Fore, Style, init
from unicodedata import normalize

init(autoreset=True)

# Yoruba tone dictionary builder 1.0
print(Fore.CYAN + "\n>>> Yoruba Tone Dictionary Building Phase >>>\n")

input_path = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/tone_normalized_yoruba_c3.txt"
output_path = "/Users/mac/Desktop/Yooba/yooba/tones/yoruba_tone_dictionary.json"

# remove punctuation
def clean_word(word):
    return re.sub(r"[^a-zA-ZàáâãäåèéêëìíîïòóôõöùúûüẹọṣÀÁÈÉÌÍÒÓÙÚẸỌṢńŃ̄]", "", word).strip().lower()

# remove tones to get plain form
def remove_tones(word):
    replacements = {
        "à": "a", "á": "a", "â": "a", "ã": "a", "ä": "a",
        "è": "e", "é": "e", "ê": "e", "ë": "e",
        "ì": "i", "í": "i", "î": "i", "ï": "i",
        "ò": "o", "ó": "o", "ô": "o", "õ": "o", "ö": "o",
        "ù": "u", "ú": "u", "û": "u", "ü": "u",
        "ẹ": "e", "ọ": "o", "ṣ": "s",
        "ń": "n", "ḿ": "m"
    }
    for accented, plain in replacements.items():
        word = word.replace(accented, plain)
    return normalize('NFC', word)

# create dict container
tone_dict = defaultdict(set)

# process the text file
with open(input_path, "r", encoding="utf-8") as f:
    for i, line in enumerate(f):
        words = line.strip().split()
        for w in words:
            clean = clean_word(w)
            plain = remove_tones(clean)
            if clean and plain:
                tone_dict[plain].add(clean)
        if (i + 1) % 50000 == 0:
            print(Fore.YELLOW + f"Processed {i + 1:,} lines...")
            
# convert sets to lists for JSON serialization
tone_dict = {k: sorted(list(v)) for k, v in tone_dict.items()}


# save dict
with open(output_path, "w", encoding="utf-8") as out_file:
    json.dump(tone_dict, out_file, ensure_ascii=False, indent=2)
    

print(Fore.GREEN + f"\n>>> Tone Dictionary Building Completed: {len(tone_dict):,} entries saved to {output_path} >>>\n")
print(Fore.CYAN + ">>> Sample Entries from the Tone Dictionary:\n")
sample_items = list(tone_dict.items())[:10]
for plain, toned in sample_items:
    print(Fore.MAGENTA + f"{plain}: {', '.join(toned)}")

print(Fore.CYAN + "\n>>> End of Tone Dictionary Building Phase >>>\n")
print(Fore.CYAN + f"Saved to {output_path}\n")