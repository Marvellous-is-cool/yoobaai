# Yooba Usage Examples

This guide provides practical examples of using the Yooba toolkit for various Yorùbá NLP tasks.

## 📋 Table of Contents

- [Basic Text Processing](#basic-text-processing)
- [Tokenization](#tokenization)
- [Using the Tone Dictionary](#using-the-tone-dictionary)
- [Building a Custom Pipeline](#building-a-custom-pipeline)
- [Interactive Word Validator](#interactive-word-validator)

---

## 🔤 Basic Text Processing

### Cleaning Yorùbá Text

```python
import re

def clean_yoruba_text(text):
    """Clean Yorùbá text while preserving tone marks."""
    # Remove non-Yorùbá characters
    text = re.sub(r"[^A-Za-zÀ-ỹ'' \-.,?!]", " ", text)
    
    # Normalize whitespace
    text = re.sub(r"\s+", " ", text).strip()
    
    return text

# Example usage
raw_text = "Báwo ni  ọjọ́123 rẹ ṣe  lọ???"
clean_text = clean_yoruba_text(raw_text)
print(clean_text)
# Output: "Báwo ni ọjọ́ rẹ ṣe lọ?"
```

### Normalizing Text

```python
def normalize_yoruba(text):
    """Normalize Yorùbá text formatting."""
    # Lowercase
    text = text.lower()
    
    # Fix spacing
    text = ' '.join(text.split())
    
    # Unify punctuation
    replacements = {
        "'": "'", """: '"', """: '"',
        "–": "-", "—": "-", "…": "..."
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    
    return text

# Example usage
text = "Ẹ káàbọ̀  sí   ilé—wa"
normalized = normalize_yoruba(text)
print(normalized)
# Output: "ẹ káàbọ̀ sí ilé-wa"
```

---

## 🔡 Tokenization

### Word-Level Tokenization

```python
import re
from collections import Counter

def basic_tokenize(text):
    """Tokenize Yorùbá text into words."""
    # Convert to lowercase
    text = text.lower()
    
    # Keep only Yorùbá characters
    text = re.sub(r"[^a-zàáèéìíòóùúẹọṣń' ]+", " ", text)
    
    # Split into tokens
    tokens = [token.strip() for token in text.split() if token.strip()]
    
    return tokens

# Example usage
text = "Ẹ káàbọ̀ sí ilé wa, ẹ ku àbọ̀"
tokens = basic_tokenize(text)
print(tokens)
# Output: ['ẹ', 'káàbọ̀', 'sí', 'ilé', 'wa', 'ẹ', 'ku', 'àbọ̀']

# Count frequencies
freq = Counter(tokens)
print(freq.most_common(3))
# Output: [('ẹ', 2), ('káàbọ̀', 1), ('sí', 1)]
```

### Loading the BPE Tokenizer

```python
from tokenizers import Tokenizer

# Load pre-trained BPE tokenizer
tokenizer = Tokenizer.from_file("tokenizers/yoruba_bpe/yoruba_bpe_tokenizer.json")

# Encode text
text = "Ẹ káàbọ̀ sí ilé Yorùbá"
encoding = tokenizer.encode(text)

print("Tokens:", encoding.tokens)
print("IDs:", encoding.ids)

# Example output:
# Tokens: ['ẹ', 'ká', 'àbọ̀', 'sí', 'ilé', 'yorù', 'bá']
# IDs: [245, 1023, 4521, 892, 3401, 2156, 678]
```

### Batch Tokenization

```python
from tokenizers import Tokenizer

tokenizer = Tokenizer.from_file("tokenizers/yoruba_bpe/yoruba_bpe_tokenizer.json")

# Tokenize multiple sentences
sentences = [
    "Báwo ni ọjọ́ rẹ ṣe lọ?",
    "Ẹ káàbọ̀ sí ilé wa",
    "Mo fẹ́ràn èdè Yorùbá"
]

# Batch encode
encodings = tokenizer.encode_batch(sentences)

for sent, enc in zip(sentences, encodings):
    print(f"\nSentence: {sent}")
    print(f"Tokens: {enc.tokens}")
    print(f"Count: {len(enc.tokens)}")
```

---

## 🎵 Using the Tone Dictionary

### Load and Query

```python
import json

# Load the tone dictionary
with open("tones/yoruba_tone_dictionary.json", "r", encoding="utf-8") as f:
    tone_dict = json.load(f)

# Get all tone variations of a word
def get_tone_variations(word):
    """Get all tone variations of a Yorùbá word."""
    # Remove tones from input
    base = remove_tones(word)
    return tone_dict.get(base, [])

# Example usage
variations = get_tone_variations("ba")
print(variations)
# Output: ['ba', 'bà', 'bá', 'bā']

variations = get_tone_variations("se")
print(variations)
# Output: ['se', 'sé', 'sè', 'ṣe', 'ṣé', 'ṣè']
```

### Tone Removal Function

```python
from unicodedata import normalize

def remove_tones(word):
    """Remove tones from a Yorùbá word to get base form."""
    replacements = {
        "à": "a", "á": "a", "â": "a",
        "è": "e", "é": "e", "ê": "e",
        "ì": "i", "í": "i", "î": "i",
        "ò": "o", "ó": "o", "ô": "o",
        "ù": "u", "ú": "u", "û": "u",
        "ẹ̀": "e", "ẹ́": "e", "ẹ": "e",
        "ọ̀": "o", "ọ́": "o", "ọ": "o",
        "ṣ": "s", "ń": "n"
    }
    
    word = word.lower()
    for accented, plain in replacements.items():
        word = word.replace(accented, plain)
    
    return normalize('NFC', word)

# Example usage
print(remove_tones("ọjọ́"))  # Output: "ojo"
print(remove_tones("ẹ̀kọ́"))   # Output: "eko"
```

### Suggest Corrections

```python
def suggest_tone_corrections(word, tone_dict):
    """Suggest correct tone variants for a word."""
    base = remove_tones(word)
    variations = tone_dict.get(base, [])
    
    if word in variations:
        return f"'{word}' is correct!"
    elif variations:
        return f"Did you mean one of these? {variations}"
    else:
        return f"No variations found for '{word}'"

# Example usage
print(suggest_tone_corrections("ojo", tone_dict))
# Output: "Did you mean one of these? ['ojo', 'ọjọ', 'ọjọ́', 'òjò']"
```

---

## 🔧 Building a Custom Pipeline

### Complete Text Processing Pipeline

```python
import re
import json
from tokenizers import Tokenizer
from collections import Counter

class YorubaPipeline:
    """Complete Yorùbá text processing pipeline."""
    
    def __init__(self, tokenizer_path=None, tone_dict_path=None):
        self.tokenizer = None
        self.tone_dict = None
        
        if tokenizer_path:
            self.tokenizer = Tokenizer.from_file(tokenizer_path)
        
        if tone_dict_path:
            with open(tone_dict_path, 'r', encoding='utf-8') as f:
                self.tone_dict = json.load(f)
    
    def clean(self, text):
        """Clean text."""
        text = re.sub(r"[^A-Za-zÀ-ỹ'' \-.,?!]", " ", text)
        text = re.sub(r"\s+", " ", text).strip()
        return text
    
    def normalize(self, text):
        """Normalize text."""
        text = text.lower()
        text = ' '.join(text.split())
        
        replacements = {
            "'": "'", """: '"', """: '"',
            "–": "-", "—": "-"
        }
        for old, new in replacements.items():
            text = text.replace(old, new)
        
        return text
    
    def tokenize(self, text):
        """Tokenize text."""
        if self.tokenizer:
            return self.tokenizer.encode(text).tokens
        else:
            # Fallback to basic tokenization
            text = text.lower()
            text = re.sub(r"[^a-zàáèéìíòóùúẹọṣń' ]+", " ", text)
            return [t.strip() for t in text.split() if t.strip()]
    
    def process(self, text):
        """Run complete pipeline."""
        text = self.clean(text)
        text = self.normalize(text)
        tokens = self.tokenize(text)
        
        return {
            'cleaned_text': text,
            'tokens': tokens,
            'token_count': len(tokens)
        }

# Example usage
pipeline = YorubaPipeline(
    tokenizer_path="tokenizers/yoruba_bpe/yoruba_bpe_tokenizer.json",
    tone_dict_path="tones/yoruba_tone_dictionary.json"
)

text = "Báwo ni   ọjọ́123 rẹ ṣe  lọ??"
result = pipeline.process(text)

print(f"Cleaned: {result['cleaned_text']}")
print(f"Tokens: {result['tokens']}")
print(f"Count: {result['token_count']}")
```

### Batch Processing

```python
def process_file(input_path, output_path, pipeline):
    """Process a file of Yorùbá text."""
    results = []
    
    with open(input_path, 'r', encoding='utf-8') as f:
        for i, line in enumerate(f):
            result = pipeline.process(line)
            results.append(result)
            
            if (i + 1) % 1000 == 0:
                print(f"Processed {i + 1} lines...")
    
    # Save results
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    print(f"Saved {len(results)} results to {output_path}")

# Example usage
process_file(
    "input.txt",
    "processed_output.json",
    pipeline
)
```

---

## 🎮 Interactive Word Validator

### Using the Word Validator

```python
python main.py
```

This will launch an interactive session:

```
Eka eto idanwo oro Yoruba
1. Danwo oro Yoruba
2. Ri awon oro Yoruba ti a fipamọ
3. Jade

Jowo yan aṣayan kan (1-3): 1

Kaabo, oro melo lo fe kin danwo loni?: 5

Oro ti mo ro ni: ẹ́tàkọ
Se oro yi je oro Yoruba to pe? (bẹẹni/bẹẹkọ): bẹẹni

Jowo so itumo oro yi: butterfly
O ṣeun! Itumo rẹ ti gba.
```

### Programmatic Access

```python
import json

# Load saved words
with open('awon_oro_yoruba.json', 'r', encoding='utf-8') as f:
    yoruba_words = json.load(f)

# Search for a word
def lookup_word(word):
    """Look up a Yorùbá word in the dictionary."""
    return yoruba_words.get(word, "Word not found")

# Example
print(lookup_word("ẹ́tàkọ"))  # Output: "butterfly"

# Get all words starting with 'a'
a_words = {k: v for k, v in yoruba_words.items() if k.startswith('a')}
print(f"Found {len(a_words)} words starting with 'a'")
```

---

## 📊 Statistics and Analysis

### Vocabulary Statistics

```python
from collections import Counter
import json

def analyze_vocabulary(text_file):
    """Analyze vocabulary from a text file."""
    with open(text_file, 'r', encoding='utf-8') as f:
        text = f.read().lower()
    
    # Tokenize
    tokens = re.findall(r"[a-zàáèéìíòóùúẹọṣń]+", text)
    
    # Statistics
    total_tokens = len(tokens)
    unique_tokens = len(set(tokens))
    freq = Counter(tokens)
    
    return {
        'total_tokens': total_tokens,
        'unique_tokens': unique_tokens,
        'vocabulary_richness': unique_tokens / total_tokens,
        'most_common': freq.most_common(20)
    }

# Example usage
stats = analyze_vocabulary("yoruba_c3/yoruba_text_c3/cleaned_yoruba_c3.txt")
print(f"Total tokens: {stats['total_tokens']:,}")
print(f"Unique tokens: {stats['unique_tokens']:,}")
print(f"Vocabulary richness: {stats['vocabulary_richness']:.4f}")
print("\nTop 20 words:")
for word, count in stats['most_common']:
    print(f"  {word}: {count:,}")
```

---

## 🚀 Advanced Examples

### Find Minimal Pairs (Tone-based)

```python
def find_minimal_pairs(tone_dict):
    """Find words that differ only in tone."""
    minimal_pairs = []
    
    for base, variations in tone_dict.items():
        if len(variations) > 1:
            minimal_pairs.append({
                'base': base,
                'variants': variations,
                'count': len(variations)
            })
    
    # Sort by number of variations
    minimal_pairs.sort(key=lambda x: x['count'], reverse=True)
    
    return minimal_pairs

# Example usage
pairs = find_minimal_pairs(tone_dict)
print("Words with most tone variations:")
for pair in pairs[:10]:
    print(f"{pair['base']}: {pair['variants']} ({pair['count']} variants)")
```

### Sentence Complexity Analysis

```python
def analyze_sentence_complexity(sentence, pipeline):
    """Analyze the complexity of a Yorùbá sentence."""
    result = pipeline.process(sentence)
    tokens = result['tokens']
    
    return {
        'sentence': sentence,
        'word_count': len(tokens),
        'avg_word_length': sum(len(t) for t in tokens) / len(tokens),
        'unique_words': len(set(tokens)),
        'lexical_diversity': len(set(tokens)) / len(tokens)
    }

# Example
sentence = "Ẹ káàbọ̀ sí ilé wa, ẹ ku àbọ̀"
analysis = analyze_sentence_complexity(sentence, pipeline)
print(analysis)
```

---

## 💡 Tips and Best Practices

1. **Always preserve tone marks** - They change meaning!
2. **Use UTF-8 encoding** - Essential for Yorùbá text
3. **Normalize before comparison** - Lowercase and clean first
4. **Cache tokenizer** - Load once, use many times
5. **Batch processing** - More efficient for large files

---

**Questions?** Check the [main README](../README.md) or open an issue!
