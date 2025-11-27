from transformers import GPT2LMHeadModel, GPT2TokenizerFast
import torch, json, random
from colorama import Fore, init

init(autoreset=True)


# load tokenizer and model
tokenizer = GPT2TokenizerFast.from_pretrained("/Users/mac/Desktop/Yooba/yooba/tokenizers/yoruba_bpe")
model = GPT2LMHeadModel.from_pretrained("/Users/mac/Desktop/Yooba/yooba/tokenizers/yoruba_bpe", local_files_only=True)

#  load tone dict
tone_dict_path = '/Users/mac/Desktop/Yooba/yooba/tones/yoruba_tone_dictionary.json'
with open(tone_dict_path, "r") as f:
    tone_dict = json.load(f)
    
print(Fore.CYAN + "\n>>> Yoruba GPT-2 Model and Tokenizer Loaded <<<\n")

print(Fore.BLUE + f"Yoruba sentence Generator initiated")

# generate Yoruba sentences]


# main
while True:
    user_input = input(Fore.YELLOW + "\nTe oro meji, masi gbiyanju lati pari re")
    if user_input == "exit":
        print(Fore.RED + "Odabo. Ose")
        break
    
    base_words = user_input.split()
    generated_sentences = gen_yor_sentences(base_words)
    
    print(Fore.GREEN + f"\nGenerated Yoruba Sentences:\n")
    for i, sentence in enumerate(generated_sentences[:20], 1):
        print(Fore.WHITE + f"{i:02d}. {sentence}")