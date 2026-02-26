# import fitz  # PyMuPDF
# import io
# from PIL import Image

# def extract_pdf_content(pdf_path: str):
#     """
#     Extracts raw text for Regex rules and saves images locally for the UI.
#     """
#     doc = fitz.open(pdf_path)
#     full_text = ""
#     extracted_images = []

#     for page_num in range(len(doc)):
#         page = doc.load_page(page_num)
        
#         # 1. Extract Text
#         full_text += page.get_text("text") + "\n"
        
#         # 2. Extract Images
#         image_list = page.get_images(full_screen=True)
#         for img_index, img in enumerate(image_list):
#             xref = img[0]
#             base_image = doc.extract_image(xref)
#             image_bytes = base_image["image"]
            
#             # Convert to PIL Image for the UI
#             image = Image.open(io.BytesIO(image_bytes))
#             extracted_images.append(image)

#     return full_text, extracted_images

import fitz  # PyMuPDF
import io
from PIL import Image

def extract_pdf_content(pdf_path: str):
    """
    Extracts raw text for Regex rules and saves images locally for the UI.
    """
    doc = fitz.open(pdf_path)
    full_text = ""
    extracted_images = []

    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        
        # 1. Extract Text
        full_text += page.get_text("text") + "\n"
        
        # 2. Extract Images (FIXED: changed full_screen to full)
        image_list = page.get_images(full=True)
        
        for img_index, img in enumerate(image_list):
            xref = img[0]
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]
            
            # Convert to PIL Image for the UI
            image = Image.open(io.BytesIO(image_bytes))
            extracted_images.append(image)

    return full_text, extracted_images