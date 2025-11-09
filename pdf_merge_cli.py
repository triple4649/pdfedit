# pdf_merge_cli.py
import argparse
from pathlib import Path
from pypdf import PdfReader, PdfWriter

def parse_args():
    parser = argparse.ArgumentParser(description="PDF を結合する簡易ツール")
    parser.add_argument("files", nargs="+", help="結合したい PDF ファイル（順序に従う）")
    parser.add_argument("-o", "--output", required=True, help="出力ファイル名")
    return parser.parse_args()

def main():
    args = parse_args()
    writer = PdfWriter()
    for fp in args.files:
        reader = PdfReader(fp)
        for page in reader.pages:
            writer.add_page(page)
        print(f"追加: {fp}")
    with open(args.output, "wb") as f:
        writer.write(f)

    print(f"=== 完了: {args.output}")

if __name__ == "__main__":
    main()