from pypdf import PdfWriter
import os

def merge_pdfs_in_folder(input_folder, output_filename="merged-pdf.pdf"):
    """
    Merges all PDF files found in the specified input_folder into a single PDF.

    Args:
        input_folder (str): The path to the folder containing the PDF files.
        output_filename (str): The name of the output merged PDF file.
    """
    merger = PdfWriter()
    pdf_files_found = False

    # Ensure the input folder exists
    if not os.path.exists(input_folder):
        print(f"Error: Input folder '{input_folder}' does not exist.")
        return

    print(f"Scanning folder: {input_folder} for PDF files...")
    # Iterate over all files in the input folder
    for filename in os.listdir(input_folder):
        if filename.lower().endswith(".pdf"):
            filepath = os.path.join(input_folder, filename)
            try:
                print(f"Appending: {filename}")
                merger.append(filepath)
                pdf_files_found = True
            except Exception as e:
                print(f"Error appending {filename}: {e}")

    if pdf_files_found:
        try:
            merger.write(output_filename)
            print(f"Successfully merged PDFs into '{output_filename}'")
        except Exception as e:
            print(f"Error writing the merged PDF: {e}")
        finally:
            merger.close()
    else:
        print(f"No PDF files found in '{input_folder}'. No merge operation performed.")

# Example usage:
input_directory = "input_pdfs" # Create a folder named 'input_pdfs' and put your PDF files inside
output_pdf_name = "merged_document.pdf"

# Create the input folder if it doesn't exist for demonstration
if not os.path.exists(input_directory):
    os.makedirs(input_directory)
    print(f"Created directory: {input_directory}. Please place your PDF files here.")

# Call the function to merge PDFs
merge_pdfs_in_folder(input_directory, output_pdf_name)

