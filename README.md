# Intelligent Document Summarizer (Machine Learning)

This project provides a simple, extensible document summarization tool that uses Hugging Face Transformers.
It includes:
- `summarizer/summarizer.py`: core summarization functions (uses `transformers` pipeline)
- `app.py`: a minimal Flask app exposing a web endpoint (`/summarize`)
- `cli.py`: command-line interface to summarize files or plain text
- `requirements.txt`: Python dependencies
- `example_docs/sample.txt`: example document to test

## Quickstart (local)
1. Create a Python virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Run CLI:
   ```bash
   python cli.py --file example_docs/sample.txt
   ```
3. Run web app:
   ```bash
   python app.py
   # then POST JSON to http://127.0.0.1:5000/summarize with {"text": "..."} or {"file_path": "example_docs/sample.txt"}
   ```

## Notes
- The default model is `facebook/bart-large-cnn` but you can change it in `summarizer/summarizer.py`.
- Large models will be downloaded on first run and require internet access.
- This is a starter template — extend with PDF parsing, batching, caching, or an async worker for heavy loads.
