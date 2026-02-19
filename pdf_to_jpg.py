# ------------------------------------------------------------
# Requirements for running this script on any system:
# 1. Install Python (version 3.8 or higher recommended).
# 2. Install PyMuPDF library:
#    pip install pymupdf
# 4. Works on Windows, Linux, and Mac.
# 5. Put your PDF files in the same folder as this script.
#    The script will create a new folder with the same name
#    as the PDF and save each page as an image (1.jpg, 2.jpg, ...).
# ------------------------------------------------------------

import os
import fitz  # PyMuPDF

# Use the folder where the script is located
input_folder = os.path.dirname(__file__)

# Loop through all PDF files in the folder
for file in os.listdir(input_folder):
    if file.endswith(".pdf"):
        pdf_path = os.path.join(input_folder, file)
        
        # Create output folder with the same name as the PDF (without extension)
        folder_name = os.path.splitext(file)[0]
        output_folder = os.path.join(input_folder, folder_name)
        os.makedirs(output_folder, exist_ok=True)
        
        # Open PDF
        doc = fitz.open(pdf_path)
        
        # Save each page as an image
        for i in range(len(doc)):
            page = doc[i]
            pix = page.get_pixmap()
            image_path = os.path.join(output_folder, f"{i+1}.jpg")
            pix.save(image_path)
        
        print(f"Done: {file} -> {folder_name}")
        print("Done")
