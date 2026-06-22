from flask import Flask, request, jsonify
from flask_cors import CORS
from summarizer.summarizer import load_summarizer, summarize_text, summarize_file

app = Flask(__name__)
CORS(app)
summarizer = load_summarizer()  # load default model on startup

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status':'ok'})

@app.route('/summarize', methods=['POST'])
def summarize():
    data = request.get_json(force=True)
    if not data:
        return jsonify({'error':'no json body provided'}), 400
    if 'text' in data:
        text = data['text']
        summary = summarize_text(summarizer, text)
        return jsonify({'summary': summary})
    if 'file_path' in data:
        file_path = data['file_path']
        try:
            summary = summarize_file(summarizer, file_path)
            return jsonify({'summary': summary})
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    return jsonify({'error':'must provide `text` or `file_path` in JSON body'}), 400

if __name__ == '__main__':
    app.run(debug=True)
