# Resume Agent

A Python tool that helps you maintain your resume in LaTeX format and automatically renders it to PDF when changes are made.

## Prerequisites

1. Install a LaTeX distribution:
   - Windows: Install [MiKTeX](https://miktex.org/download)
   - macOS: Install [MacTeX](https://www.tug.org/mactex/)
   - Linux: Install TexLive (`sudo apt-get install texlive-full`)

2. Make sure you have Python 3.8+ installed

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
- Windows:
```bash
.\venv\Scripts\activate
```
- Unix/MacOS:
```bash
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Edit your resume in `templates/resume.tex`

2. Run the resume agent:
```bash
python src/resume_renderer.py
```

The agent will:
- Initially render your resume to PDF
- Watch for changes in the LaTeX file
- Automatically re-render the PDF whenever you save changes
- Show status messages in the terminal

To stop the agent, press Ctrl+C in the terminal.

## Development

- Run tests:
```bash
pytest
```

- Format code:
```bash
black .
``` 