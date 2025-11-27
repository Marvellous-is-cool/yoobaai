from colorama import Fore, Style, init
init(autoreset=True)

file_path = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/tone_normalized_yoruba_c3.txt"

print(Fore.CYAN + "\n=== Inspecting Normalized Yoruba C3 Dataset ===\n")

forms = {"ẹ": 0, "ẹ": 0, "ṣ": 0, "ṣ": 0, "ọ": 0, "ọ": 0}
total_lines = 0

with open(file_path, "r", encoding="utf-8") as f:
    for line in f:
        total_lines += 1
        for key in forms:
            forms[key] += line.count(key)

print(Fore.YELLOW + f"\n>> Checked Total Lines: {total_lines:,}\n")

for i, t in forms.items():
    print(f"{i}: {t:,}")
    
if any(forms[z] > 0 for z in ["ẹ", "ṣ", "ọ"]):
    print(Fore.RED + "\n>> Warning: Some tone-mark variants are still present in the normalized dataset.\n")
else:
    print(Fore.GREEN + "\n>> All tone-mark variants have been successfully normalized.\n")