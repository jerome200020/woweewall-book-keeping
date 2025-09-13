import json
import sys
import pyperclip


class ReceiptFormatter:
    """
    Format the parsed receipt JSON into a tabular format for Excel.
    Also supports copying the formatted output to clipboard.
    """

    def __init__(self, copy_to_clipboard: bool = True):
        self.copy_to_clipboard = copy_to_clipboard

    def format_receipt(self, data: dict) -> str:
        """
        Convert receipt JSON into a tabular text format.
        """
        lines = []
        lines.append(f"Date: {data.get('transaction_date', '')}  Time: {data.get('transaction_time', '')}")
        lines.append(f"Merchant: {data.get('merchant_name', 'N/A')}")
        lines.append("")

        # Header row
        lines.append("Item\tQty\tPrice\tTotal\tPaid")

        for item in data.get("line_items", []):
            name = item.get("item_name", "")
            qty = item.get("item_quantity", "")
            price = item.get("item_price", "")
            total = item.get("item_total", "")
            # Empty checkbox for Excel
            lines.append(f"{name}\t{qty}\t{price}\t{total}\t☐")

        lines.append("")
        lines.append(f"TOTAL\t\t\t{data.get('total_amount', 0)}")

        return "\n".join(lines)

    def process_file(self, json_path: str) -> str:
        """
        Load JSON from file, format it, and optionally copy to clipboard.
        """
        with open(json_path, "r") as f:
            data = json.load(f)

        formatted = self.format_receipt(data)

        print(formatted)

        if self.copy_to_clipboard:
            pyperclip.copy(formatted)
            print("\n✅ Formatted receipt copied to clipboard! You can paste directly into Excel.")

        return formatted


def main():
    if len(sys.argv) < 2:
        print("Usage: python format.py <receipt.json>")
        sys.exit(1)

    json_path = sys.argv[1]

    formatter = ReceiptFormatter(copy_to_clipboard=True)
    formatter.process_file(json_path)


if __name__ == "__main__":
    main()
