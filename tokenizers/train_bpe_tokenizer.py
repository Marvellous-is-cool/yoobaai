from tokenizers import Tokenizer, models, trainers, pre_tokenizers, processors, normalizers
from tokenizers.normalizers import NFD, StripAccents, Lowercase
from tokenizers.pre_tokenizers import Whitespace
from colorama import Fore, Style, init

init(autoreset=True)

print(Fore.CYAN + "\n >>> Yoruba Subword Tokenizer (BPE) Training >>> \n")

# path
yoruba_data_path = "/Users/mac/Desktop/Yooba/yooba/yoruba_c3/yoruba_text_c3/tone_normalized_yoruba_c3.txt"

# initialize tokenizer (Byte-level BPE) model
tokenizer = Tokenizer(models.BPE())

# set rules to still normalize Yoruba tone marks
tokenizer.normalizer = normalizers.Sequence([NFD(), Lowercase()])

# pre-tokenizer to split on whitespace
tokenizer.pre_tokenizer = pre_tokenizers.Whitespace()

# Train BPE model
trainer = trainers.BpeTrainer(
    vocab_size=50000,
    min_frequency=2,
    special_tokens=["[PAD]", "[UNK]", "[CLS]", "[SEP]", "[MASK]"]
)

files = [yoruba_data_path]
tokenizer.train(files, trainer)

# save the tokenizer
output_dir = "/Users/mac/Desktop/Yooba/yooba/tokenizers/yoruba_bpe"
tokenizer.save(f"{output_dir}/yoruba_bpe_tokenizer.json")

print(Fore.GREEN + f"\n>>> Yoruba BPE Tokenizer training completed and saved to {output_dir} <<<\n")