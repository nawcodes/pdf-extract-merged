#!/usr/bin/env python3
"""
Script to extract and merge specific pages from multiple PDF files
"""

import os
import io
from datetime import datetime
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4


# ========== CONFIGURATION ==========
# Define PDF files and page ranges to extract
# Format: list of dict with keys "name" and "pages"
# Pages use format "start-end" (1-based index)
PDF_CONFIG = [
    {"name": "bab3.pdf", "pages": "14-17"},
    {"name": "bab4.pdf", "pages": "18-20"},
    {"name": "bab5.pdf", "pages": "23-28"},
    {"name": "bab6.pdf", "pages": "17-19"},
    {"name": "bab7.pdf", "pages": "24-27"},
    {"name": "bab8.pdf", "pages": "18-22"},
    {"name": "bab9.pdf", "pages": "18-19"},
    {"name": "bab10.pdf", "pages": "19-22"},
    {"name": "bab11.pdf", "pages": "19-22"},
    {"name": "bab12.pdf", "pages": "18-21"},
    {"name": "bab13.pdf", "pages": "23-27"},
    {"name": "bab14.pdf", "pages": "19-21"},
    {"name": "bab15.pdf", "pages": "21-22"},
    {"name": "bab16.pdf", "pages": "22-25"},
    {"name": "bab17.pdf", "pages": "19-24"},
    {"name": "bab18.pdf", "pages": "16-21"}

]

# Input and output folder paths
INPUT_FOLDER = "pdf_input"
OUTPUT_FOLDER = "output"
# Output filename will be auto-generated with format: merged-YYYYMMDD-HHMMSS.pdf
# ===================================


def parse_page_range(page_range_str):
    """
    Parse page range string into list of integers

    Args:
        page_range_str (str): Page range string, e.g., "15-18" or "10-10"

    Returns:
        list: List of page numbers (1-based)

    Example:
        parse_page_range("15-18") -> [15, 16, 17, 18]
        parse_page_range("10-10") -> [10]
    """
    try:
        start, end = map(int, page_range_str.split('-'))
        if start > end:
            raise ValueError(f"Invalid range: start ({start}) > end ({end})")
        return list(range(start, end + 1))
    except ValueError as e:
        raise ValueError(f"Invalid page range format '{page_range_str}': {e}")


def create_separator_page(filename):
    """
    Create a blank separator page with filename text in the center

    Args:
        filename (str): The filename to display on the separator page

    Returns:
        PdfReader page: A PDF page object with the filename text
    """
    # Create a buffer to store PDF
    buffer = io.BytesIO()

    # Create PDF canvas
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    # Set font and size
    c.setFont("Helvetica-Bold", 24)

    # Draw filename in the center of the page
    text_width = c.stringWidth(filename, "Helvetica-Bold", 24)
    x = (width - text_width) / 2
    y = height / 2

    c.drawString(x, y, filename)

    # Add a line below the text
    c.setFont("Helvetica", 12)
    separator_text = "— End of Section —"
    sep_width = c.stringWidth(separator_text, "Helvetica", 12)
    c.drawString((width - sep_width) / 2, y - 40, separator_text)

    # Save the PDF
    c.save()

    # Get the PDF from buffer
    buffer.seek(0)
    separator_pdf = PdfReader(buffer)

    return separator_pdf.pages[0]


def extract_pages_from_pdf(pdf_path, page_numbers):
    """
    Extract specific pages from a PDF file

    Args:
        pdf_path (str): Path to the PDF file
        page_numbers (list): List of page numbers to extract (1-based index)

    Returns:
        list: List of successfully extracted PDF pages

    Raises:
        FileNotFoundError: If PDF file is not found
        ValueError: If page number is out of range
    """
    # Validate file exists
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"File not found: {pdf_path}")

    # Open PDF
    reader = PdfReader(pdf_path)
    total_pages = len(reader.pages)

    extracted_pages = []

    for page_num in page_numbers:
        # Validate page number (1-based -> 0-based)
        if page_num < 1 or page_num > total_pages:
            raise ValueError(
                f"Page {page_num} out of range for {pdf_path} "
                f"(total pages: {total_pages})"
            )

        # Extract page (convert 1-based to 0-based index)
        page = reader.pages[page_num - 1]
        extracted_pages.append(page)

    return extracted_pages


def merge_pdf_pages(pdf_configs, input_folder, output_path):
    """
    Merge pages from multiple PDF files based on configuration

    Args:
        pdf_configs (list): List of dict with keys "name" and "pages"
        input_folder (str): Path to folder containing input PDFs
        output_path (str): Path to save merged PDF output

    Returns:
        dict: Process statistics (total files, total pages)
    """
    writer = PdfWriter()
    stats = {
        "total_files": 0,
        "total_pages": 0,
        "processed_files": []
    }

    for config in pdf_configs:
        filename = config["name"]
        page_range = config["pages"]

        print(f"\nProcessing: {filename} (pages {page_range})")

        try:
            # Parse page range
            page_numbers = parse_page_range(page_range)

            # Full path to PDF file
            pdf_path = os.path.join(input_folder, filename)

            # Extract pages
            pages = extract_pages_from_pdf(pdf_path, page_numbers)

            # Add extracted pages to writer
            for page in pages:
                writer.add_page(page)

            # Add separator page with filename
            separator_page = create_separator_page(filename)
            writer.add_page(separator_page)

            # Update statistics
            stats["total_files"] += 1
            stats["total_pages"] += len(pages)
            stats["processed_files"].append({
                "name": filename,
                "pages_extracted": len(pages)
            })

            print(f"  ✓ Successfully extracted {len(pages)} page(s)")
            print(f"  ✓ Added separator page for '{filename}'")

        except FileNotFoundError as e:
            print(f"  ✗ ERROR: {e}")
        except ValueError as e:
            print(f"  ✗ ERROR: {e}")
        except Exception as e:
            print(f"  ✗ UNEXPECTED ERROR: {e}")

    # Save merged result
    if stats["total_pages"] > 0:
        # Create output folder if it doesn't exist
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        with open(output_path, 'wb') as output_file:
            writer.write(output_file)

        print(f"\n{'='*60}")
        print(f"✓ Merged PDF successfully saved: {output_path}")
        print(f"  Total files processed: {stats['total_files']}")
        print(f"  Total pages merged: {stats['total_pages']}")
        print(f"{'='*60}")
    else:
        print("\n✗ No pages were successfully extracted!")

    return stats


def main():
    """
    Main function to run the script
    """
    print("="*60)
    print("PDF Page Extractor & Merger")
    print("="*60)

    # Generate filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    output_filename = f"merged-{timestamp}.pdf"
    output_path = os.path.join(OUTPUT_FOLDER, output_filename)

    # Validate input folder exists
    if not os.path.exists(INPUT_FOLDER):
        print(f"ERROR: Input folder '{INPUT_FOLDER}' not found!")
        print(f"Please create the folder and add PDF files to it.")
        return

    # Validate configuration is not empty
    if not PDF_CONFIG:
        print("ERROR: PDF_CONFIG is empty!")
        print("Please add PDF files to process.")
        return

    # Process and merge PDFs
    merge_pdf_pages(PDF_CONFIG, INPUT_FOLDER, output_path)


if __name__ == "__main__":
    main()
