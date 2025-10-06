import os
from PyPDF2 import PdfMerger

# Input aur output folder
input_folder = "pdfs"
output_folder = "output"
output_file = "merged_output.pdf"

# Output folder agar nahi hai to bana lo
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

def merge_pdfs():
    merger = PdfMerger()
    pdf_files = [f for f in os.listdir(input_folder) if f.endswith(".pdf")]

    if not pdf_files:
        print(" No PDF files found in the folder.")
        return

    print(f" Found {len(pdf_files)} PDF files. Merging...")

    for pdf in sorted(pdf_files):
        file_path = os.path.join(input_folder, pdf)
        merger.append(file_path)
        print(f" Added: {pdf}")

    # Final output path
    output_path = os.path.join(output_folder, output_file)
    merger.write(output_path)
    merger.close()

    print(f"\n Successfully merged PDFs into: {output_path}")

if __name__ == "__main__":
    merge_pdfs()
