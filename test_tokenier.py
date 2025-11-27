from tokenizers import Tokenizer
from colorama import Fore, Style, init

init(autoreset=True)

print(Fore.BLUE + "\n >>> Yoruba Subword Tokenizer Test >>> \n")

# Load the trained tokenizer
tokenizer_path = "/Users/mac/Desktop/Yooba/yooba/tokenizers/yoruba_bpe/yoruba_bpe_tokenizer.json"
tokenizer = Tokenizer.from_file(tokenizer_path)
print(Fore.GREEN + f">>> Loaded Yoruba BPE Tokenizer from {tokenizer_path} <<<\n")

# === 2️⃣ Yoruba test sentences ===
samples = [
    "ọmọ ń lọ sí ilé",
    "òun àti àwọn òré rẹ̀ ń jẹun",
    "ó fẹ́ ra ọkọ ayọ́kẹ́lẹ́ tuntun",
    "ẹ̀dá ènìyàn dára púpọ̀",
    "a ò ní fi èdè wa sílẹ̀"
]

# encode + decode test
for i, text in enumerate(samples, 1):
    encoded = tokenizer.encode(text)
    print(Fore.YELLOW + f"\Sentence {i}: {text}")
    print(Fore.CYAN + f"Tokens: {encoded.tokens}")
    print(Fore.MAGENTA + f"IDs: {encoded.ids}\n")
    
    # decode back to Yoruba
    decoded = tokenizer.decode(encoded.ids)
    print(Fore.GREEN + f"Decoded: {decoded}\n")