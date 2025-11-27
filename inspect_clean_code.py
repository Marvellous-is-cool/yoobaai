from colorama import Fore, Style, init
init(autoreset=True)

file_path = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/cleaned_yoruba_c3.txt"

print(Fore.CYAN + "\n=== Inspecting Cleaned Yoruba C3 Dataset ===\n")

with open(file_path, "r", encoding="utf-8") as f:
    lines = [next(f).strip() for _ in range(20)]
    
print(Fore.GREEN + f"\n>> Total Sample Lines: {len(lines)}\n")
for i, line in enumerate(lines, 1):
    print(Fore.YELLOW + f"Sample {i}: {line}")
    
# Optional checks
with open(file_path, "r", encoding="utf-8") as f:
    total_lines = sum(1 for _ in f)

print(Fore.BLUE + f"\n File seems okay with total {total_lines:,} sentences.\n")