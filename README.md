# Yooba - Yorùbá NLP Toolkit 🇳🇬---

annotations_creators:

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)- expert-generated

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)language_creators:

- found

**Yooba** is a comprehensive Natural Language Processing (NLP) toolkit specifically designed for the Yorùbá language, a tonal language spoken by over 40 million people primarily in Nigeria, Benin, and Togo.language:

- yo

## 🎯 Key Achievementslicense:

- cc-by-nc-4.0

### 1. **Large-Scale Yorùbá Corpus Processing** 📚multilinguality:

- Successfully processed **562,238 sentences** from the Yorùbá C3 dataset- monolingual

- Built a robust data pipeline handling text extraction, cleaning, and normalizationsize_categories:

- Preserved linguistic integrity including tone marks (àáèéẹọṣ, etc.)- 100K<n<1M

source_datasets:

### 2. **Advanced Text Preprocessing Pipeline** 🔧- original

- **Data Loading**: Extracted and decompressed large `.gz` datasetstask_categories:

- **Text Cleaning**: Removed unwanted characters while preserving Yorùbá-specific diacritics- text-generation

- **Normalization**: Standardized text formatting, spacing, and punctuation- fill-mask

- **Tone Normalization**: Fixed Unicode decomposition issues for proper tone mark representationtask_ids:

- language-modeling

### 3. **Dual Tokenization Approach** 🔤- masked-language-modeling

- **Basic Tokenizer**: Word-level tokenization with frequency analysispaperswithcode_id: null

  - Generated comprehensive token statisticspretty_name: Yorùbá Text C3

  - Identified unique vocabulary patterns in Yorùbádataset_info:

- **BPE (Byte-Pair Encoding) Tokenizer**: Subword tokenization- config_name: plain_text

  - Trained on 50,000 vocabulary size  features:

  - Optimized for Yorùbá morphology  - name: text

  - Supports special tokens for downstream NLP tasks    dtype: string

  splits:

### 4. **Tone Dictionary Builder** 🎵  - name: train

- Automatic extraction of tone variations for Yorùbá words    num_bytes: 77094396

- Maps base forms to all tonal variations found in corpus    num_examples: 562238

- Critical resource for tone-sensitive NLP applications  download_size: 75407454

  dataset_size: 77094396

### 5. **Interactive Yorùbá Word Validator** 🎮- config_name: yoruba_text_c3

- Gamified approach to language learning and validation  features:

- Collects human-validated Yorùbá words with meanings  - name: text

- Community-driven vocabulary building    dtype: string

  splits:

## 🌟 Features  - name: train

    num_bytes: 77094396

- ✅ **Tone-Aware Processing**: Preserves and normalizes Yorùbá tone marks    num_examples: 562238

- ✅ **Scalable Pipeline**: Process millions of sentences efficiently  download_size: 75407454

- ✅ **Multiple Tokenization Strategies**: Word-level and subword tokenization  dataset_size: 77094396

- ✅ **Unicode Normalization**: Handles NFD/NFC composition issues---

- ✅ **Extensible Architecture**: Modular design for easy customization

- ✅ **Rich Statistics**: Frequency analysis and vocabulary insights# Dataset Card for Yorùbá Text C3



## 📋 Table of Contents## Table of Contents

