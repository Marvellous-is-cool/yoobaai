import json
from colorama import Fore, init

init(autoreset=True) 
# load tone dictionary
path = '/Users/mac/Desktop/Yooba/yooba/tones/yoruba_tone_dictionary.json'
with open(path, "r", encoding="utf-8") as in_file:
    tone_dict = json.load(in_file)
    
print(Fore.BLUE + "\n=== Yoruba Tone Dictionary Loaded ===\n")
print(Fore.GREEN + f" Total Entries in Tone Dictionary: {len(tone_dict):,}\n")

# simple interactive test
while True:
    ask = input(Fore.CYAN + "Enter a Yoruba word and i will try to give you all possible tones to it: ").strip().lower()
    if ask == 'exit':
        print(Fore.RED + "Exiting the test. Goodbye!")
        break
    if ask in tone_dict:
        print(Fore.GREEN + f" Possible tones for '{ask}': {', '.join(tone_dict[ask])}\n")
    else:
        print(Fore.RED + f" No tones found for '{ask}'. Try another tone.\n")
