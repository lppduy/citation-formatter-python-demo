#!/usr/bin/env python3
"""
Simple Citation Formatter Demo using BibTeX and Jinja2
"""

import bibtexparser
from jinja2 import Template


# Citation style templates
HARVARD_TEMPLATE = """
{%- for entry in entries -%}
{{ entry.author }} ({{ entry.year }}) '{{ entry.title }}', <i>{{ entry.journal }}</i>, {{ entry.volume }}, pp. {{ entry.pages }}.
{% endfor -%}
"""

APA_TEMPLATE = """
{%- for entry in entries -%}
{{ entry.author }} ({{ entry.year }}). {{ entry.title }}. <i>{{ entry.journal }}</i>, {{ entry.volume }}, {{ entry.pages }}.
{% endfor -%}
"""

MLA_TEMPLATE = """
{%- for entry in entries -%}
{{ entry.author }}. "{{ entry.title }}." <i>{{ entry.journal }}</i>, vol. {{ entry.volume }}, {{ entry.year }}, pp. {{ entry.pages }}.
{% endfor -%}
"""

CHICAGO_TEMPLATE = """
{%- for entry in entries -%}
{{ entry.author }}. "{{ entry.title }}." <i>{{ entry.journal }}</i> {{ entry.volume }} ({{ entry.year }}): {{ entry.pages }}.
{% endfor -%}
"""

STYLES = {
    'HARVARD': HARVARD_TEMPLATE,
    'APA': APA_TEMPLATE,
    'MLA': MLA_TEMPLATE,
    'CHICAGO': CHICAGO_TEMPLATE
}


def parse_bibtex(bibtex_string):
    """Parse BibTeX string and return entries"""
    bib_database = bibtexparser.loads(bibtex_string)
    
    entries = []
    for entry in bib_database.entries:
        entries.append({
            'id': entry.get('ID', ''),
            'type': entry.get('ENTRYTYPE', ''),
            'author': entry.get('author', 'Unknown'),
            'title': entry.get('title', 'Untitled'),
            'year': entry.get('year', 'n.d.'),
            'journal': entry.get('journal', ''),
            'volume': entry.get('volume', ''),
            'pages': entry.get('pages', ''),
        })
    
    return entries


def format_citation(bibtex_string, style='HARVARD'):
    """Format BibTeX citation using specified style"""
    
    if style not in STYLES:
        raise ValueError(f"Unsupported style: {style}. Available: {list(STYLES.keys())}")
    
    # Parse BibTeX
    entries = parse_bibtex(bibtex_string)
    
    # Get template
    template = Template(STYLES[style])
    
    # Render
    html_output = template.render(entries=entries)
    
    # Create plain text version (remove HTML tags)
    import re
    plain_text = re.sub(r'<[^>]+>', '', html_output)
    
    return {
        'html': html_output.strip(),
        'plain_text': plain_text.strip(),
        'entry_count': len(entries),
        'entries': entries
    }


def main():
    """Demo example"""
    
    # Sample BibTeX
    bibtex = """
    @article{einstein1905,
      author = {Albert Einstein},
      title = {On the Electrodynamics of Moving Bodies},
      journal = {Annalen der Physik},
      year = {1905},
      volume = {17},
      pages = {891--921}
    }
    
    @book{knuth1984,
      author = {Donald E. Knuth},
      title = {The TeXbook},
      journal = {Addison-Wesley},
      year = {1984},
      volume = {1},
      pages = {1--483}
    }
    """
    
    print("=" * 70)
    print("Citation Formatter Demo - Python + Jinja2")
    print("=" * 70)
    print()
    
    # Test all styles
    for style in STYLES.keys():
        result = format_citation(bibtex, style)
        
        print(f"📚 Style: {style}")
        print("-" * 70)
        print(result['html'])
        print()
        print(f"✅ Formatted {result['entry_count']} entries")
        print("=" * 70)
        print()


if __name__ == '__main__':
    main()