- [Dataset Description](#dataset-description)

- [Installation](#installation)  - [Dataset Summary](#dataset-summary)

- [Quick Start](#quick-start)  - [Supported Tasks and Leaderboards](#supported-tasks-and-leaderboards)

- [Pipeline Overview](#pipeline-overview)  - [Languages](#languages)

- [Usage Examples](#usage-examples)- [Dataset Structure](#dataset-structure)

- [Project Structure](#project-structure)  - [Data Instances](#data-instances)

- [Dataset](#dataset)  - [Data Fields](#data-fields)

- [Contributing](#contributing)  - [Data Splits](#data-splits)

- [License](#license)- [Dataset Creation](#dataset-creation)

- [Acknowledgments](#acknowledgments)  - [Curation Rationale](#curation-rationale)

  - [Source Data](#source-data)

## 🚀 Installation  - [Annotations](#annotations)

  - [Personal and Sensitive Information](#personal-and-sensitive-information)

### Prerequisites- [Considerations for Using the Data](#considerations-for-using-the-data)

- Python 3.8 or higher  - [Social Impact of Dataset](#social-impact-of-dataset)

- pip package manager  - [Discussion of Biases](#discussion-of-biases)

  - [Other Known Limitations](#other-known-limitations)

### Setup- [Additional Information](#additional-information)

  - [Dataset Curators](#dataset-curators)

1. **Clone the repository**  - [Licensing Information](#licensing-information)

```bash  - [Citation Information](#citation-information)

git clone https://github.com/yourusername/yooba.git  - [Contributions](#contributions)

cd yooba

```## Dataset Description



2. **Create a virtual environment** (recommended)- **Repository:** https://github.com/ajesujoba/YorubaTwi-Embedding/

```bash- **Paper:** https://aclanthology.org/2020.lrec-1.335/

python -m venv venv- **Leaderboard:**

source venv/bin/activate  # On Windows: venv\Scripts\activate- **Point of Contact:** [Jesujoba Alabi](mailto:alabijesujoba@gmail.com)

```

### Dataset Summary

3. **Install dependencies**

```bashYorùbá Text C3 was collected from various sources from the web (Bible, JW300, books, news articles, wikipedia, etc)

pip install -r requirements.txtto compare pre-trained word embeddings (Fasttext and BERT) and embeddings and embeddings trained on curated Yorùbá Texts. 

```The dataset consists of clean texts (i.e texts with proper Yorùbá diacritics) like the Bible & JW300 and noisy texts (

with incorrect or absent diacritics)

## ⚡ Quick Startfrom other online sources like Wikipedia, BBC Yorùbá, and VON Yorùbá



### 1. Load and Process Yorùbá Data

### Supported Tasks and Leaderboards

```bash

python load_yoruba_data.pyFor training word embeddings and language models on Yoruba texts.

```

Extracts the Yorùbá C3 dataset and saves it to plain text format.### Languages



### 2. Run the Complete PipelineThe language supported is Yorùbá.



```bash## Dataset Structure

# Step 1: Clean the text

python clean_yoruba_text.py### Data Instances



# Step 2: Normalize formattingA data point is a sentence in each line.

python normalize_yoruba.py{

 'text': 'lílo àkàbà — ǹjẹ́ o máa ń ṣe àyẹ̀wò wọ̀nyí tó lè dáàbò bò ẹ́'

# Step 3: Fix tone marks}

python tone_normalized.py### Data Fields



# Step 4: Tokenize (choose one or both)- `text`: a `string` feature.

python tokenizers/basic/tokenize_basic.pya sentence text per line

python tokenizers/train_bpe_tokenizer.py

### Data Splits

# Step 5: Build tone dictionary

python tones/tone_dictionary.pyContains only the training split.

```

## Dataset Creation

### 3. Try the Interactive Validator

### Curation Rationale

```bash

python main.pyThe data was created to help introduce resources to new language - Yorùbá.

```

### Source Data

## 🔄 Pipeline Overview

#### Initial Data Collection and Normalization

```

📥 Raw Data (C3 Dataset)The dataset comes from various sources of the web like Bible, JW300, books, news articles, wikipedia, etc. 

    ↓See Table 1 in the [paper](https://www.aclweb.org/anthology/2020.lrec-1.335/) for the summary of the dataset and statistics

📄 Plain Text Extraction

    ↓#### Who are the source language producers?

🧹 Text Cleaning (remove noise, preserve tone marks)

    ↓[Jehovah Witness](https://www.jw.org/yo/) (JW300)

📏 Normalization (lowercase, spacing, punctuation)[Yorùbá Bible](http://www.bible.com/)

    ↓[Yorùbá Wikipedia](dumps.wikimedia.org/yowiki)

🎵 Tone Normalization (Unicode fix)[BBC Yorùbá](bbc.com/yoruba)

    ↓[VON Yorùbá](https://von.gov.ng/)

🔤 Tokenization (Basic & BPE)[Global Voices Yorùbá]( yo.globalvoices.org)

    ↓

📊 Analysis & Dictionary BuildingAnd other sources, see https://www.aclweb.org/anthology/2020.lrec-1.335/

```### Annotations



## 📖 Usage Examples#### Annotation process



### Basic Tokenization[More Information Needed]



```python#### Who are the annotators?

from tokenizers.basic.tokenize_basic import basic_tokenize

[More Information Needed]

text = "Báwo ni ọjọ́ rẹ ṣe lọ?"

tokens = basic_tokenize(text)### Personal and Sensitive Information

print(tokens)  # ['báwo', 'ni', 'ọjọ́', 'rẹ', 'ṣe', 'lọ']

```[More Information Needed]



### Load BPE Tokenizer## Considerations for Using the Data



```python### Social Impact of Dataset

from tokenizers import Tokenizer

[More Information Needed]

tokenizer = Tokenizer.from_file("tokenizers/yoruba_bpe/yoruba_bpe_tokenizer.json")

output = tokenizer.encode("Ẹ káàbọ̀ sí ilé wa")### Discussion of Biases

print(output.tokens)

```The dataset is biased to the religion domain (Christianity) because of the inclusion of JW300 and the Bible.



### Using the Tone Dictionary### Other Known Limitations



```python[More Information Needed]

import json

## Additional Information

with open("tones/yoruba_tone_dictionary.json", "r", encoding="utf-8") as f:

    tone_dict = json.load(f)### Dataset Curators



# Get all tone variations of a wordThe data sets were curated by Jesujoba Alabi and David Adelani, students of Saarland University, Saarbrücken, Germany .

variations = tone_dict.get("ba", [])

print(variations)  # ['ba', 'bà', 'bá', 'bā']### Licensing Information

```



## 📁 Project StructureThe data is under the [Creative Commons Attribution-NonCommercial 4.0 ](https://creativecommons.org/licenses/by-nc/4.0/legalcode)



```### Citation Information

yooba/```

├── README.md                    # This file@inproceedings{alabi-etal-2020-massive,

├── requirements.txt             # Python dependencies    title = "Massive vs. Curated Embeddings for Low-Resourced Languages: the Case of {Y}or{\`u}b{\'a} and {T}wi",

├── LICENSE                      # MIT License    author = "Alabi, Jesujoba  and

├── CONTRIBUTING.md              # Contribution guidelines      Amponsah-Kaakyire, Kwabena  and

│      Adelani, David  and

├── main.py                      # Interactive word validator      Espa{\~n}a-Bonet, Cristina",

├── load_yoruba_data.py         # Dataset extraction    booktitle = "Proceedings of the 12th Language Resources and Evaluation Conference",

├── clean_yoruba_text.py        # Text cleaning    month = may,

├── normalize_yoruba.py         # Text normalization    year = "2020",

├── tone_normalized.py          # Tone mark fixing    address = "Marseille, France",

│    publisher = "European Language Resources Association",

├── tokenizers/                  # Tokenization modules    url = "https://www.aclweb.org/anthology/2020.lrec-1.335",

│   ├── train_bpe_tokenizer.py  # BPE tokenizer training    pages = "2754--2762",

│   ├── basic/    abstract = "The success of several architectures to learn semantic representations from unannotated text and the availability of these kind of texts in online multilingual resources such as Wikipedia has facilitated the massive and automatic creation of resources for multiple languages. The evaluation of such resources is usually done for the high-resourced languages, where one has a smorgasbord of tasks and test sets to evaluate on. For low-resourced languages, the evaluation is more difficult and normally ignored, with the hope that the impressive capability of deep learning architectures to learn (multilingual) representations in the high-resourced setting holds in the low-resourced setting too. In this paper we focus on two African languages, Yor{\`u}b{\'a} and Twi, and compare the word embeddings obtained in this way, with word embeddings obtained from curated corpora and a language-dependent processing. We analyse the noise in the publicly available corpora, collect high quality and noisy data for the two languages and quantify the improvements that depend not only on the amount of data but on the quality too. We also use different architectures that learn word representations both from surface forms and characters to further exploit all the available information which showed to be important for these languages. For the evaluation, we manually translate the wordsim-353 word pairs dataset from English into Yor{\`u}b{\'a} and Twi. We extend the analysis to contextual word embeddings and evaluate multilingual BERT on a named entity recognition task. For this, we annotate with named entities the Global Voices corpus for Yor{\`u}b{\'a}. As output of the work, we provide corpora, embeddings and the test suits for both languages.",

│   │   └── tokenize_basic.py   # Word-level tokenizer    language = "English",

│   └── yoruba_bpe/    ISBN = "979-10-95546-34-4",

│       └── tokenizer.json      # Trained BPE model}

│```

├── tones/                       # Tone processing

│   ├── tone_dictionary.py      # Dictionary builder### Contributions

│   └── yoruba_tone_dictionary.json  # Generated dictionary

│Thanks to [@dadelani](https://github.com/dadelani) for adding this dataset.
├── yoruba_c3/                   # Dataset and processed files
│   └── yoruba_text_c3/
│       ├── data/                # Raw dataset
│       ├── plain_text_yoruba_c3.txt
│       ├── cleaned_yoruba_c3.txt
│       ├── normalized_yoruba_c3.txt
│       └── tone_normalized_yoruba_c3.txt
│
└── docs/                        # Additional documentation
    └── PIPELINE.md             # Detailed pipeline docs
```

## 📊 Dataset

This project uses the **Yorùbá Text C3** dataset:

- **Size**: 562,238 sentences
- **Source**: [YorubaTwi-Embedding](https://github.com/ajesujoba/YorubaTwi-Embedding/)
- **License**: CC-BY-NC-4.0
- **Citation**:
```bibtex
@inproceedings{alabi-etal-2020-massive,
    title = "Massive vs. Curated Embeddings for Low-Resourced Languages: the Case of Yoruba and {T}wi",
    author = "Alabi, Jesujoba and Amponsah-Kaakyire, Kwabena and Adelani, David and Espa{\~n}a-Bonet, Cristina",
    booktitle = "Proceedings of the 12th Language Resources and Evaluation Conference",
    year = "2020",
    pages = "2754--2762",
}
```

## 🎨 Key Technical Highlights

### Tone Mark Preservation
Yorùbá uses three tones (high, mid, low) represented by diacritics. Our pipeline:
- Maintains all tone marks (àáâ, èé, ẹ́ẹ̀, etc.)
- Fixes Unicode normalization issues (NFD/NFC)
- Ensures consistent representation across the corpus

### Efficient Processing
- Batch processing with progress indicators
- Memory-efficient streaming for large files
- Duplicate removal and deduplication

### Linguistic Accuracy
- Preserves Yorùbá-specific characters: ẹ, ọ, ṣ, gb
- Handles both oral and nasal vowels
- Maintains syllabic consonants

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details on:
- Code style guidelines
- Pull request process
- Adding new features
- Reporting bugs

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Yorùbá C3 Dataset**: Alabi et al. (2020)
- **Hugging Face Tokenizers**: For the excellent tokenization library
- **Colorama**: For beautiful terminal output
- The Yorùbá NLP community for continuous support

## 📧 Contact

For questions, suggestions, or collaborations:
- Open an issue on GitHub
- Email: your.email@example.com

## 🔮 Future Work

- [ ] Transformer model training for Yorùbá
- [ ] Named Entity Recognition (NER)
- [ ] Part-of-Speech (POS) tagging
- [ ] Machine Translation (Yorùbá ↔ English)
- [ ] Text-to-Speech with proper tone pronunciation
- [ ] Expand tone dictionary with semantic meanings
- [ ] Build Yorùbá spell checker

---

**Ẹ káàbọ̀ sí Yooba!** (Welcome to Yooba!)

Made with ❤️ for the Yorùbá language and community.
