# Yooba Processing Pipeline

This document provides a detailed overview of the Yorùbá text processing pipeline implemented in Yooba.

## 📊 Pipeline Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    RAW YORÙBÁ C3 DATASET                        │
│                   (562,238 sentences)                           │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│  STAGE 1: DATA LOADING (load_yoruba_data.py)                   │
│  - Extract from .gz archive                                     │
│  - Decode UTF-8 text                                            │
│  - Save to plain text format                                    │
│  Output: plain_text_yoruba_c3.txt                              │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│  STAGE 2: TEXT CLEANING (clean_yoruba_text.py)                 │
│  - Remove non-Yorùbá characters                                 │
│  - Preserve tone marks (àáèéẹọṣ)                               │
│  - Remove extra whitespace                                      │
│  - Filter short lines (< 3 chars)                               │
│  - Remove duplicates                                            │
│  Output: cleaned_yoruba_c3.txt                                 │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│  STAGE 3: NORMALIZATION (normalize_yoruba.py)                  │
│  - Convert to lowercase                                         │
│  - Fix spacing issues                                           │
│  - Unify punctuation marks                                      │
│  - Standardize quotes and dashes                                │
│  Output: normalized_yoruba_c3.txt                              │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│  STAGE 4: TONE NORMALIZATION (tone_normalized.py)              │
│  - Fix Unicode decomposition (NFD → NFC)                        │
│  - Ensure proper tone mark representation                       │
│  - Handle combining diacritics                                  │
│  Output: tone_normalized_yoruba_c3.txt                         │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ├─────────────────────┬─────────────────────────┐
                  ▼                     ▼                         ▼
