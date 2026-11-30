"""
Generates a professional, readable Project Source Code PDF with Table of Contents,
syntax styling, line numbers, and MIT AOE header.
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Preformatted, Table, TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

BASE_DIR = r"C:\Users\ayush\.gemini\antigravity\scratch\ai_practical_exam"
OUTPUT_PDF = os.path.join(BASE_DIR, "CardioGuard_AI_Source_Code.pdf")

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            super().showPage()
        super().save()

    def draw_page_number(self, page_count):
        if self._pageNumber > 1:
            self.saveState()
            self.setFont("Helvetica", 8)
            self.setFillColor(colors.HexColor("#4B5563"))
            # Header
            self.drawString(54, 11 * inch - 36, "CardioGuard AI | Source Code Documentation | MIT Academy of Engineering")
            self.setStrokeColor(colors.HexColor("#D1D5DB"))
            self.setLineWidth(0.5)
            self.line(54, 11 * inch - 42, 8.5 * inch - 54, 11 * inch - 42)
            # Footer
            self.line(54, 45, 8.5 * inch - 54, 45)
            self.drawString(54, 32, "Confidential - Academic Evaluation Use Only")
            page_text = f"Page {self._pageNumber} of {page_count}"
            self.drawRightString(8.5 * inch - 54, 32, page_text)
            self.restoreState()

def build_pdf():
    doc = SimpleDocTemplate(
        OUTPUT_PDF,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=colors.HexColor('#1E3A8A'),
        alignment=1,
        spaceAfter=12
    )

    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor('#374151'),
        alignment=1,
        spaceAfter=24
    )

    section_heading = ParagraphStyle(
        'SectionHeading',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor('#1E3A8A'),
        spaceBefore=14,
        spaceAfter=6
    )

    code_style = ParagraphStyle(
        'CodeStyle',
        parent=styles['Code'],
        fontName='Courier',
        fontSize=6.5,
        leading=8.5,
        textColor=colors.HexColor('#111827'),
    )

    elements = []

    # Title Page
    elements.append(Spacer(1, 40))
    elements.append(Paragraph("MIT Academy of Engineering, Alandi (D), Pune", ParagraphStyle('Inst', fontName='Helvetica-Bold', fontSize=14, alignment=1, textColor=colors.HexColor('#4B5563'))))
    elements.append(Paragraph("Department of Computer Engineering | Academic Year 2026–27", ParagraphStyle('Dept', fontName='Helvetica', fontSize=10, alignment=1, textColor=colors.HexColor('#6B7280'))))
    elements.append(Spacer(1, 30))
    elements.append(Paragraph("AIML MINI PROJECT<br/>SOURCE CODE DOCUMENTATION", title_style))
    elements.append(Paragraph("<b>Project Title:</b> CardioGuard AI – Cardiovascular Disease Risk Prediction Pipeline<br/><b>Course:</b> Artificial Intelligence and Machine Learning", subtitle_style))
    elements.append(Spacer(1, 20))

    meta_table = [
        [Paragraph("<b>Submitted By:</b>", styles['Normal']), Paragraph("<b>PRN / Seat No:</b>", styles['Normal'])],
        [Paragraph("Tejas Jaju", styles['Normal']), Paragraph("202401040124", styles['Normal'])],
        [Paragraph("Ayush Jugseniye", styles['Normal']), Paragraph("202401040128", styles['Normal'])],
        [Paragraph("Shivam Anekar", styles['Normal']), Paragraph("202401040232", styles['Normal'])],
        [Paragraph("<br/><b>Project Guide:</b> Dr. Sunita Barve", styles['Normal']), Paragraph("<br/><b>Head of Department:</b> Dr. Pramod Ganjewar", styles['Normal'])]
    ]
    t = Table(meta_table, colWidths=[240, 240])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#CBD5E1')),
        ('INNERGRID', (0,0), (-1,-2), 0.5, colors.HexColor('#E2E8F0')),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t)
    elements.append(Spacer(1, 30))

    elements.append(Paragraph("<b>Included Source Modules:</b>", styles['Heading3']))
    toc_data = [
        ["#", "Module Filename", "Primary Purpose / Description"],
        ["1", "train_and_evaluate.py", "Data preprocessing, imputation, scaling, 7-model training & CV benchmark"],
        ["2", "models_from_scratch.py", "All 7 classifiers built in Pure NumPy from mathematical first principles"],
        ["3", "app.py", "Interactive Streamlit CDSS interface, radar charts & live patient inference"],
        ["4", "rag_engine.py", "RAG Clinical Copilot, TF-IDF Vector Space Model & Gemini 3.5 engine"],
        ["5", "generate_large_dataset.py", "10,000-patient synthetic cohort generator with multivariate copula"]
    ]
    toc_table = Table(toc_data, colWidths=[25, 175, 280])
    toc_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E3A8A')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(toc_table)
    elements.append(PageBreak())

    # Code Modules
    modules = [
        ("1. train_and_evaluate.py", os.path.join(BASE_DIR, "train_and_evaluate.py")),
        ("2. models_from_scratch.py", os.path.join(BASE_DIR, "models_from_scratch.py")),
        ("3. app.py", os.path.join(BASE_DIR, "app.py")),
        ("4. rag_engine.py", os.path.join(BASE_DIR, "rag_engine.py")),
        ("5. generate_large_dataset.py", os.path.join(BASE_DIR, "generate_large_dataset.py")),
    ]

    for title, filepath in modules:
        if not os.path.exists(filepath):
            continue
        elements.append(Paragraph(title, section_heading))
        elements.append(Spacer(1, 4))
        
        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            lines = f.readlines()

        # Format with line numbers in chunks to fit gracefully
        chunk_size = 120
        for i in range(0, len(lines), chunk_size):
            chunk = lines[i:i+chunk_size]
            formatted_text = "".join(f"{j+1:4d} | {line[:105]}" for j, line in enumerate(chunk, start=i))
            elements.append(Preformatted(formatted_text, code_style))
            if i + chunk_size < len(lines):
                elements.append(Spacer(1, 6))

        elements.append(PageBreak())

    doc.build(elements, canvasmaker=NumberedCanvas)
    print("Code PDF generated successfully:", OUTPUT_PDF)

if __name__ == "__main__":
    build_pdf()
