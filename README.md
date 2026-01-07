# Citation Formatter Demo

**Quick Python + Jinja2 Demo**

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd demo
pip install -r requirements.txt
```

### 2. Option A: Run CLI Demo

```bash
python citation_formatter.py
```

**Output:** Shows all citation styles in terminal

### 3. Option B: Run Web App

```bash
python app.py
```

Then open: **http://localhost:5000**

## 📁 Files

- `citation_formatter.py` - Core formatter logic
- `app.py` - Flask web demo
- `requirements.txt` - Dependencies

## 🎨 Features

✅ Parse BibTeX input  
✅ Support 4 citation styles:
- Harvard
- APA
- MLA
- Chicago

✅ Jinja2 templates for formatting  
✅ Web UI for testing  
✅ JSON API endpoint

## 📝 Example Usage

### Python Code

```python
from citation_formatter import format_citation

bibtex = """
@article{einstein1905,
  author = {Albert Einstein},
  title = {On the Electrodynamics of Moving Bodies},
  journal = {Annalen der Physik},
  year = {1905},
  volume = {17},
  pages = {891--921}
}
"""

result = format_citation(bibtex, style='HARVARD')
print(result['html'])
```

### API Request

```bash
curl -X POST http://localhost:5000/format \
  -H "Content-Type: application/json" \
  -d '{
    "bibtex": "@article{...}",
    "style": "HARVARD"
  }'
```

## 🔧 How It Works

1. **Parse BibTeX** → `bibtexparser` library
2. **Extract Data** → author, title, year, etc.
3. **Apply Template** → Jinja2 templates per style
4. **Return HTML** → Formatted citation

## 📦 Dependencies

- `bibtexparser` - BibTeX parsing
- `jinja2` - Template engine
- `flask` - Web framework (for app.py)

## 🎯 Next Steps

This demo shows the core concept. For production:

1. ✅ Add more citation styles
2. ✅ Better error handling
3. ✅ Support more entry types (@book, @inproceedings, etc.)
4. ✅ Add validation
5. ✅ Integrate with Spring Boot backend

## 📸 Screenshot

```
Web UI:
┌─────────────────────────────────────┐
│ 📚 Citation Formatter Demo          │
│                                     │
│ BibTeX Input:                       │
│ [Textarea with BibTeX]              │
│                                     │
│ Citation Style: [Harvard ▼]        │
│                                     │
│ [ Format Citation ]                 │
│                                     │
│ 📝 Formatted Output:                │
│ Einstein, A. (1905) 'On the...     │
│                                     │
│ ✅ Formatted 1 entries              │
└─────────────────────────────────────┘
```

---

**Demo created for LinguaKit project**

