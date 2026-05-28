from pypdf import PdfWriter, PdfReader

def merge_pdfs(input_files, output_destination):
    """
    Takes a list of PDF file paths, merges them in order,
    and saves the final document to the output destination.
    """
    if not input_files:
        return False, "No files provided for merging."

    writer = PdfWriter()
    try:
        for pdf in input_files:
            reader = PdfReader(pdf)
            for page in reader.pages:
                writer.add_page(page)

        with open(output_destination, "wb") as fileobj:
            writer.write(fileobj)

        return True, "PDFs merged successfully!"
    except Exception as e:
        return False, f"An error occurred: {str(e)}"