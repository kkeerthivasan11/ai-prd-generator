import os
from fpdf import FPDF
import markdown
from datetime import datetime

class PRDPDF(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 15)
        self.cell(0, 10, 'Product Requirements Document (PRD)', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def export_to_pdf(content, filename):
    pdf = PRDPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    
    # Calculate effective page width
    eff_width = pdf.w - 2 * pdf.l_margin
    
    # Add generation date
    pdf.set_font("Helvetica", 'I', 10)
    pdf.cell(0, 10, f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", 0, 1, 'R')
    pdf.ln(5)
    
    # Process content - cleaning non-latin1 characters to avoid FPDF errors
    safe_content = content.encode('latin-1', 'replace').decode('latin-1')
    
    lines = safe_content.split('\n')
    for line in lines:
        clean_line = line.strip()
        if not clean_line:
            pdf.ln(5)
            continue
            
        if clean_line.startswith('# '):
            pdf.set_font("Helvetica", 'B', 16)
            pdf.multi_cell(eff_width, 10, clean_line.replace('# ', '').strip())
            pdf.ln(2)
        elif clean_line.startswith('## '):
            pdf.set_font("Helvetica", 'B', 14)
            pdf.multi_cell(eff_width, 10, clean_line.replace('## ', '').strip())
            pdf.ln(2)
        elif clean_line.startswith('### '):
            pdf.set_font("Helvetica", 'B', 12)
            pdf.multi_cell(eff_width, 10, clean_line.replace('### ', '').strip())
            pdf.ln(2)
        elif clean_line.startswith('- ') or clean_line.startswith('* '):
            pdf.set_font("Helvetica", size=12)
            pdf.multi_cell(eff_width, 8, f"  - {clean_line[2:].strip()}")
        else:
            pdf.set_font("Helvetica", size=12)
            pdf.multi_cell(eff_width, 8, clean_line)
        
    filepath = os.path.join('exports', filename)
    if not os.path.exists('exports'):
        os.makedirs('exports')
    pdf.output(filepath)
    return filepath
