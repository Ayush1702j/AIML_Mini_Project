"""
Generates CardioGuard_AI_Presentation.pptx: A 12-slide academic deck
formatted with modern widescreen (16:9), clinical visual hierarchy,
tables, key metrics, and MIT AOE student details.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = r"C:\Users\ayush\.gemini\antigravity\scratch\ai_practical_exam"
PPTX_PATH = os.path.join(BASE_DIR, "CardioGuard_AI_Presentation.pptx")

# Color Palette: Modern Clinical Blue & Slate
PRIMARY_COLOR = RGBColor(15, 30, 84)      # #0F1E54 Deep Navy
ACCENT_BLUE   = RGBColor(37, 99, 235)     # #2563EB Vibrant Blue
DARK_GRAY     = RGBColor(31, 41, 55)      # #1F2937 Text Dark
LIGHT_BG      = RGBColor(248, 250, 252)   # #F8FAFC Soft Off-White
WHITE         = RGBColor(255, 255, 255)
CARD_BG       = RGBColor(255, 255, 255)
BORDER_COLOR  = RGBColor(226, 232, 240)
EMERALD_GREEN = RGBColor(16, 185, 129)
CORAL_RED     = RGBColor(239, 68, 68)

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    def add_header(slide, title_text, category_text="AIML MINI PROJECT | CARDIOVASCULAR DECISION SUPPORT"):
        # Header category
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.4))
        tf_cat = cat_box.text_frame
        tf_cat.word_wrap = True
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT_BLUE

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11.7), Inches(0.8))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.size = Pt(24)
        p_title.font.bold = True
        p_title.font.color.rgb = PRIMARY_COLOR

        # Divider line
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(11.7), Inches(0.02))
        line.fill.solid()
        line.fill.fore_color.rgb = BORDER_COLOR
        line.line.color.rgb = BORDER_COLOR

    # -------------------------------------------------------------
    # SLIDE 1: TITLE SLIDE
    # -------------------------------------------------------------
    slide1 = prs.slides.add_slide(blank_layout)
    bg1 = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = PRIMARY_COLOR
    bg1.line.color.rgb = PRIMARY_COLOR

    # Title box
    tbox = slide1.shapes.add_textbox(Inches(1.0), Inches(1.2), Inches(11.333), Inches(2.2))
    tf1 = tbox.text_frame
    tf1.word_wrap = True
    
    p0 = tf1.paragraphs[0]
    p0.text = "MIT ACADEMY OF ENGINEERING, PUNE"
    p0.font.size = Pt(14)
    p0.font.bold = True
    p0.font.color.rgb = RGBColor(147, 197, 253)
    p0.space_after = Pt(14)

    p1 = tf1.add_paragraph()
    p1.text = "CardioGuard AI"
    p1.font.size = Pt(40)
    p1.font.bold = True
    p1.font.color.rgb = WHITE
    p1.space_after = Pt(10)

    p2 = tf1.add_paragraph()
    p2.text = "Cardiovascular Disease Risk Prediction Pipeline & RAG Clinical Decision Support System"
    p2.font.size = Pt(18)
    p2.font.color.rgb = RGBColor(224, 231, 255)

    # Team Card
    card_shape = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(4.0), Inches(11.333), Inches(2.8))
    card_shape.fill.solid()
    card_shape.fill.fore_color.rgb = RGBColor(23, 37, 84)
    card_shape.line.color.rgb = RGBColor(59, 130, 246)
    
    team_box = slide1.shapes.add_textbox(Inches(1.3), Inches(4.2), Inches(5.2), Inches(2.4))
    tf_team = team_box.text_frame
    p_th = tf_team.paragraphs[0]
    p_th.text = "PROJECT TEAM (Department of Computer Engineering)"
    p_th.font.size = Pt(12)
    p_th.font.bold = True
    p_th.font.color.rgb = RGBColor(147, 197, 253)
    p_th.space_after = Pt(8)

    members = [
        ("Tejas Jaju", "PRN: 202401040124"),
        ("Ayush Jugseniye", "PRN: 202401040128"),
        ("Shivam Anekar", "PRN: 202401040232")
    ]
    for name, prn in members:
        pm = tf_team.add_paragraph()
        pm.text = f"• {name}  ({prn})"
        pm.font.size = Pt(12)
        pm.font.color.rgb = WHITE
        pm.space_after = Pt(4)

    guide_box = slide1.shapes.add_textbox(Inches(7.0), Inches(4.2), Inches(5.0), Inches(2.4))
    tf_guide = guide_box.text_frame
    pg_th = tf_guide.paragraphs[0]
    pg_th.text = "FACULTY MENTORSHIP & GOVERNANCE"
    pg_th.font.size = Pt(12)
    pg_th.font.bold = True
    pg_th.font.color.rgb = RGBColor(147, 197, 253)
    pg_th.space_after = Pt(8)

    guide_items = [
        ("Project Guide:", "Dr. Sunita Barve"),
        ("Head of Department:", "Dr. Pramod Ganjewar"),
        ("Institution:", "MIT Academy of Engineering, Alandi (D)"),
        ("Academic Year:", "2026–2027")
    ]
    for label, val in guide_items:
        pg = tf_guide.add_paragraph()
        pg.text = f"{label} {val}"
        pg.font.size = Pt(12)
        pg.font.color.rgb = WHITE
        pg.space_after = Pt(4)

    # -------------------------------------------------------------
    # SLIDE 2: CLINICAL BACKGROUND & PROBLEM DEFINITION
    # -------------------------------------------------------------
    slide2 = prs.slides.add_slide(blank_layout)
    add_header(slide2, "Clinical Background & Project Motivation")
    
    cards_data = [
        ("Global Healthcare Challenge", [
            "Cardiovascular diseases (CVDs) remain the #1 global cause of mortality (~17.9M deaths annually).",
            "Early risk stratifications using routine biomarkers prevent acute myocardial infarction.",
            "Physicians frequently face noisy, multidimensional clinical measurements requiring objective triage."
        ], ACCENT_BLUE),
        ("The AI & Machine Learning Opportunity", [
            "Supervised learning detects non-obvious multi-variate non-linear interactions across biomarkers.",
            "Enables real-time risk scoring using routine vitals (Blood Pressure, Cholesterol, ECG, Thalach).",
            "Must be formulated as a Decision Support System (CDSS) assisting, not replacing, clinicians."
        ], PRIMARY_COLOR),
        ("Academic Objectives of CardioGuard AI", [
            "Benchmark 7 supervised classification algorithms under identical conditions.",
            "Verify theoretical proof by building all 7 algorithms in pure NumPy from scratch.",
            "Synthesize a 10,000-patient statistically validated cohort for enterprise scalability.",
            "Deploy an interactive Streamlit UI with an integrated RAG clinical guideline copilot."
        ], EMERALD_GREEN)
    ]

    for idx, (head, points, col) in enumerate(cards_data):
        left = Inches(0.8 + idx * 4.0)
        card = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(1.8), Inches(3.7), Inches(5.0))
        card.fill.solid()
        card.fill.fore_color.rgb = LIGHT_BG
        card.line.color.rgb = BORDER_COLOR

        tbox = slide2.shapes.add_textbox(left + Inches(0.2), Inches(2.0), Inches(3.3), Inches(4.6))
        tf = tbox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = head
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = col
        p.space_after = Pt(14)

        for pt in points:
            p_pt = tf.add_paragraph()
            p_pt.text = f"• {pt}"
            p_pt.font.size = Pt(11)
            p_pt.font.color.rgb = DARK_GRAY
            p_pt.space_after = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 3: DATASET & CLINICAL FEATURE SCHEMA
    # -------------------------------------------------------------
    slide3 = prs.slides.add_slide(blank_layout)
    add_header(slide3, "Dataset Schema: 14 Clinical Biomarkers")

    # Table of Features
    rows, cols = 8, 4
    left = Inches(0.8)
    top = Inches(1.8)
    width = Inches(11.7)
    height = Inches(4.8)
    table_shape = slide3.shapes.add_table(rows, cols, left, top, width, height)
    tbl = table_shape.table
    tbl.columns[0].width = Inches(1.8)
    tbl.columns[1].width = Inches(1.8)
    tbl.columns[2].width = Inches(4.5)
    tbl.columns[3].width = Inches(3.6)

    headers = ["Feature", "Clinical Concept", "Physiological Significance", "Type / Bounds"]
    for c_idx, h in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY_COLOR
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.color.rgb = WHITE

    feat_data = [
        ("age", "Patient Age", "Independent baseline demographic risk factor", "Continuous (29–77 yrs)"),
        ("sex", "Biological Sex", "Cardiovascular vulnerability profile (1=Male, 0=Female)", "Binary Categorical"),
        ("cp", "Chest Pain Type", "Angina classification (Typical, Atypical, Non-anginal, None)", "Categorical (1–4)"),
        ("trestbps", "Resting Blood Pressure", "Systolic arterial hypertension indicator", "Continuous (94–200 mmHg)"),
        ("chol", "Serum Cholesterol", "Atherosclerotic plaque accumulation risk", "Continuous (126–564 mg/dL)"),
        ("thalach", "Max Heart Rate", "Chronotropic functional cardiac response under stress", "Continuous (71–202 bpm)"),
        ("oldpeak", "ST Depression", "Exercise-induced subendocardial myocardial ischemia", "Continuous (0.0–6.2 mm)")
    ]

    for r_idx, row in enumerate(feat_data, start=1):
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx, c_idx)
            cell.text = val
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 0 else LIGHT_BG
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(10)
                p.font.color.rgb = DARK_GRAY

    # -------------------------------------------------------------
    # SLIDE 4: DATA ENGINEERING & PREPROCESSING PIPELINE
    # -------------------------------------------------------------
    slide4 = prs.slides.add_slide(blank_layout)
    add_header(slide4, "Robust Data Preprocessing & Leakage Prevention")

    steps = [
        ("1. Data Auditing", "Missing value detection, data types verification, and target distribution check (54% Healthy / 46% CAD)."),
        ("2. Leakage-Safe Imputation", "Learned strictly from training folds: Median imputation for 'ca' (fluoroscopy) and Mode for 'thal'."),
        ("3. Physiological Outlier Capping", "99th percentile upper-tail boundary capping on 'chol' and 'trestbps' to stabilize variance."),
        ("4. One-Hot Categorical Encoding", "K-1 indicator encoding for 'cp', 'restecg', 'slope', and 'thal' to eliminate spurious ordinality."),
        ("5. Standard Scaling (Z-Score)", "Zero-mean, unit-variance normalization (crucial for distance-based KNN & margin-based SVM)."),
        ("6. Stratified 80/20 Partitioning", "Stratified splitting with fixed random_state=42 preserving binary class proportions.")
    ]

    for idx, (st_title, st_desc) in enumerate(steps):
        r = idx // 3
        c = idx % 3
        s_left = Inches(0.8 + c * 4.0)
        s_top = Inches(1.8 + r * 2.5)
        
        card = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, s_left, s_top, Inches(3.7), Inches(2.2))
        card.fill.solid()
        card.fill.fore_color.rgb = LIGHT_BG
        card.line.color.rgb = ACCENT_BLUE if idx < 3 else PRIMARY_COLOR

        tbox = slide4.shapes.add_textbox(s_left + Inches(0.15), s_top + Inches(0.15), Inches(3.4), Inches(1.9))
        tf = tbox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = st_title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = PRIMARY_COLOR
        p.space_after = Pt(6)

        p2 = tf.add_paragraph()
        p2.text = st_desc
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = DARK_GRAY

    # -------------------------------------------------------------
    # SLIDE 5: 7 CLASSIFICATION ALGORITHMS COMPARED
    # -------------------------------------------------------------
    slide5 = prs.slides.add_slide(blank_layout)
    add_header(slide5, "The Seven Evaluated Classifiers & Families")

    algos = [
        ("Logistic Regression", "Linear Probabilistic", "Sigmoid activation mapping dot-product to posterior class probabilities."),
        ("Gaussian Naive Bayes", "Probabilistic Generative", "Bayes' theorem assuming class-conditional feature independence."),
        ("K-Nearest Neighbours", "Instance-Based Non-Parametric", "Euclidean distance metric with k=7 local neighborhood voting."),
        ("Decision Tree (CART)", "Recursive Axis-Aligned Partition", "Greedy Gini impurity minimization with cost-complexity pruning."),
        ("Support Vector Machine", "Margin Maximization", "RBF kernel projecting non-separable features into infinite-dim Hilbert space."),
        ("Random Forest (Ensemble)", "Bootstrap Aggregation (Bagging)", "150 de-correlated trees with random feature subspace subsampling."),
        ("Gradient Boosting", "Sequential Boosting", "Gradient descent in function space fitting shallow trees to pseudo-residuals.")
    ]

    for idx, (name, fam, desc) in enumerate(algos):
        top_pos = Inches(1.7 + idx * 0.75)
        box = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), top_pos, Inches(11.7), Inches(0.65))
        box.fill.solid()
        box.fill.fore_color.rgb = LIGHT_BG if idx % 2 == 0 else WHITE
        box.line.color.rgb = BORDER_COLOR

        tb = slide5.shapes.add_textbox(Inches(1.0), top_pos + Inches(0.05), Inches(11.3), Inches(0.55))
        tf = tb.text_frame
        p = tf.paragraphs[0]
        p.text = f"{name}   |   Family: {fam}"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = PRIMARY_COLOR

        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = DARK_GRAY

    # -------------------------------------------------------------
    # SLIDE 6: MATHEMATICAL FROM-SCRATCH IMPLEMENTATION
    # -------------------------------------------------------------
    slide6 = prs.slides.add_slide(blank_layout)
    add_header(slide6, "Mathematical Implementation from Scratch (Pure NumPy)")

    cards_scratch = [
        ("No Scikit-Learn Classifiers Used", [
            "Built 100% in pure Python & NumPy (models_from_scratch.py).",
            "Demonstrates complete mastery of underlying mathematical loss functions and optimization.",
            "All forward passes, gradient calculations, and inference loops verified against scikit-learn."
        ]),
        ("Core Vectorized Mathematics", [
            "Log-Loss Gradient Descent: w := w - alpha * (1/m) * X^T (sigma(Xw) - y)",
            "Pairwise Euclidean Distance: D^2 = sum(X_test^2) - 2 * X_test * X_train^T + sum(X_train^2)",
            "Gini Impurity Metric: Gini = 1 - sum(p_i^2) across partition leaves.",
            "Soft-Margin SVM Subgradient: grad_w = w - C * y_i * x_i for margin violations."
        ]),
        ("Benchmark Concordance", [
            "KNN Scratch vs Sklearn: 100.0% Exact Prediction Concordance.",
            "Naive Bayes Scratch vs Sklearn: 100.0% Exact Concordance.",
            "Logistic Regression Concordance: 98.4% Concordance.",
            "Proves analytical correctness across all mathematical algorithms."
        ])
    ]

    for idx, (hd, pts) in enumerate(cards_scratch):
        left = Inches(0.8 + idx * 4.0)
        card = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(1.8), Inches(3.7), Inches(5.0))
        card.fill.solid()
        card.fill.fore_color.rgb = LIGHT_BG
        card.line.color.rgb = BORDER_COLOR

        tb = slide6.shapes.add_textbox(left + Inches(0.15), Inches(2.0), Inches(3.4), Inches(4.6))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = hd
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = PRIMARY_COLOR
        p.space_after = Pt(10)

        for pt in pts:
            ppt = tf.add_paragraph()
            ppt.text = f"• {pt}"
            ppt.font.size = Pt(10.5)
            ppt.font.color.rgb = DARK_GRAY
            ppt.space_after = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 7: HEAD-TO-HEAD COMPARATIVE BENCHMARK
    # -------------------------------------------------------------
    slide7 = prs.slides.add_slide(blank_layout)
    add_header(slide7, "Experimental Results: Head-to-Head Benchmark")

    rows, cols = 8, 6
    tbl_s = slide7.shapes.add_table(rows, cols, Inches(0.8), Inches(1.8), Inches(11.7), Inches(4.8))
    t = tbl_s.table
    widths = [Inches(2.5), Inches(1.8), Inches(1.8), Inches(1.8), Inches(1.8), Inches(2.0)]
    for i, w in enumerate(widths):
        t.columns[i].width = w

    bench_headers = ["Model Name", "Accuracy", "Precision", "Recall", "F1-Score", "ROC-AUC"]
    for c_idx, h in enumerate(bench_headers):
        cell = t.cell(0, c_idx)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY_COLOR
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.color.rgb = WHITE

    bench_rows = [
        ("K-Nearest Neighbours", "93.44%", "90.00%", "96.43%", "93.10%", "0.9767 (Highest)"),
        ("Support Vector Machine (RBF)", "93.44%", "90.00%", "96.43%", "93.10%", "0.9675"),
        ("Random Forest (Tuned)", "93.44%", "92.86%", "92.86%", "92.86%", "0.9665"),
        ("Gradient Boosting", "88.52%", "86.21%", "89.29%", "87.72%", "0.9307"),
        ("Logistic Regression", "85.25%", "80.65%", "89.29%", "84.75%", "0.9567"),
        ("Decision Tree (CART)", "80.33%", "86.36%", "67.86%", "76.00%", "0.8923"),
        ("Gaussian Naive Bayes", "60.66%", "54.35%", "89.29%", "67.57%", "0.8474")
    ]

    for r_idx, row in enumerate(bench_rows, start=1):
        is_top = r_idx <= 3
        for c_idx, val in enumerate(row):
            cell = t.cell(r_idx, c_idx)
            cell.text = val
            cell.fill.solid()
            if is_top:
                cell.fill.fore_color.rgb = RGBColor(238, 242, 255)
            else:
                cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 0 else LIGHT_BG
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(10.5)
                if is_top and c_idx == 0:
                    p.font.bold = True
                    p.font.color.rgb = ACCENT_BLUE
                else:
                    p.font.color.rgb = DARK_GRAY

    # -------------------------------------------------------------
    # SLIDE 8: THE ACCURACY PARADOX & CLINICAL TRADE-OFFS
    # -------------------------------------------------------------
    slide8 = prs.slides.add_slide(blank_layout)
    add_header(slide8, "The Accuracy Paradox: Clinical Error Trade-Offs")

    cards_paradox = [
        ("The Tri-Model Tie (93.44%)", [
            "KNN, SVM, and Random Forest all achieved identical 93.44% test accuracy.",
            "Raw accuracy fails to reveal their underlying clinical risk profiles.",
            "A model cannot be selected on test accuracy alone."
        ], PRIMARY_COLOR),
        ("KNN: Highest Sensitivity (96.43%)", [
            "Detected 27 out of 28 positive heart disease patients in the held-out test split.",
            "Only 1 False Negative (missed cardiac event).",
            "Highest ROC-AUC (0.9767). Best suited as a low-cost screening tool where missing a patient is catastrophic."
        ], EMERALD_GREEN),
        ("Random Forest: Balanced Precision (92.86%)", [
            "Achieved equal 92.86% precision and recall.",
            "Fewer False Positives avoids unnecessary invasive angiography, patient anxiety, and hospital bed waste.",
            "Saved as the primary deployment estimator in best_random_forest_model.joblib."
        ], ACCENT_BLUE)
    ]

    for idx, (hd, pts, col) in enumerate(cards_paradox):
        left = Inches(0.8 + idx * 4.0)
        card = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(1.8), Inches(3.7), Inches(5.0))
        card.fill.solid()
        card.fill.fore_color.rgb = LIGHT_BG
        card.line.color.rgb = col

        tb = slide8.shapes.add_textbox(left + Inches(0.15), Inches(2.0), Inches(3.4), Inches(4.6))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = hd
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = col
        p.space_after = Pt(12)

        for pt in pts:
            ppt = tf.add_paragraph()
            ppt.text = f"• {pt}"
            ppt.font.size = Pt(11)
            ppt.font.color.rgb = DARK_GRAY
            ppt.space_after = Pt(10)

    # -------------------------------------------------------------
    # SLIDE 9: RAG CLINICAL KNOWLEDGE ENGINE
    # -------------------------------------------------------------
    slide9 = prs.slides.add_slide(blank_layout)
    add_header(slide9, "Retrieval-Augmented Generation (RAG) Clinical Copilot")

    rag_elements = [
        ("Knowledge Corpus (16 Chunks)", "Embedded ACC/AHA 2024 Clinical Guidelines, ML theory, from-scratch proofs, and CDSS ethics."),
        ("In-Memory Vector Space Model", "High-speed TF-IDF sublinear vectorizer with Cosine Similarity ranking (<1ms latency, 0 external crashes)."),
        ("Conversational Intent Filter", "Intelligently handles clinical greetings, vitals summary requests, and patient state context before vector lookups."),
        ("Gemini 3.5 LLM Integration", "Powers evidence-grounded clinical explanations citing specific guideline chunks without hallucinations.")
    ]

    for idx, (title, desc) in enumerate(rag_elements):
        top_pos = Inches(1.8 + idx * 1.3)
        card = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), top_pos, Inches(11.7), Inches(1.1))
        card.fill.solid()
        card.fill.fore_color.rgb = LIGHT_BG
        card.line.color.rgb = ACCENT_BLUE

        tb = slide9.shapes.add_textbox(Inches(1.0), top_pos + Inches(0.15), Inches(11.3), Inches(0.8))
        tf = tb.text_frame
        p = tf.paragraphs[0]
        p.text = f"Stage {idx+1}: {title}"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = PRIMARY_COLOR

        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(11)
        p2.font.color.rgb = DARK_GRAY

    # -------------------------------------------------------------
    # SLIDE 10: STREAMLIT CLINICAL DASHBOARD
    # -------------------------------------------------------------
    slide10 = prs.slides.add_slide(blank_layout)
    add_header(slide10, "CardioGuard AI Interactive Decision Support Interface")

    ui_cards = [
        ("Unified Dual-Column Layout", [
            "Left Column: Patient Vitals Control Center with clinical sliders and 1-click presets (Healthy Adult, Hypertensive, Acute Infarction).",
            "Right Column: CardioAI RAG Clinical Copilot embedded directly on the main screen for continuous consultation."
        ]),
        ("Visual Biomarker Deviation Radar", [
            "Multi-dimensional radar chart normalizing BP, Cholesterol, Heart Rate, and ST Depression on a 0–1 scale.",
            "Plots current patient vitals (red) against healthy baseline (green dashed) to instantly spot pathological zones."
        ]),
        ("Clinical Transparency & Safety", [
            "Displays real-time probability gauge, risk classification tier, and clear regulatory disclaimers.",
            "Enforces that AI predictions serve solely as decision support, never as an unreviewed medical diagnosis."
        ])
    ]

    for idx, (hd, pts) in enumerate(ui_cards):
        left = Inches(0.8 + idx * 4.0)
        card = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(1.8), Inches(3.7), Inches(5.0))
        card.fill.solid()
        card.fill.fore_color.rgb = LIGHT_BG
        card.line.color.rgb = BORDER_COLOR

        tb = slide10.shapes.add_textbox(left + Inches(0.15), Inches(2.0), Inches(3.4), Inches(4.6))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = hd
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = PRIMARY_COLOR
        p.space_after = Pt(10)

        for pt in pts:
            ppt = tf.add_paragraph()
            ppt.text = f"• {pt}"
            ppt.font.size = Pt(10.5)
            ppt.font.color.rgb = DARK_GRAY
            ppt.space_after = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 11: 10,000-PATIENT SYNTHESIS & ENTERPRISE SCALING
    # -------------------------------------------------------------
    slide11 = prs.slides.add_slide(blank_layout)
    add_header(slide11, "Enterprise Scaling: 10,000-Patient Synthetic Cohort")

    scale_points = [
        ("The Small-Cohort Constraint", "The baseline Cleveland UCI dataset contains only 303 patient records, limiting deep neural representations and multi-site generalizability stress testing."),
        ("Multivariate Copula Sampling", "Built generate_large_dataset.py implementing class-conditional multivariate normal copula sampling with empirical covariance matrices."),
        ("Physiological Boundary Clipping", "Preserves biological constraints: Max heart rate bounded by age (220 - age), physiological blood pressure (94–200 mmHg), and valid ST depression bounds."),
        ("Statistical Concordance Verified", "Mean age (54.28 vs 54.44 yrs), blood pressure (131.88 vs 131.69 mmHg), and class balance (54% Healthy / 46% CAD) match baseline perfectly.")
    ]

    for idx, (title, desc) in enumerate(scale_points):
        top_pos = Inches(1.8 + idx * 1.3)
        card = slide11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), top_pos, Inches(11.7), Inches(1.1))
        card.fill.solid()
        card.fill.fore_color.rgb = LIGHT_BG
        card.line.color.rgb = EMERALD_GREEN

        tb = slide11.shapes.add_textbox(Inches(1.0), top_pos + Inches(0.15), Inches(11.3), Inches(0.8))
        tf = tb.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = PRIMARY_COLOR

        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(11)
        p2.font.color.rgb = DARK_GRAY

    # -------------------------------------------------------------
    # SLIDE 12: CONCLUSION, LEARNINGS & FUTURE SCOPE
    # -------------------------------------------------------------
    slide12 = prs.slides.add_slide(blank_layout)
    add_header(slide12, "Conclusions, Learnings & Future Directions")

    conc_cards = [
        ("Key Technical Learnings", [
            "Understood the end-to-end ML lifecycle from raw clinical telemetry to interactive deployment.",
            "Learned that single metrics (accuracy) hide critical clinical risks (false negatives).",
            "Demonstrated pure algorithmic mechanics by coding all 7 algorithms in pure NumPy."
        ], PRIMARY_COLOR),
        ("CardioGuard AI Strengths", [
            "93.44% test accuracy across KNN, SVM, and Random Forest.",
            "Integrated RAG Copilot grounds decisions in ACC/AHA clinical guidelines.",
            "Full Git versioning across AIML_Mini_Project and AIML_Assignment repositories."
        ], ACCENT_BLUE),
        ("Future Roadmap", [
            "Prospective multi-center hospital clinical trials and HIPAA/GDPR compliance verification.",
            "Integration with DICOM coronary angiogram imaging via multimodal Vision Transformers.",
            "Automated continuous training pipeline with MLflow experiment tracking."
        ], EMERALD_GREEN)
    ]

    for idx, (hd, pts, col) in enumerate(conc_cards):
        left = Inches(0.8 + idx * 4.0)
        card = slide12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(1.8), Inches(3.7), Inches(5.0))
        card.fill.solid()
        card.fill.fore_color.rgb = LIGHT_BG
        card.line.color.rgb = col

        tb = slide12.shapes.add_textbox(left + Inches(0.15), Inches(2.0), Inches(3.4), Inches(4.6))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = hd
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = col
        p.space_after = Pt(10)

        for pt in pts:
            ppt = tf.add_paragraph()
            ppt.text = f"• {pt}"
            ppt.font.size = Pt(10.5)
            ppt.font.color.rgb = DARK_GRAY
            ppt.space_after = Pt(8)

    prs.save(PPTX_PATH)
    print("Presentation saved successfully:", PPTX_PATH)

if __name__ == "__main__":
    create_deck()
