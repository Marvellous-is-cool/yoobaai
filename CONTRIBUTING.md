# Contributing to Yooba

First off, thank you for considering contributing to Yooba! It's people like you that make Yooba a great toolkit for Yorùbá NLP.

## 🌟 Ways to Contribute

### 1. **Report Bugs** 🐛

- Use the GitHub issue tracker
- Describe the bug clearly
- Include steps to reproduce
- Share your environment details (OS, Python version)

### 2. **Suggest Enhancements** 💡

- Open an issue with the tag "enhancement"
- Clearly describe your feature idea
- Explain why it would be useful for the community

### 3. **Improve Documentation** 📝

- Fix typos or clarify existing docs
- Add examples and use cases
- Translate documentation to other languages

### 4. **Submit Code** 💻

- Fix bugs
- Add new features
- Improve performance
- Write tests

## 🚀 Getting Started

### Setting Up Your Development Environment

1. **Fork the repository**

```bash
# Click the "Fork" button on GitHub
```

2. **Clone your fork**

```bash
git clone https://github.com/YOUR_USERNAME/yooba.git
cd yooba
```

3. **Create a virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

4. **Install dependencies**

```bash
pip install -r requirements.txt
```

5. **Create a branch for your changes**

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

## 📋 Contribution Guidelines

### Code Style

- Follow PEP 8 style guide for Python code
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and modular

**Example:**

```python
def normalize_yoruba_text(text: str) -> str:
    """
    Normalize Yorùbá text by fixing tone marks and formatting.

    Args:
        text: Raw Yorùbá text with potential encoding issues

    Returns:
        Normalized text with proper tone marks
    """
    # Implementation here
    return normalized_text
```

### Commit Messages

Write clear, descriptive commit messages:

```bash
# Good examples
git commit -m "Add tone variation detection to dictionary builder"
git commit -m "Fix Unicode normalization bug in tokenizer"
git commit -m "Update README with installation instructions"

# Bad examples
git commit -m "fixed stuff"
git commit -m "updates"
```

### Pull Request Process

1. **Update documentation** for any changed functionality
2. **Add tests** if you're adding new features
3. **Ensure all tests pass** before submitting
4. **Update the README.md** if needed
5. **Reference any related issues** in your PR description

**PR Template:**

```markdown
## Description

Brief description of what this PR does

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement

## Testing

How did you test these changes?

## Related Issues

Fixes #123
```

## 🧪 Testing

Before submitting your PR, test your changes:

```bash
# Run basic tests
python -m pytest

# Test specific functionality
python load_yoruba_data.py
python tokenizers/basic/tokenize_basic.py
```

## 📖 Documentation Standards

When documenting:

- Use clear, simple language
- Include code examples
- Add comments for complex logic
- Update relevant README sections

## 🌍 Language Considerations

Since this is a Yorùbá language project:

- Preserve all tone marks (àáèéẹọṣ, etc.)
- Test with various Yorùbá text inputs
- Be mindful of Unicode normalization issues
- Document any language-specific decisions

## 💬 Communication

- **Questions?** Open a GitHub issue with the "question" tag
- **Discussions?** Use GitHub Discussions
- **Quick help?** Comment on relevant issues

## 🎯 Priority Areas

We especially welcome contributions in these areas:

1. **More tokenization strategies** (WordPiece, SentencePiece)
2. **POS tagging** for Yorùbá
3. **Named Entity Recognition** (NER)
4. **Spell checking** functionality
5. **Machine translation** models
6. **Text-to-speech** with tone pronunciation
7. **More test coverage**
8. **Performance optimizations**

## ✅ Checklist Before Submitting

- [ ] Code follows the style guidelines
- [ ] Self-review of code completed
- [ ] Comments added for complex parts
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] All tests pass
- [ ] No breaking changes (or documented if necessary)

## 📜 Code of Conduct

### Our Pledge

We pledge to make participation in our project a harassment-free experience for everyone, regardless of:

- Age, body size, disability
- Ethnicity, gender identity
- Level of experience
- Nationality, personal appearance
- Race, religion
- Sexual identity and orientation

### Our Standards

**Positive behavior:**

- Using welcoming and inclusive language
- Being respectful of differing viewpoints
- Gracefully accepting constructive criticism
- Focusing on what is best for the community

**Unacceptable behavior:**

- Trolling, insulting/derogatory comments
- Public or private harassment
- Publishing others' private information
- Other conduct inappropriate in a professional setting

## 🙏 Recognition

Contributors will be recognized in:

- The project README
- Release notes for significant contributions
- GitHub contributors page

## 📝 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Ẹ ṣeun púpọ̀ fún ìdásí yín!** (Thank you very much for your contribution!)

Questions? Feel free to reach out by opening an issue.