┌──────────────────────────┐  ┌──────────────────┐  ┌─────────────────────┐
│  BASIC TOKENIZATION      │  │  BPE TOKENIZER   │  │  TONE DICTIONARY    │
│  (tokenize_basic.py)     │  │  (train_bpe_     │  │  (tone_dictionary   │
│                          │  │   tokenizer.py)  │  │   .py)              │
│  - Word-level tokens     │  │                  │  │                     │
│  - Frequency analysis    │  │  - Subword BPE   │  │  - Extract tone     │
│  - Vocabulary stats      │  │  - 50K vocab     │  │    variations       │
│                          │  │  - Special       │  │  - Map base forms   │
│  Output:                 │  │    tokens        │  │    to tonal forms   │
│  - basic_tokens.json     │  │                  │  │                     │
│  - token_frequencies     │  │  Output:         │  │  Output:            │
│    .json                 │  │  - yoruba_bpe_   │  │  - yoruba_tone_     │
│                          │  │    tokenizer     │  │    dictionary.json  │
│                          │  │    .json         │  │                     │
└──────────────────────────┘  └──────────────────┘  └─────────────────────┘
```

## 🔧 Stage Details

### Stage 1: Data Loading

**File**: `load_yoruba_data.py`

**Purpose**: Extract and prepare raw Yorùbá text from compressed archives.

**Process**:

1. Open `.gz` compressed file
2. Read lines with UTF-8 encoding
3. Strip whitespace and filter empty lines
4. Save to plain text format

**Statistics**:

- Input: ~75 MB compressed
- Output: ~77 MB uncompressed
- Lines: 562,238

**Key Code**:

```python
with gzip.open(yoruba_c3_path, 'rt', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if line:
            yoruba_c3_texts.append(line)
```

---

### Stage 2: Text Cleaning

**File**: `clean_yoruba_text.py`

**Purpose**: Remove noise while preserving linguistic features.

**Process**:

1. Keep only valid Yorùbá characters
2. Preserve tone marks: À-ỹ, ẹ, ọ, ṣ
3. Allow basic punctuation: .,?!-
4. Remove numbers and special symbols
5. Normalize whitespace
6. Filter lines < 3 characters
7. Remove duplicate sentences

**Regex Pattern**:

```python
line = re.sub(r"[^A-Za-zÀ-ỹ'' \-.,?!]", " ", line)
```

**Impact**:

- Reduces noise significantly
- Maintains tone integrity
- Improves downstream processing quality

---

### Stage 3: Text Normalization

**File**: `normalize_yoruba.py`

**Purpose**: Standardize formatting and typography.

**Process**:

1. **Lowercase**: Convert all text to lowercase
2. **Spacing**: `' '.join(line.split())` - normalize whitespace
3. **Punctuation**: Unify variants
   - Smart quotes → straight quotes
   - Em/en dashes → hyphens
   - Ellipsis variants → "..."

**Replacement Map**:

```python
replacements = {
    "'": "'",      # Right single quote
    """: '"',      # Smart quotes
    """: '"',
    "–": "-",      # En dash
    "—": "-",      # Em dash
    "…": "...",    # Ellipsis
}
```

---

### Stage 4: Tone Normalization

**File**: `tone_normalized.py`

**Purpose**: Fix Unicode composition issues for tone marks.

**Problem**:
Unicode has two ways to represent accented characters:

- **NFD** (Decomposed): `e` + combining accent (2 code points)
- **NFC** (Composed): `é` (1 code point)

**Solution**:
Map decomposed forms to composed forms for consistency.

**Mapping**:

```python
normalize_map = {
    "ẹ": "ẹ",  # Composed form
    "ṣ": "ṣ",
    "ọ": "ọ"
}
```

**Why This Matters**:

- Ensures consistent character representation
- Prevents duplicate entries in dictionaries
- Improves tokenizer accuracy
- Enables proper string matching

---

### Stage 5A: Basic Tokenization

**File**: `tokenizers/basic/tokenize_basic.py`

**Purpose**: Word-level tokenization with statistics.

**Process**:

1. Convert to lowercase
2. Remove non-Yorùbá characters
3. Split on whitespace
4. Count token frequencies
5. Generate vocabulary statistics

**Output**:

- `basic_tokens.json`: All tokens in order
- `token_frequencies.json`: Sorted by frequency

**Statistics Generated**:

- Total tokens: Millions
- Unique tokens: Thousands
- Top 20 most common words
- Frequency distribution

**Use Cases**:

- Vocabulary analysis
- Word frequency studies
- Basic text preprocessing
- Feature extraction for ML

---

### Stage 5B: BPE Tokenization

**File**: `tokenizers/train_bpe_tokenizer.py`

**Purpose**: Subword tokenization using Byte-Pair Encoding.

**Configuration**:

```python
trainer = trainers.BpeTrainer(
    vocab_size=50000,
    min_frequency=2,
    special_tokens=["[PAD]", "[UNK]", "[CLS]", "[SEP]", "[MASK]"]
)
```

**Advantages**:

- Handles rare/unknown words
- Captures morphological patterns
- Efficient vocabulary size
- Better for neural models

**Normalization**:

- NFD Unicode normalization
- Lowercase conversion
- Whitespace pre-tokenization

**Output**: `yoruba_bpe_tokenizer.json`

**Use Cases**:

- Transformer model input
- Language modeling
- Machine translation
- Text generation

---

### Stage 5C: Tone Dictionary Building

**File**: `tones/tone_dictionary.py`

**Purpose**: Extract tone variations for each word.

**Process**:

1. Read normalized corpus
2. Extract unique words
3. Strip tones to get base form
4. Map base form → all tone variants

**Example Entry**:

```json
{
  "ba": ["ba", "bà", "bá"],
  "ni": ["ni", "ní", "nì"],
  "se": ["se", "sé", "sè", "ṣe", "ṣé", "ṣè"]
}
```

**Tone Removal**:

```python
replacements = {
    "à": "a", "á": "a",
    "è": "e", "é": "e",
    "ẹ": "e", "ẹ̀": "e", "ẹ́": "e",
    "ò": "o", "ó": "o",
    "ọ": "o", "ọ̀": "o", "ọ́": "o",
    "ù": "u", "ú": "u",
    "ṣ": "s"
}
```

**Applications**:

- Tone prediction models
- Spell checking with tone awareness
- Text-to-speech systems
- Language learning tools
- Automatic tone marking

---

## 🎯 Best Practices

### 1. **Always Run Stages in Order**

Each stage depends on the output of the previous stage.

### 2. **Verify Output Quality**

Check file sizes and sample outputs after each stage:

```bash
wc -l yoruba_c3/yoruba_text_c3/cleaned_yoruba_c3.txt
head -n 20 yoruba_c3/yoruba_text_c3/cleaned_yoruba_c3.txt
```

### 3. **Monitor Progress**

All scripts include progress indicators:

```python
if (i + 1) % 50000 == 0:
    print(f"Processed {i + 1:,} lines...")
```

### 4. **Backup Important Files**

Before running destructive operations:

```bash
cp cleaned_yoruba_c3.txt cleaned_yoruba_c3.txt.backup
```

### 5. **Use Version Control**

Commit after each successful stage:

```bash
git add .
git commit -m "Complete Stage 2: Text cleaning"
```

---

## 📈 Performance Metrics

| Stage         | Input Size | Output Size | Processing Time | Lines/sec |
| ------------- | ---------- | ----------- | --------------- | --------- |
| Loading       | 75 MB (gz) | 77 MB       | ~10s            | 56,000    |
| Cleaning      | 77 MB      | ~70 MB      | ~30s            | 18,700    |
| Normalization | 70 MB      | ~68 MB      | ~25s            | 22,500    |
| Tone Fix      | 68 MB      | ~68 MB      | ~15s            | 37,500    |
| Tokenization  | 68 MB      | ~50 MB      | ~40s            | 14,000    |

_Times are approximate and depend on hardware_

---

## 🔍 Quality Checks

### Visual Inspection

```bash
# Check random samples
shuf cleaned_yoruba_c3.txt | head -n 10
```

### Character Distribution

```python
from collections import Counter
text = open('cleaned_yoruba_c3.txt').read()
chars = Counter(text)
print(chars.most_common(30))
```

### Tone Mark Verification

```bash
# Count tone marks
grep -o "ẹ" tone_normalized_yoruba_c3.txt | wc -l
grep -o "ọ" tone_normalized_yoruba_c3.txt | wc -l
grep -o "ṣ" tone_normalized_yoruba_c3.txt | wc -l
```

---

## 🚨 Common Issues

### Issue 1: Unicode Errors

**Symptom**: Weird characters or encoding errors

**Solution**: Always use UTF-8:

```python
with open(file, 'r', encoding='utf-8') as f:
```

### Issue 2: Memory Issues

**Symptom**: Out of memory errors

**Solution**: Process in chunks:

```python
with open(input_file) as f:
    for line in f:  # Streaming, not loading all at once
        process(line)
```

### Issue 3: Missing Tone Marks

**Symptom**: Tone marks disappear

**Solution**: Check Unicode normalization and preserve patterns in regex.

---

## 📚 Further Reading

- [Unicode Normalization Forms](https://unicode.org/reports/tr15/)
- [Byte-Pair Encoding Paper](https://arxiv.org/abs/1508.07909)
- [Yorùbá Language Wikipedia](https://en.wikipedia.org/wiki/Yoruba_language)
- [Yorùbá C3 Dataset Paper](https://www.aclweb.org/anthology/2020.lrec-1.335/)

---

**Questions?** Open an issue on GitHub!
