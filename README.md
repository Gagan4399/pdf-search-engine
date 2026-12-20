# Offline PDF Search & Auto-Quiz Engine

A Python terminal app that reads any text-based PDF locally, searches pages by keyword with hit-count ranking and context snippets, and generates offline fill-in-the-blank quizzes with live score tracking. Built from scratch without external AI APIs or internet access.

## Features

- **File Picker Popup:** Opens a standard OS file selection window (via `tkinter`) to load any PDF from your computer, and exits cleanly if canceled.
- **Keyword Search:** Case-insensitive search across all pages, sorted from most hits to fewest, showing the top 5 matching pages with a preview snippet (~60 characters before and after the first match).
- **Auto-Quiz Generator:** Extracts clean sentences (51 to 199 characters), selects random alphabetic words longer than 5 letters, hides one word per question, and builds a 5-question quiz with no repeated sentences.
- **Interactive Scoring:** Case-insensitive answer checking (trimmed of extra spaces) with immediate feedback and a final score tally.

## Project Structure

```text
pdf_search_engine/
├── src/
│   ├── extractor.py   # Reads PDF pages and cleans text using PyMuPDF
│   ├── search.py      # Case-insensitive keyword search, ranking, and snippets
│   ├── quiz.py        # Sentence extraction and fill-in-the-blank quiz builder
│   └── main.py        # File picker popup, interactive CLI menu, and quiz loop
├── requirements.txt   # Python dependencies
├── .gitignore         # Files excluded from Git
└── README.md          # Project documentation
```

## Requirements

- **Python** (PyMuPDF 2.x requires Python 3.11–3.15; earlier PyMuPDF 1.x releases support older versions)
- **PyMuPDF** (`pymupdf`) for PDF text extraction
- Standard library modules: `random` and `tkinter` (usually included with Windows/Conda Python; some minimal Linux setups may need `python3-tk` installed separately)

## Setup & Usage

1. Open a terminal inside the project folder (`pdf_search_engine`).
2. Activate your virtual environment (or create one):
   ```bash
   conda create -n pdf_search python=3.12
   conda activate pdf_search
   ```
3. Install the dependency:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   python src/main.py
   ```
5. Select any `.pdf` file in the popup window, then use the terminal menu:
   - `1` — Search PDF by keyword (shows total matching pages and top 5 ranked results)
   - `2` — Take a 5-question fill-in-the-blank quiz
   - `3` — Quit

*(Once this project is pushed to GitHub, you can also add a `git clone` command at the top of Setup using your repository URL.)*

## How It Works

1. **Extraction (`src/extractor.py`):** Opens the chosen PDF once with PyMuPDF and stores each page's number and cleaned text in a list of dictionaries so searching and quizzing stay fast.
2. **Search (`src/search.py`):** Counts case-insensitive keyword occurrences per page, extracts a preview snippet around the first match using `max`/`min` slice bounds, and sorts results in descending order by hit count.
3. **Quiz Engine (`src/quiz.py`):** Splits pages into sentences, shuffles them in place to avoid repeats, replaces a randomly chosen alphabetic word (>5 characters) with blanks, and stops once the requested number of questions is ready.
4. **Menu & File Picker (`src/main.py`):** Uses `tkinter.filedialog` to pick a PDF at runtime and runs a `while True` menu loop connecting search, quiz grading, and clean exit handling.

## Known Limitations

- **Scanned or image-only PDFs:** Pages without an embedded text layer return empty text (no OCR yet).
- **Non-Unicode font encodings:** PDFs using older custom font encodings may display garbled characters when extracted.
- **Short or table-style PDFs:** Because the quiz relies on period-separated sentences between 51 and 199 characters, non-prose PDFs can yield fewer than 5 questions (or none).

## Planned Improvements

- Add a menu option to switch PDFs without restarting the program.
- Handle empty quiz lists and empty search inputs with clearer messages.
- Let users choose the number of quiz questions (instead of fixed 5).
- Upgrade search ranking (for example, BM25) and add automated unit tests with `pytest`.