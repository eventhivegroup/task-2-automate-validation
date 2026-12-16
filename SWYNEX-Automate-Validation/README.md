# SWYNEX – Automate Validation

## Project Description
A Python-based invoice validation tool developed as part of the Swynex Python Developer Internship Task 02.

## Features
- Validates invoice data from CSV files.
- Checks for positive quantities.
- Calculates subtotal, tax and invoice total using Decimal arithmetic.
- Detects missing and invalid input.
- Generates validated invoice output.
- Maintains validation logs.

## Technologies Used
- Python
- CSV
- Decimal
- Logging

## Project Structure
```text
SWYNEX-Automate-Validation/
├── input/
├── output/
├── logs/
├── screenshots/
├── main.py
└── README.md
```

## How to Run
```bash
python main.py
```

## Test Results
- Normal input: 160 valid, 0 invalid.
- Empty input: Detected successfully.
- Invalid quantity: 159 valid, 1 invalid.

## Output
Generated file: `output/validated_invoices.csv`

## Note
All data used is fictional practice data provided for learning purposes.