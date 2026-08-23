import argparse
from core.processor import PatternExtractor
import csv
import json


def export_results(data, output_format="csv", filepath="parsed_output"):
    if not data:
        print("[-] No data extracted to export.")
        return

    if output_format.lower() == "csv":
        filename = f"{filepath}.csv"
        with open(filename, "w", newline="", encoding="utf-8-sig") as f:
            # Handles dictionary format (-t all) vs list format (-t specific)
            if isinstance(data, dict):
                writer = csv.writer(f)
                writer.writerow(["Category", "Match"])
                for category, matches in data.items():
                    for match in matches:
                        writer.writerow([category, match])
            else:
                writer = csv.writer(f)
                writer.writerow(["Match"])
                for match in data:
                    writer.writerow([match])
                    
        print(f"[+] Successfully exported results to {filename}")

    # --- JSON FORMATTING ---
    elif output_format.lower() == "json":
        filename = f"{filepath}.json"
        with open(filename, "w", encoding="utf-8") as f:
            # json.dump automatically handles dicts and lists natively!
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(f"[+] Successfully exported results to {filename}")

def main():
    parser = argparse.ArgumentParser(description="Automated Log and Text Entity Extractor")
    parser.add_argument("-f", "--file", required=True, help="Input file path")
    parser.add_argument("-t", "--type", default="all", help="Input pattern type (emails, ips, links, dates, phone_numbers, or 'all')")
    parser.add_argument("-o", "--output", default="csv", help="Output format: csv or json")
    args = parser.parse_args()

    extractor = PatternExtractor()

    with open(args.file, "r", encoding="utf-8", errors="ignore") as file:
        content = file.read()

    print(f"[*] Analyzing {args.file} for pattern: {args.type}...")

    results = None
    if args.type.lower() == "all":
        results = extractor.extract_all(content)
        for pattern_name, matches in results.items():
            print(f"\n[+] {pattern_name.upper()} ({len(matches)} found):")
            for match in matches[:5]:
                print(f"  - {match}")
    else:
        results = extractor.extract_single(content, args.type)
        print(f"[+] Found {len(matches := results)} matches for '{args.type}':")
        for match in matches[:5]:
            print(f"  - {match}")

    # Automatically write out the file for your records or client delivery
    export_results(results, output_format=args.output, filepath="log_extraction_results")

if __name__ == "__main__":
    main()