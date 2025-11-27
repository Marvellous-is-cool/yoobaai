from colorama import Fore, Style, init
init(autoreset=True)

input_path = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/normalized_yoruba_c3.txt"
output_path = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/tone_normalized_yoruba_c3.txt" 

print(Fore.BLUE + "\n==== Yoruba C3 Tone Normalization Phase ====\n")

#  mapping decomposed forms to correct ones
normalize_map = {
    "ẹ": "ẹ",
    "ṣ": "ṣ",
    "ọ": "ọ"
}

total_lines = 0
changes = 0

with open(input_path, "r", encoding="utf-8") as norm, open(output_path, "w", encoding="utf-8") as tone:
   for line in norm:
       total_lines += 1
       for bad, good in normalize_map.items():
           if bad in line:
               changes += line.count(bad)
               line = line.replace(bad, good)
       tone.write(line)

print(Fore.GREEN + f"\n==== Tone Normalization Completed: {total_lines:,} lines processed with {changes:,} replacements made. Saved to {output_path} ====\n")