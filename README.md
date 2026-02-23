# pdf-splitter

CLI tool to extract a page range from a PDF via stdin/stdout.

## Install

```bash
pip install -r requirements.txt
```

## Usage

```bash
cat input.pdf | python split.py <start> <end> > output.pdf
```

**Example** — extract pages 3 to 7:

```bash
cat report.pdf | python split.py 3 7 > pages_3_to_7.pdf
```
