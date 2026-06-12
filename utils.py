from pypdf import PdfReader
import io

def extract_text(file):

    try:
        # convert Streamlit file → bytes buffer (IMPORTANT FIX)
        pdf_bytes = io.BytesIO(file.read())

        reader = PdfReader(pdf_bytes)

        text = ""

        for page in reader.pages[:5]:  # LIMIT PAGES (VERY IMPORTANT)
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

        # LIMIT OUTPUT SIZE (CRITICAL FOR OLLAMA)
        return text[:3000]

    except Exception as e:
        return f"ERROR extracting PDF: {str(e)}"