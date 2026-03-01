# AI Resume Analyzer

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![OpenAI](https://img.shields.io/badge/LLM-OpenAI-412991?logo=openai&logoColor=white)](https://platform.openai.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code Style](https://img.shields.io/badge/Style-Clean%20Architecture-informational)](#architecture)

A production-style Python tool that parses PDF resumes and extracts structured JSON using OpenAI models.

---

## Features

- 📄 Parse resume content from PDF files
- 🧠 Extract structured candidate data with OpenAI
- 🧾 Output consistent JSON schema for downstream systems
- 🧪 Test-ready structure with `pytest`
- ⚙️ Environment-based configuration for secure key management

---

## Architecture

```text
AI-Resume-Analyzer/
├── app/
│   ├── config.py        # Environment and runtime configuration
│   ├── pdf_parser.py    # PDF text extraction layer
│   ├── schemas.py       # Pydantic output schema definitions
│   ├── extractor.py     # LLM extraction orchestration
│   ├── cli.py           # Command-line interface
│   └── __main__.py      # python -m app entrypoint
├── tests/               # Unit tests
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

### Data Flow

1. **Input**: A local PDF resume path is provided via CLI.
2. **Parsing**: `pdf_parser.py` extracts normalized text from all PDF pages.
3. **LLM Extraction**: `extractor.py` sends text to OpenAI with strict JSON instructions.
4. **Validation**: Returned JSON is validated with Pydantic schemas.
5. **Output**: Structured JSON is printed to stdout or written to file.

---

## Installation

### 1) Clone repository

```bash
git clone https://github.com/yourname/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```

### 2) Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Configure environment

```bash
cp .env.example .env
```

Set your API key in `.env`:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

---

## Usage

### Basic usage (stdout)

```bash
python -m app path/to/resume.pdf
```

### Save JSON to file

```bash
python -m app path/to/resume.pdf --output output/resume.json
```

### Example output

```json
{
  "full_name": "Jane Doe",
  "summary": "Data Scientist with 5+ years of experience in NLP and MLOps.",
  "contact": {
    "email": "jane@example.com",
    "phone": "+1-555-0101",
    "location": "San Francisco, CA",
    "linkedin": "https://linkedin.com/in/janedoe",
    "github": "https://github.com/janedoe"
  },
  "skills": ["Python", "SQL", "LangChain", "Prompt Engineering"],
  "experience": [],
  "education": [],
  "certifications": [],
  "languages": ["English"]
}
```

---

## Testing

```bash
pytest -q
```

---

## Tech Stack

- **Python 3.10+**
- **OpenAI API** for LLM-based extraction
- **PyPDF** for PDF parsing
- **Pydantic** for schema validation
- **Pytest** for testing

---

## License

This project is licensed under the [MIT License](LICENSE).
