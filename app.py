# Install dependencies first in Colab or local
# !pip install streamlit pdf2image pillow poppler-utils

import streamlit as st
from pdf2image import convert_from_bytes
from io import BytesIO

st.set_page_config(page_title="PDF to High-Res Image Converter", page_icon="📄")

st.title("📄 PDF to High-Res Image Converter")
st.write("Upload your PDF certificate and get a high-resolution image (PNG).")

# File uploader
uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file is not None:
    # Read PDF bytes
    pdf_bytes = uploaded_file.read()

    # Convert PDF → Images
    images = convert_from_bytes(pdf_bytes, dpi=300)

    # Assume certificate = 1st page
    img = images[0]

    # Preview in app
    st.image(img, caption="Preview of your certificate", use_column_width=True)

    # Save to buffer for download
    img_buffer = BytesIO()
    img.save(img_buffer, format="PNG")
    img_buffer.seek(0)

    # Download button
    st.download_button(
        label="⬇️ Download High-Resolution PNG",
        data=img_buffer,
        file_name="certificate.png",
        mime="image/png"
    )
    st.success("Conversion successful! Click the button above to download your image.")