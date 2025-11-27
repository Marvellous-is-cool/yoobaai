# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
# >>>>>> Basic Yoruba Tokenizer  <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<
# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

from colorama import Fore, Style, init
from collections import Counter
import re
import json

init(autoreset=True)


# load yoruba text dataset 
input_path = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/tone_normalized_yoruba_c3.txt"

print(Fore.BLUE + "\n=== Yoruba Basic Tokenization Phase ===\n")

print(Fore.YELLOW + f">> Loading Yoruba text dataset from: {input_path} ...")

with open(input_path, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f.readlines() if line.strip()]
    
print(Fore.GREEN + f">> Loaded {len(lines):,} lines from the dataset.\n")

# Basic tokenization
def basic_tokenize(text):
    text = text.lower()
    text = re.sub(r"[^a-zàáèéìíòóùúẹọṣń’ ]+", " ", text)
    tokens = [toke.strip() for toke in text.split() if toke.strip()]
    return tokens


# apply tokenizer
print(Fore.YELLOW + ">> Tokenizing the dataset...")
all_tokens = []

for line in lines:
    tokens = basic_tokenize(line)
    all_tokens.extend(tokens)
    
print(Fore.GREEN + f">> Tokenization completed. Total tokens: {len(all_tokens):,}\n")

# count frequency of tokens

token_freq = Counter(all_tokens)
unique_tokens = len(token_freq)

print(Fore.BLUE + f">> Unique tokens found: {unique_tokens:,}\n")
print(Fore.BLUE + f">> Top 20 most common tokens:\n")
print(token_freq.most_common(20))

# save tokens and stats
token_output = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/basic_tokens.json"
freq_output = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/token_frequencies.json"

with open(token_output, "w", encoding="utf-8") as f:
    json.dump(all_tokens, f, ensure_ascii=False, indent=2)
    
with open(freq_output, "w", encoding="utf-8") as f:
    json.dump(token_freq.most_common(), f, ensure_ascii=False, indent=2)
    
print(Fore.GREEN + f"\n>>> Tokens saved to {token_output}")
print(Fore.GREEN + f">> Token frequencies saved to {freq_output}")

print(Fore.BLUE + "\n=== Yoruba Basic Tokenization Phase Completed ===\n")