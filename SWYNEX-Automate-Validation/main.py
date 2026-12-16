
import csv
import os
import sys
import logging
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from datetime import datetime

# Project paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FILE = os.path.join(BASE_DIR, "input", "practice-data.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
LOG_DIR = os.path.join(BASE_DIR, "logs")

# Create output folders if missing
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

# Logging setup
logging.basicConfig(
    filename=os.path.join(LOG_DIR, "validation.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

REQUIRED_FIELDS = [
    "invoice_id",
    "date",
    "customer_code",
    "quantity",
    "unit_price",
    "tax_rate"
]


def validate_invoice(row):
    errors = []

    # Check required fields
    for field in REQUIRED_FIELDS:
        if not row.get(field, "").strip():
            errors.append(f"Missing {field}")

    if errors:
        return None, errors

    try:
        # Validate date
        datetime.strptime(row["date"], "%Y-%m-%d")

        # Decimal arithmetic
        quantity = Decimal(row["quantity"])
        unit_price = Decimal(row["unit_price"])
        tax_rate = Decimal(row["tax_rate"])

        # Validate values
        if quantity <= 0:
            errors.append("Quantity must be positive")

        if unit_price < 0:
            errors.append("Unit price cannot be negative")

        if tax_rate < 0:
            errors.append("Tax rate cannot be negative")

        if errors:
            return None, errors

        # Calculate invoice total
        subtotal = quantity * unit_price
        tax_amount = subtotal * tax_rate / Decimal("100")
        total = (subtotal + tax_amount).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )

        return {
            "subtotal": str(subtotal.quantize(Decimal("0.01"))),
            "tax_amount": str(tax_amount.quantize(Decimal("0.01"))),
            "invoice_total": str(total)
        }, []

    except (InvalidOperation, ValueError):
        return None, ["Invalid numeric value or date"]


def main():
    input_file = sys.argv[1] if len(sys.argv) > 1 else INPUT_FILE

    if not os.path.exists(input_file):
        print("Error: Input file not found.")
        logging.error("Input file not found: %s", input_file)
        return

    valid_count = 0
    invalid_count = 0
    results = []

    try:
        with open(input_file, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != REQUIRED_FIELDS:
                print("Error: Invalid CSV header.")
                logging.error("Invalid CSV header.")
                return

            for row in reader:
                calculations, errors = validate_invoice(row)

                if errors:
                    invalid_count += 1
                    status = "INVALID"
                    error_message = "; ".join(errors)
                else:
                    valid_count += 1
                    status = "VALID"
                    error_message = ""

                result = dict(row)

                if calculations:
                    result.update(calculations)
                else:
                    result.update({
                        "subtotal": "",
                        "tax_amount": "",
                        "invoice_total": ""
                    })

                result["validation_status"] = status
                result["validation_error"] = error_message
                results.append(result)

        if not results:
            print("Error: Input CSV file is empty.")
            logging.error("Input CSV file is empty.")
            return

        output_file = os.path.join(
            OUTPUT_DIR, "validated_invoices.csv"
        )

        output_fields = REQUIRED_FIELDS + [
            "subtotal",
            "tax_amount",
            "invoice_total",
            "validation_status",
            "validation_error"
        ]

        with open(output_file, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=output_fields)
            writer.writeheader()
            writer.writerows(results)

        print("\nINVOICE VALIDATION REPORT")
        print("------------------------")
        print("Valid invoices:", valid_count)
        print("Invalid invoices:", invalid_count)
        print("Output file:", output_file)

        logging.info(
            "Validation completed. Valid: %d, Invalid: %d",
            valid_count, invalid_count
        )

    except (OSError, csv.Error) as error:
        print("Error:", error)
        logging.error("Processing failed: %s", error)


if __name__ == "__main__":
    main()
