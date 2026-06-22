import argparse
from summarizer.summarizer import load_summarizer, summarize_text, summarize_file

def main():
    parser = argparse.ArgumentParser(description='Intelligent Document Summarizer - CLI')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--file', '-f', help='Path to text file to summarize')
    group.add_argument('--text', '-t', help='Text to summarize (pass as a quoted string)')
    parser.add_argument('--model', '-m', default=None, help='HuggingFace model name (overrides default)')
    args = parser.parse_args()

    summarizer = load_summarizer(model_name=args.model)
    if args.file:
        print("Summarizing file:", args.file)
        summary = summarize_file(summarizer, args.file)
    else:
        print("Summarizing inline text")
        summary = summarize_text(summarizer, args.text)
    print('\n----- SUMMARY -----\n')
    print(summary)

if __name__ == '__main__':
    main()
