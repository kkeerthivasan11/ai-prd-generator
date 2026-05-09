from utils.pdf_generator import export_to_pdf
import os

def test_pdf():
    content = """# Test PRD
    ## Section 1: Emojis and Quotes
    - Here are some tricky chars: "Smart Quotes" and Emojis 🚀 and Bullet Points •
    - If this works, the export should be fixed.
    """
    try:
        if not os.path.exists('exports'):
            os.makedirs('exports')
        path = export_to_pdf(content, "test_output.pdf")
        print(f"Success! PDF created at: {path}")
    except Exception as e:
        print(f"Failed: {str(e)}")

if __name__ == "__main__":
    test_pdf()
