from transformers import GPT2TokenizerFast, GPT2Config, GPT2LMHeadModel, PreTrainedTokenizerFast
import torch
import json
import random
from colorama import Fore, init

init(autoreset=True)


# load Yoruba tokenizer
tokenizer = PreTrainedTokenizerFast(
    tokenizer_file="/Users/mac/Desktop/Yooba/yooba/tokenizers/yoruba_bpe/tokenizer.json",
    bos_token="[CLS]",
    eos_token="[SEP]",
    unk_token="[UNK]",
    pad_token="[PAD]",
    mask_token="[MASK]"
)

config = GPT2Config(
    vocab_size=len(tokenizer),
    n_positions=1024,
    n_ctx=1024,
    n_embd=768,
    n_layer=12,
    n_head=12,
    bos_token_id=tokenizer.eos_token_id,
    eos_token_id=tokenizer.eos_token_id
)

# initalize 
model = GPT2LMHeadModel(config)
model.eval()

print(Fore.CYAN + "\n>>> Yoruba GPT-2 Model Initialized <<<\n")

# load tone dictionary
tone_dict_path = '/Users/mac/Desktop/Yooba/yooba/tones/yoruba_tone_dictionary.json'
with open(tone_dict_path, "r") as f:
    tone_dict = json.load(f)
    

print(Fore.BLUE + f"Yoruba sentence Generator initiated")
# generate Yoruba sentences]
def gen_yoruba_sentences_with_gpt2(prompt, max_sentence=20, max_length=50):
    generated_sentences = []
    
    for _ in range(max_sentence):
        # encode (change to tonal)
        input_ids = tokenizer.encode(prompt, return_tensors='pt')
        
        # generate
        with torch.no_grad():
            output = model.generate(
                input_ids,
                max_length=max_length,
                num_return_sequences=1,
                temperature=0.8,
                do_sample=True,
                pad_token_id=tokenizer.pad_token_id,
                eos_token_id=tokenizer.eos_token_id,
                no_repeat_ngram_size=2
            )
            
        generated_text = tokenizer.decode(output[0], skip_special_tokens=True)
        
        generated_sentences.append(generated_text)

    return generated_sentences


def gen_yor_sentences(base_words, max_sentence=20):
    word_options = []
    for word in base_words:
       if word in tone_dict:
        word_options.append(tone_dict[word])
       else:
        word_options.append([word])  # if no tone info, keep the word as is
        
    combinations = []
    for _ in range(max_sentence):
        sentence = ' '.join(random.choice(options) for options in word_options)
        combinations.append(sentence)
    return combinations

# main
while True:
    user_input = input(Fore.YELLOW + "\nTe oro meji, masi gbiyanju lati pari re (tabi ki o te 'ita' lati kuro): ")
    if user_input == "ita":
        print(Fore.RED + "Odabo. Ose")
        break
    
    generated_sentences = gen_yoruba_sentences_with_gpt2(user_input)
    
    print(Fore.GREEN + f"\nGenerated Yoruba Sentences:\n")
    for i, sentence in enumerate(generated_sentences[:20], 1):
        print(Fore.WHITE + f"{i:02d}. {sentence}")
    