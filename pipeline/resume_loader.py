from pypdf import PdfReader

class FileLoader:
    def __init__(self, file_path):
        self.file_path = file_path

    def load_resume(self):
        """Load resume from PDF file.
        Args:
            file_path (str): Path to the resume PDF.
        Returns:
            str: Extracted text from the PDF file.
        """
        reader = PdfReader(self.file_path)
        resume_text = ""
        for page in reader.pages:
            text = page.extract_text() 
            if text:
                resume_text += text + "\n"
        return resume_text.strip()
        