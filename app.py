#!/usr/bin/env python3
"""
Simple Flask Web App Demo for Citation Formatter
"""

from flask import Flask, render_template_string, request, jsonify
from citation_formatter import format_citation

app = Flask(__name__)

# Simple HTML template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Citation Formatter Demo</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Inter', -apple-system, sans-serif;
            background: #f5f5f5;
            padding: 20px;
        }
        .container {
            max-width: 900px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        h1 {
            color: #2563EB;
            margin-bottom: 10px;
        }
        .subtitle {
            color: #6B7280;
            margin-bottom: 30px;
        }
        label {
            display: block;
            font-weight: 600;
            margin-bottom: 8px;
            color: #111827;
        }
        textarea, select {
            width: 100%;
            padding: 12px;
            border: 1px solid #E5E7EB;
            border-radius: 6px;
            font-family: 'Fira Code', monospace;
            font-size: 14px;
            margin-bottom: 20px;
        }
        textarea {
            min-height: 200px;
            resize: vertical;
        }
        select {
            font-family: 'Inter', sans-serif;
        }
        button {
            background: #2563EB;
            color: white;
            padding: 12px 24px;
            border: none;
            border-radius: 6px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: background 0.2s;
        }
        button:hover {
            background: #1D4ED8;
        }
        .output {
            margin-top: 30px;
            padding: 20px;
            background: #F9FAFB;
            border: 1px solid #E5E7EB;
            border-radius: 6px;
            display: none;
        }
        .output.show {
            display: block;
        }
        .output h2 {
            color: #111827;
            margin-bottom: 15px;
            font-size: 18px;
        }
        .citation {
            line-height: 1.8;
            color: #374151;
        }
        .info {
            margin-top: 15px;
            padding-top: 15px;
            border-top: 1px solid #E5E7EB;
            color: #6B7280;
            font-size: 14px;
        }
        .error {
            background: #FEE2E2;
            border-color: #F87171;
            color: #991B1B;
        }
        .actions {
            margin-top: 15px;
            display: flex;
            gap: 10px;
        }
        .btn-copy {
            background: #10B981;
            color: white;
            padding: 8px 16px;
            border: none;
            border-radius: 4px;
            font-size: 14px;
            font-weight: 500;
            cursor: pointer;
            transition: background 0.2s;
        }
        .btn-copy:hover {
            background: #059669;
        }
        .btn-copy.copied {
            background: #6B7280;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>📚 Citation Formatter Demo</h1>
        <p class="subtitle">Python + Jinja2 - Quick Demo</p>
        
        <form id="citationForm">
            <label for="bibtex">BibTeX Input:</label>
            <textarea id="bibtex" name="bibtex" placeholder="@article{einstein1905,
  author = {Albert Einstein},
  title = {On the Electrodynamics of Moving Bodies},
  journal = {Annalen der Physik},
  year = {1905},
  volume = {17},
  pages = {891--921}
}">@article{einstein1905,
  author = {Albert Einstein},
  title = {On the Electrodynamics of Moving Bodies},
  journal = {Annalen der Physik},
  year = {1905},
  volume = {17},
  pages = {891--921}
}</textarea>
            
            <label for="style">Citation Style:</label>
            <select id="style" name="style">
                <option value="HARVARD">Harvard</option>
                <option value="APA">APA</option>
                <option value="MLA">MLA</option>
                <option value="CHICAGO">Chicago</option>
            </select>
            
            <button type="submit">Format Citation</button>
        </form>
        
        <div id="output" class="output">
            <h2>📝 Formatted Output:</h2>
            <div id="result" class="citation"></div>
            <div class="actions">
                <button id="copyBtn" class="btn-copy" onclick="copyToClipboard()">
                    📋 Copy
                </button>
            </div>
            <div id="info" class="info"></div>
        </div>
    </div>
    
    <script>
        let formattedText = '';
        
        document.getElementById('citationForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const bibtex = document.getElementById('bibtex').value;
            const style = document.getElementById('style').value;
            const output = document.getElementById('output');
            const result = document.getElementById('result');
            const info = document.getElementById('info');
            
            try {
                const response = await fetch('/format', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ bibtex, style })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    result.innerHTML = data.data.html;
                    // Store plain text for copying
                    formattedText = data.data.plain_text || result.innerText;
                    info.textContent = `✅ Formatted ${data.data.entry_count} entries using ${style} style`;
                    output.classList.remove('error');
                    output.classList.add('show');
                } else {
                    result.textContent = data.error.message;
                    info.textContent = '';
                    output.classList.add('error', 'show');
                }
            } catch (error) {
                result.textContent = 'Error: ' + error.message;
                info.textContent = '';
                output.classList.add('error', 'show');
            }
        });
        
        async function copyToClipboard() {
            const btn = document.getElementById('copyBtn');
            const result = document.getElementById('result');
            
            try {
                // Copy both plain text and rich text (with HTML formatting)
                const htmlContent = result.innerHTML;
                const plainText = result.innerText;
                
                // Use Clipboard API to copy both formats
                const clipboardItem = new ClipboardItem({
                    'text/html': new Blob([htmlContent], { type: 'text/html' }),
                    'text/plain': new Blob([plainText], { type: 'text/plain' })
                });
                
                await navigator.clipboard.write([clipboardItem]);
                
                // Visual feedback
                btn.textContent = '✓ Copied!';
                btn.classList.add('copied');
                
                setTimeout(() => {
                    btn.textContent = '📋 Copy';
                    btn.classList.remove('copied');
                }, 2000);
            } catch (err) {
                console.error('Failed to copy:', err);
                // Fallback to plain text
                try {
                    await navigator.clipboard.writeText(result.innerText);
                    btn.textContent = '✓ Copied (plain)';
                    btn.classList.add('copied');
                    setTimeout(() => {
                        btn.textContent = '📋 Copy';
                        btn.classList.remove('copied');
                    }, 2000);
                } catch (fallbackErr) {
                    alert('Failed to copy to clipboard');
                }
            }
        }
    </script>
</body>
</html>
"""


@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)


@app.route('/format', methods=['POST'])
def format_endpoint():
    try:
        data = request.get_json()
        bibtex = data.get('bibtex', '')
        style = data.get('style', 'HARVARD')
        
        if not bibtex:
            return jsonify({
                'success': False,
                'error': {
                    'code': 'EMPTY_INPUT',
                    'message': 'BibTeX input is required'
                }
            }), 400
        
        result = format_citation(bibtex, style)
        
        return jsonify({
            'success': True,
            'data': result
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {
                'code': 'FORMAT_ERROR',
                'message': str(e)
            }
        }), 400


if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    
    print("\n" + "=" * 60)
    print("🚀 Citation Formatter Demo Server")
    print("=" * 60)
    print(f"📍 Port: {port}")
    print("⌨️  Press Ctrl+C to stop")
    print("=" * 60 + "\n")
    
    app.run(host='0.0.0.0', port=port, debug=False)

