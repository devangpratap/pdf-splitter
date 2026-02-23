import sys
from pypdf import PdfReader, PdfWriter


def split_pdf(input_stream, start_page, end_page, output_stream):
    reader = PdfReader(input_stream)
    total = len(reader.pages)

    if start_page < 1 or end_page > total or start_page > end_page:
        print(f"Error: invalid page range. PDF has {total} pages.", file=sys.stderr)
        sys.exit(1)

    writer = PdfWriter()
    for i in range(start_page - 1, end_page):
        writer.add_page(reader.pages[i])

    writer.write(output_stream)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: cat input.pdf | python split.py <start> <end> > output.pdf", file=sys.stderr)
        sys.exit(1)

    start = int(sys.argv[1])
    end = int(sys.argv[2])

    split_pdf(sys.stdin.buffer, start, end, sys.stdout.buffer)
