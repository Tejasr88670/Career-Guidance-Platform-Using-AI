import os
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml

TEMPLATE_PATH = r"C:\Users\Theju\Downloads\FINAL REVIEW TEMPLATE_MINI PROJECT CSE7102.pptx"
OUT_WORKSPACE = r"C:\Users\Theju\Downloads\career_guidance_ai\FINAL_REVIEW_PRJ_356_Career_Guidance_AI.pptx"
OUT_DOWNLOADS = r"C:\Users\Theju\Downloads\FINAL_REVIEW_PRJ_356_Career_Guidance_AI.pptx"
FIGS_DIR = Path(r"C:\Users\Theju\Downloads\career_guidance_ai\extracted_figs")

BLACK = RGBColor(0x1F, 0x1F, 0x1F)
DARK_BLUE = RGBColor(0x17, 0x36, 0x5D)
LINK_BLUE = RGBColor(0x05, 0x63, 0xC1)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)


def clear_text_frame(tf):
    """Clear all paragraphs except the first, and clear runs in the first."""
    for p in list(tf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)
    p0 = tf.paragraphs[0]
    for r in list(p0.runs):
        r._r.getparent().remove(r._r)
    # Remove any bullet XML from p0 if present
    pPr = p0._p.find(qn('a:pPr'))
    if pPr is not None:
        for tag in ('a:buNone', 'a:buChar', 'a:buAutoNum'):
            el = pPr.find(qn(tag))
            if el is not None:
                pPr.remove(el)
    return p0


def enable_bullet(p, bullet_char="•"):
    pPr = p._p.get_or_add_pPr()
    for tag in ('a:buNone', 'a:buChar', 'a:buAutoNum'):
        el = pPr.find(qn(tag))
        if el is not None:
            pPr.remove(el)
    buFont = parse_xml('<a:buFont xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" typeface="Arial"/>')
    buChar = parse_xml(f'<a:buChar xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" char="{bullet_char}"/>')
    pPr.append(buFont)
    pPr.append(buChar)
    pPr.set('marL', str(int(Inches(0.28))))
    pPr.set('indent', str(-int(Inches(0.20))))


def disable_bullet(p, hanging=False):
    pPr = p._p.get_or_add_pPr()
    for tag in ('a:buNone', 'a:buChar', 'a:buAutoNum', 'a:buFont'):
        el = pPr.find(qn(tag))
        if el is not None:
            pPr.remove(el)
    pPr.append(parse_xml('<a:buNone xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"/>'))
    if hanging:
        pPr.set('marL', str(int(Inches(0.32))))
        pPr.set('indent', str(-int(Inches(0.32))))
    else:
        pPr.set('marL', '0')
        pPr.set('indent', '0')


def add_styled_paragraph(tf, parts, first=False, font_name="Calibri", font_size=18,
                         space_before=0, space_after=8, line_spacing=1.15,
                         bullet=False, hanging=False, align=PP_ALIGN.LEFT, color=BLACK):
    """Add paragraph with mixed bold/regular runs."""
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_before = Pt(space_before)
    p.space_after = Pt(space_after)
    p.line_spacing = line_spacing
    if bullet:
        enable_bullet(p)
    else:
        disable_bullet(p, hanging=hanging)
    for text, is_bold in parts:
        r = p.add_run()
        r.text = text
        r.font.name = font_name
        r.font.size = Pt(font_size)
        r.font.bold = is_bold
        r.font.color.rgb = color
    return p


def set_cell_text(cell, text, font_name="Calibri", font_size=11, bold=False,
                  color=BLACK, align=PP_ALIGN.LEFT, bg_hex=None):
    tf = cell.text_frame
    tf.word_wrap = True
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = clear_text_frame(tf)
    p.alignment = align
    p.space_before = Pt(1)
    p.space_after = Pt(1)
    r = p.add_run()
    r.text = text
    r.font.name = font_name
    r.font.size = Pt(font_size)
    r.font.bold = bold
    r.font.color.rgb = color
    if bg_hex:
        tcPr = cell._tc.get_or_add_tcPr()
        for existing in tcPr.findall(qn('a:solidFill')):
            tcPr.remove(existing)
        tcPr.append(parse_xml(
            f'<a:solidFill xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
            f'<a:srgbClr val="{bg_hex}"/></a:solidFill>'
        ))


def move_slide(prs, old_index, new_index):
    slides = prs.slides._sldIdLst
    el = slides[old_index]
    slides.remove(el)
    slides.insert(new_index, el)


def add_caption_box(slide, left, top, width, text, font_size=11):
    tb = slide.shapes.add_textbox(left, top, width, Inches(0.32))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Pt(2)
    tf.margin_right = Pt(2)
    tf.margin_top = Pt(2)
    tf.margin_bottom = Pt(2)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = "Calibri"
    r.font.size = Pt(font_size)
    r.font.bold = True
    r.font.color.rgb = DARK_BLUE


def main():
    prs = Presentation(TEMPLATE_PATH)

    # =========================================================
    # SLIDE 1: Cover Slide — keep completely untouched
    # =========================================================

    # =========================================================
    # SLIDE 2: Project Details & Group Members
    # =========================================================
    s2 = prs.slides[1]

    # Shape[0]: PROJECT TITLE
    p = clear_text_frame(s2.shapes[0].text_frame)
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = "PRJ_356 - CAREER GUIDANCE PLATFORM USING ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING"
    r.font.name = "Cambria"
    r.font.size = Pt(22)
    r.font.bold = True
    r.font.color.rgb = DARK_BLUE

    # Shape[1]: Project ID
    p = clear_text_frame(s2.shapes[1].text_frame)
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = "Project ID: PRJ_356"
    r.font.name = "Cambria"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = DARK_BLUE

    # Shape[8]: Panel No
    p = clear_text_frame(s2.shapes[8].text_frame)
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = "Panel No: 26"
    r.font.name = "Cambria"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = DARK_BLUE

    # Shape[3]: Under the Supervision of
    tf3 = s2.shapes[3].text_frame
    p = clear_text_frame(tf3)
    add_styled_paragraph(tf3, [("Under the Supervision of,", True)], first=True,
                         font_name="Cambria", font_size=20, space_after=4, align=PP_ALIGN.CENTER, color=DARK_BLUE)
    add_styled_paragraph(tf3, [("Ms. Pathan Tasneem Farhana", True)], first=False,
                         font_name="Cambria", font_size=18, space_after=2, align=PP_ALIGN.LEFT, color=DARK_BLUE)
    add_styled_paragraph(tf3, [("Assistant Professor", True)], first=False,
                         font_name="Cambria", font_size=16, space_after=2, align=PP_ALIGN.LEFT, color=DARK_BLUE)
    add_styled_paragraph(tf3, [("School of Computer Science and Engineering", True)], first=False,
                         font_name="Cambria", font_size=16, space_after=2, align=PP_ALIGN.LEFT, color=DARK_BLUE)
    add_styled_paragraph(tf3, [("Presidency University", True)], first=False,
                         font_name="Cambria", font_size=16, space_after=0, align=PP_ALIGN.LEFT, color=DARK_BLUE)

    # Remove empty ghost table s2.shapes[2] from template
    ghost_tbl = s2.shapes[2]
    ghost_tbl._element.getparent().remove(ghost_tbl._element)

    # Shape[5] (now index shifted by -1, let's reference by name/index safely via list before removal, or index 4 after removal):
    sh5 = s2.shapes[4]
    sh5.left = Inches(0.47)
    sh5.top = Inches(4.85)
    sh5.width = Inches(12.2)
    tf5 = sh5.text_frame
    clear_text_frame(tf5)
    add_styled_paragraph(tf5, [("Name of the Program(s): ", True), ("B.Tech Information Science and Engineering (AI & Robotics)", False)],
                         first=True, font_name="Cambria", font_size=16, space_after=3, color=BLACK)
    add_styled_paragraph(tf5, [("Name of the HoD (Team Leader’s): ", True), ("Dr. Gopal Krishna Shyam", False)],
                         first=False, font_name="Cambria", font_size=16, space_after=3, color=BLACK)
    add_styled_paragraph(tf5, [("Name of the Program Project Coordinator (Team Leader’s): ", True), ("Ms. Sumita Guddin", False)],
                         first=False, font_name="Cambria", font_size=16, space_after=3, color=BLACK)
    add_styled_paragraph(tf5, [("Name of the School Project Coordinators: ", True), ("Mr. Muthuraju V", False)],
                         first=False, font_name="Cambria", font_size=16, space_after=0, color=BLACK)

    # Group Members Table (now index 5 after removing ghost_tbl)
    tbl_members = s2.shapes[5].table
    members = [
        ("1", "Theju M R", "20231ISE0169"),
        ("2", "Tejas R", "20231ISE0167"),
        ("3", "Mohammed Muaaz", "20231ISE0184"),
    ]
    for idx, (sl, name, roll) in enumerate(members, start=1):
        set_cell_text(tbl_members.cell(idx, 0), sl, font_name="Cambria", font_size=14, align=PP_ALIGN.CENTER)
        set_cell_text(tbl_members.cell(idx, 1), name, font_name="Cambria", font_size=14, align=PP_ALIGN.LEFT)
        set_cell_text(tbl_members.cell(idx, 2), roll, font_name="Cambria", font_size=14, align=PP_ALIGN.CENTER)

    # =========================================================
    # SLIDE 3: INDEX — keep untouched from template
    # =========================================================

    # =========================================================
    # SLIDE 4: Problem Statement
    # =========================================================
    s4 = prs.slides[3]
    tf4 = s4.shapes[1].text_frame
    clear_text_frame(tf4)
    add_styled_paragraph(
        tf4,
        [("Students entering college or preparing for placements often struggle to pick the right career path because technical roles have split into specialized areas like AI, Data Science, Cloud, and Cybersecurity.", False)],
        first=True, font_name="Calibri", font_size=19, space_after=10, bullet=True
    )
    add_styled_paragraph(
        tf4,
        [("Existing guidance mostly depends on ", False), ("manual counseling or overall GPA marks", True),
         (", which misses important skills such as programming, problem solving, communication, and creativity.", False)],
        first=False, font_name="Calibri", font_size=19, space_after=10, bullet=True
    )
    add_styled_paragraph(
        tf4,
        [("Most online career tools only print a job title and do not tell students ", False),
         ("which skills to build next", True), (" or store their past assessment history.", False)],
        first=False, font_name="Calibri", font_size=19, space_after=12, bullet=True
    )
    add_styled_paragraph(
        tf4,
        [("Who is affected: ", True), ("Undergraduate engineering students who do not have regular access to personalized career counseling.", False)],
        first=False, font_name="Calibri", font_size=19, space_after=10, bullet=True
    )
    add_styled_paragraph(
        tf4,
        [("Why it needs to be solved: ", True), ("An automated, data-driven platform helps students know their strengths early, find matching career domains, and follow a clear learning plan.", False)],
        first=False, font_name="Calibri", font_size=19, space_after=0, bullet=True
    )

    # =========================================================
    # SLIDE 5: Objectives
    # =========================================================
    s5 = prs.slides[4]
    tf5_obj = s5.shapes[1].text_frame
    clear_text_frame(tf5_obj)
    objectives = [
        ("Build a responsive web application ", "using Python Flask, HTML5, CSS3, and JavaScript that students can easily access from any browser."),
        ("Standardize student skill profiling ", "by collecting academic details (degree, branch, CGPA) and rating 7 core areas: programming, maths, communication, AI interest, data analysis, creativity, and problem solving."),
        ("Train and evaluate a Random Forest model ", "on a balanced dataset of 200 records to classify students across 8 IT career domains with over 80% accuracy."),
        ("Calculate match confidence and learning roadmaps ", "using model probability scores, showing 5 career-specific skills and a 4-step action plan."),
        ("Provide reliable database storage and history tracking ", "using MySQL with automatic SQLite fallback so students can review past recommendations on a personal dashboard.")
    ]
    for idx, (lead, rest) in enumerate(objectives):
        add_styled_paragraph(
            tf5_obj, [(lead, True), (rest, False)],
            first=(idx == 0), font_name="Calibri", font_size=19, space_after=12, bullet=True
        )

    # =========================================================
    # SLIDE 6: Literature / Research Understanding
    # =========================================================
    s6 = prs.slides[5]
    tf6 = s6.shapes[1].text_frame
    clear_text_frame(tf6)
    lit_items = [
        ("1. Personalized Career-Path Recommendation Model (Siswipraptini et al., 2024)",
         "Analyzed IT student skills and academic profiles with ML models to match job roles.",
         "Combining technical and personal attributes gives much better results than marks alone.",
         "Does not include a learning roadmap or a student dashboard to track progress over time."),
        ("2. Career Recommendation Using Machine Learning (ICICGR, 2026)",
         "Compared SVM, Random Forest, AdaBoost, and XGBoost on student skill assessment data.",
         "Random Forest performed well (~82.4% accuracy) on discrete skill ratings compared to linear models.",
         "Done only as an offline experiment without a deployable web app or database storage."),
        ("3. CareerAstra: Hybrid AI Recommendation System (Sree Vastha et al., 2026)",
         "Combined machine learning, cognitive profiling, and Large Language Models (LLMs) for students.",
         "Hybrid profiling helps generate clearer explanations for career options.",
         "Dependence on LLMs adds latency and API cost, making lightweight local deployment difficult.")
    ]
    for idx, (title, app_t, find_t, lim_t) in enumerate(lit_items):
        add_styled_paragraph(tf6, [(title, True)], first=(idx == 0), font_name="Calibri", font_size=13.5, space_after=1, color=DARK_BLUE)
        add_styled_paragraph(tf6, [("Approach: ", True), (app_t, False)], first=False, font_name="Calibri", font_size=12.5, space_after=1)
        add_styled_paragraph(tf6, [("Finding: ", True), (find_t, False), ("   |   Limitation: ", True), (lim_t, False)],
                             first=False, font_name="Calibri", font_size=12.5, space_after=7)

    add_styled_paragraph(tf6, [("Research Gap Addressed:", True)], first=False, font_name="Calibri", font_size=13.5, space_after=2, color=DARK_BLUE)
    add_styled_paragraph(
        tf6,
        [("Existing studies often stop at offline model testing or output only a job title. Our system integrates a fast Random Forest classifier into a complete Flask web app with confidence scores, 5 tailored skills, a 4-step roadmap, and MySQL/SQLite database failover.", False)],
        first=False, font_name="Calibri", font_size=12.5, space_after=0
    )

    # =========================================================
    # SLIDE 7: Methodology and Architecture
    # =========================================================
    s7 = prs.slides[6]
    sh7_body = s7.shapes[1]
    sh7_body.width = Inches(5.65)
    sh7_body.height = Inches(5.55)
    tf7 = sh7_body.text_frame
    clear_text_frame(tf7)

    add_styled_paragraph(tf7, [("System Workflow (8 Stages):", True)], first=True, font_name="Calibri", font_size=16, space_after=4, color=DARK_BLUE)
    add_styled_paragraph(
        tf7,
        [("Register → Login → Academic Profile → 7-Question Assessment (1–5 scale) → Feature Vectorization → Random Forest Prediction → Skill & Roadmap Report → Dashboard Tracking.", False)],
        first=False, font_name="Calibri", font_size=14, space_after=10
    )

    add_styled_paragraph(tf7, [("4-Tier System Architecture:", True)], first=False, font_name="Calibri", font_size=16, space_after=4, color=DARK_BLUE)
    arch_bullets = [
        ("Frontend UI: ", "HTML5, CSS3, and JavaScript with a live assessment progress counter."),
        ("Backend Server: ", "Python Flask routes handling Werkzeug password hashing and sessions."),
        ("ML Engine: ", "Random Forest Classifier (100 trees, Gini impurity) saved in career_model.pkl."),
        ("Database Layer: ", "Dual-engine MySQL 8.0 with automatic fallback to SQLite (4 tables: users, profiles, assessments, recommendations).")
    ]
    for lead, desc in arch_bullets:
        add_styled_paragraph(tf7, [(lead, True), (desc, False)], first=False, font_name="Calibri", font_size=13.5, space_after=5, bullet=True)

    # Insert Architecture / Workflow diagram on the right
    diag_path = str(FIGS_DIR / "p20_img0_799x499.jpeg")
    s7.shapes.add_picture(diag_path, Inches(6.70), Inches(1.45), width=Inches(5.95))
    add_caption_box(s7, Inches(6.70), Inches(5.25), Inches(5.95), "Figure: End-to-End Career Guidance System Workflow")

    # =========================================================
    # SLIDE 8: Implementation (100% Completed + 2 key screens)
    # =========================================================
    s8 = prs.slides[7]
    sh8_body = s8.shapes[1]
    sh8_body.width = Inches(6.05)
    sh8_body.height = Inches(5.55)
    tf8 = sh8_body.text_frame
    clear_text_frame(tf8)

    add_styled_paragraph(tf8, [("Completion Status: 100% Implemented & Tested", True)], first=True, font_name="Calibri", font_size=16, space_after=8, color=DARK_BLUE)

    impl_bullets = [
        ("Authentication & Security: ", "User registration, login, and logout using salted Werkzeug password hashes (PBKDF2/scrypt)."),
        ("Academic Profile Module: ", "Stores age, education level, degree, branch, and CGPA with SQL UPSERT support."),
        ("7-Skill Assessment & ML Engine: ", "Converts 7 ratings into a Pandas DataFrame; predicts across 8 careers with probability match %."),
        ("Dynamic Skills & 4-Step Roadmap: ", "Maps each predicted career to 5 domain skills and a 4-step preparation roadmap."),
        ("Student Dashboard & Dual DB: ", "Shows KPI cards, past prediction history, and auto-switches between MySQL and SQLite."),
        ("Testing Status: ", "All 7 Flask endpoints verified (200 OK); train_model.py & test_model.py tested cleanly.")
    ]
    for lead, desc in impl_bullets:
        add_styled_paragraph(tf8, [(lead, True), (desc, False)], first=False, font_name="Calibri", font_size=13.5, space_after=6, bullet=True)

    # Two screenshots on right side of Slide 8 (sized cleanly by height so zero overlap)
    pic_s8_1 = s8.shapes.add_picture(str(FIGS_DIR / "p27_img0_1272x947.jpeg"), Inches(8.15), Inches(1.15), height=Inches(2.35))
    pic_s8_1.left = int(Inches(9.85) - pic_s8_1.width / 2)
    pic_s8_1.line.color.rgb = RGBColor(0xD0, 0xD5, 0xDD)
    pic_s8_1.line.width = Pt(0.75)
    add_caption_box(s8, Inches(7.35), Inches(3.52), Inches(5.0), "Home Page (index.html)", font_size=10.5)

    pic_s8_2 = s8.shapes.add_picture(str(FIGS_DIR / "p28_img1_1253x887.png"), Inches(8.15), Inches(3.95), height=Inches(2.35))
    pic_s8_2.left = int(Inches(9.85) - pic_s8_2.width / 2)
    pic_s8_2.line.color.rgb = RGBColor(0xD0, 0xD5, 0xDD)
    pic_s8_2.line.width = Pt(0.75)
    add_caption_box(s8, Inches(7.35), Inches(6.32), Inches(5.0), "Student Profile Page (profile.html)", font_size=10.5)

    # =========================================================
    # ADD CONTINUATION SLIDE (Implementation - Screenshots)
    # =========================================================
    obj_layout = s8.slide_layout
    s8_extra = prs.slides.add_slide(obj_layout)
    s8_extra.shapes.title.text = "Implementation (Application Screenshots)"
    # Style title like template (Cambria)
    for r in s8_extra.shapes.title.text_frame.paragraphs[0].runs:
        r.font.name = "Cambria"
    # Remove empty body placeholder so screenshots have clean space
    for sh in list(s8_extra.placeholders):
        if sh.placeholder_format.idx == 1:
            sh._element.getparent().remove(sh._element)

    # 2x2 grid of screenshots sized cleanly by height with subtle border
    grid_items = [
        ("p29_img0_1253x888.jpeg", 3.55, 1.15, 3.48, "7-Question Career Assessment (assessment.html)"),
        ("p30_img0_1253x807.jpeg", 9.75, 1.15, 3.48, "Career Prediction & Match Score (recommendation.html)"),
        ("p30_img1_1253x717.png",  3.55, 3.92, 6.25, "Tailored Recommended Skills View"),
        ("p31_img1_1301x883.png",  9.75, 3.92, 6.25, "Student Portal & History Dashboard (dashboard.html)"),
    ]
    for fname, cx, top_in, cap_top_in, cap_txt in grid_items:
        pic = s8_extra.shapes.add_picture(str(FIGS_DIR / fname), Inches(cx), Inches(top_in), height=Inches(2.30))
        pic.left = int(Inches(cx) - pic.width / 2)
        pic.line.color.rgb = RGBColor(0xD0, 0xD5, 0xDD)
        pic.line.width = Pt(0.75)
        add_caption_box(s8_extra, Inches(cx - 2.6), Inches(cap_top_in), Inches(5.2), cap_txt, font_size=10.5)

    # Move s8_extra right after Slide 8 (index 8)
    move_slide(prs, len(prs.slides) - 1, 8)

    # =========================================================
    # SLIDE 10 (Original Slide 9): Results and Discussion
    # =========================================================
    s9 = prs.slides[9]
    sh9_body = s9.shapes[1]
    # Remove default text placeholder and place clean table + summary on left, comparison graph on right
    sh9_body._element.getparent().remove(sh9_body._element)

    # Caption for Result Table
    tb_cap = s9.shapes.add_textbox(Inches(0.65), Inches(1.10), Inches(6.25), Inches(0.35))
    p_cap = tb_cap.text_frame.paragraphs[0]
    p_cap.alignment = PP_ALIGN.CENTER
    r_cap = p_cap.add_run()
    r_cap.text = "Classification Results (20% Stratified Test Split – 40 Samples)"
    r_cap.font.name = "Calibri"
    r_cap.font.size = Pt(12)
    r_cap.font.bold = True
    r_cap.font.color.rgb = DARK_BLUE

    # Result Table (12 rows x 5 cols)
    rows_data = [
        ("Career Domain", "Precision", "Recall", "F1-Score", "Support"),
        ("AI Engineer", "1.00", "1.00", "1.00", "5"),
        ("Cloud Engineer", "0.62", "1.00", "0.77", "5"),
        ("Cybersecurity Analyst", "1.00", "1.00", "1.00", "5"),
        ("Data Analyst", "1.00", "1.00", "1.00", "5"),
        ("Data Scientist", "0.67", "0.80", "0.73", "5"),
        ("ML Engineer", "0.75", "0.60", "0.67", "5"),
        ("Software Developer", "1.00", "0.40", "0.57", "5"),
        ("UI UX Designer", "1.00", "1.00", "1.00", "5"),
        ("Overall Accuracy", "—", "—", "85.0%", "40"),
        ("Macro Average", "0.88", "0.85", "0.84", "40"),
    ]
    tbl_shape = s9.shapes.add_table(len(rows_data), 5, Inches(0.65), Inches(1.48), Inches(6.25), Inches(3.85))
    tbl_res = tbl_shape.table
    col_widths = [Inches(2.35), Inches(1.00), Inches(0.95), Inches(1.05), Inches(0.90)]
    for ci, w in enumerate(col_widths):
        tbl_res.columns[ci].width = w

    for ri, row_vals in enumerate(rows_data):
        for ci, val in enumerate(row_vals):
            cell = tbl_res.cell(ri, ci)
            if ri == 0:
                set_cell_text(cell, val, font_name="Calibri", font_size=10.5, bold=True, color=WHITE,
                              align=PP_ALIGN.CENTER, bg_hex="17365D")
            elif ri >= 9:
                set_cell_text(cell, val, font_name="Calibri", font_size=10.5, bold=True, color=DARK_BLUE,
                              align=PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER, bg_hex="DCE6F1")
            else:
                bg = "F2F5F9" if ri % 2 == 0 else "FFFFFF"
                set_cell_text(cell, val, font_name="Calibri", font_size=10, bold=False, color=BLACK,
                              align=PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER, bg_hex=bg)

    # Short Discussion bullets under table
    tb_disc = s9.shapes.add_textbox(Inches(0.65), Inches(5.45), Inches(6.25), Inches(1.45))
    tf_disc = tb_disc.text_frame
    tf_disc.word_wrap = True
    add_styled_paragraph(tf_disc, [("Key Observations:", True)], first=True, font_name="Calibri", font_size=12.5, space_after=2, color=DARK_BLUE)
    add_styled_paragraph(tf_disc, [("Random Forest achieved 85.0% test accuracy across 8 career domains, outperforming SVM (82.5%), Logistic Regression (82.5%), KNN (80.0%), and ICICGR benchmark (82.4%).", False)],
                         first=False, font_name="Calibri", font_size=11.5, space_after=3, bullet=True)
    add_styled_paragraph(tf_disc, [("Top Gini features: Creativity (19.21%), AI Interest (18.83%), and Data Analysis (16.82%).", False)],
                         first=False, font_name="Calibri", font_size=11.5, space_after=0, bullet=True)

    # Comparison Graph on right side
    s9.shapes.add_picture(str(FIGS_DIR / "comparison_graph.png"), Inches(7.15), Inches(1.45), width=Inches(5.55))
    add_caption_box(s9, Inches(7.15), Inches(5.30), Inches(5.55), "Figure: Classifier Accuracy Comparison on Career Dataset", font_size=11)

    # =========================================================
    # SLIDE 11 (Original Slide 10): GitHub Link
    # =========================================================
    s10 = prs.slides[10]
    tf10 = s10.shapes[3].text_frame
    clear_text_frame(tf10)
    add_styled_paragraph(tf10, [("Public GitHub Repository Link:", True)], first=True, font_name="Cambria", font_size=20, space_after=8, color=DARK_BLUE)

    p_link = tf10.add_paragraph()
    p_link.space_before = Pt(0)
    p_link.space_after = Pt(16)
    disable_bullet(p_link)
    r_link = p_link.add_run()
    r_link.text = "https://github.com/Tejasr88670/Career-Guidance-Platform-Using-AI"
    r_link.font.name = "Calibri"
    r_link.font.size = Pt(20)
    r_link.font.bold = True
    r_link.font.underline = True
    r_link.font.color.rgb = LINK_BLUE
    r_link.hyperlink.address = "https://github.com/Tejasr88670/Career-Guidance-Platform-Using-AI"

    add_styled_paragraph(tf10, [("Repository Contents (Public Access Enabled):", True)], first=False, font_name="Cambria", font_size=17, space_after=6, color=DARK_BLUE)
    repo_items = [
        ("Source Code: ", "Flask backend (app.py, database.py), ML scripts (train_model.py, test_model.py), HTML/CSS templates."),
        ("Dataset & Model: ", "career_dataset.csv (200 records) and trained career_model.pkl."),
        ("Project Report: ", "Final formatted project report (DOCX & PDF)."),
        ("IEEE Research Paper: ", "IEEE two-column research paper (DOCX & PDF)."),
        ("Presentation: ", "Final Review-4 Viva PPT.")
    ]
    for lead, desc in repo_items:
        add_styled_paragraph(tf10, [(lead, True), (desc, False)], first=False, font_name="Calibri", font_size=15, space_after=5, bullet=True)

    # =========================================================
    # SLIDE 12 (Original Slide 11): Conclusion
    # =========================================================
    s11 = prs.slides[11]
    tf11 = s11.shapes[1].text_frame
    clear_text_frame(tf11)
    conclusions = [
        ("Complete Working Platform: ", "All planned modules (registration, login, academic profile, 7-question assessment, ML prediction, skill roadmap, and dashboard) are 100% implemented and tested."),
        ("Model Performance: ", "The Random Forest classifier trained on 200 balanced samples achieved 85.0% accuracy across 8 technical career roles, along with probability match scores."),
        ("Reliable Architecture: ", "Dual database support (MySQL with automatic SQLite fallback) prevents database connection crashes during live demonstrations."),
        ("Practical Impact: ", "Students receive 5 career-specific skills and a 4-step learning plan instead of just a generic job title."),
        ("Future Enhancements: ", "Expanding the dataset with real student feedback, testing gradient boosting models (XGBoost), and adding resume parsing support.")
    ]
    for idx, (lead, desc) in enumerate(conclusions):
        add_styled_paragraph(
            tf11, [(lead, True), (desc, False)],
            first=(idx == 0), font_name="Calibri", font_size=18, space_after=12, bullet=True
        )

    # =========================================================
    # SLIDE 13 & 14 (Original Slide 12): References (APA format)
    # =========================================================
    s12 = prs.slides[12]
    tf12 = s12.shapes[1].text_frame
    clear_text_frame(tf12)
    refs_page1 = [
        "1. Siswipraptini, P. C., Warnars, H. L. H. S., Ramadhan, A., & Budiharto, W. (2024). Personalized career-path recommendation model for information technology students in Indonesia. IEEE Access, 12, 49092–49105. https://doi.org/10.1109/ACCESS.2024.3381032",
        "2. Gamified Career Recommendation System Using Machine Learning. (2026). In 2026 International Conference on Innovations in Communication, Geoscience and Robotics (ICICGR). IEEE. https://doi.org/10.1109/ICICGR68236.2026.11600290",
        "3. Sree Vastha, T. V., Raja Subramanian, R., Thisyanth, P., Venu Babu, T., & Srikanth, P. (2026). CareerAstra: An AI-powered hybrid recommendation system for career guidance of Indian students. In Proceedings of ISSF 2026 (pp. 1078–1089).",
        "4. Xu, X., & Gao, H. (2026). A knowledge graph-integrated recommendation method for college student career planning. Discover Artificial Intelligence, 6, Article 406.",
        "5. Faruque, S. H., Khushbu, S. A., & Akter, S. (2024). Unlocking futures: A natural language driven career prediction system for computer science and software engineering students. arXiv preprint arXiv:2405.18139."
    ]
    for idx, ref_txt in enumerate(refs_page1):
        add_styled_paragraph(tf12, [(ref_txt, False)], first=(idx == 0), font_name="Calibri", font_size=15, space_after=11, bullet=False, hanging=True)

    # Continuation slide for remaining references
    s12_extra = prs.slides.add_slide(s12.slide_layout)
    s12_extra.shapes.title.text = "References (Continued)"
    for r in s12_extra.shapes.title.text_frame.paragraphs[0].runs:
        r.font.name = "Cambria"
    tf12_ex = None
    for sh in s12_extra.placeholders:
        if sh.placeholder_format.idx == 1:
            tf12_ex = sh.text_frame
            break
    clear_text_frame(tf12_ex)
    refs_page2 = [
        "6. Qamhieh, M., Sammaneh, H., & Demaidi, M. N. (2020). PCRS: Personalized career-path recommender system for engineering students. IEEE Access, 8, 214039–214049. https://doi.org/10.1109/ACCESS.2020.3040338",
        "7. Saeed, T., Sufian, M., Ali, M., & Rehman, A. U. (2021). Convolutional neural network based career recommender system for Pakistani engineering students. In 2021 International Conference on Innovative Computing (ICIC). IEEE. https://doi.org/10.1109/ICIC53490.2021.9715788",
        "8. Aithal, S. K., Santhosh, S., Shenoy, A. M., & Kumar, S. S. (2023). Machine learning based ideal job role fit and career recommendation system. In 2023 7th International Conference on Computing Methodologies and Communication (ICCMC) (pp. 64–67). IEEE.",
        "9. Devi, P. D., Sivasankari, S., & Hemavathi, A. (2024). AI-enhanced career guidance and aptitude testing for higher education. In 2024 International Conference on System, Computation, Automation and Networking (ICSCAN) (pp. 1–5). IEEE.",
        "10. El-Khalili, N., Dardese, K. S., Alotaibi, N. T., Mubaydeen, Y., & Tahboub, I. (2025). AI-powered career guidance system. In 2025 1st International Conference on Computational Intelligence Approaches and Applications (ICCIAA). IEEE."
    ]
    for idx, ref_txt in enumerate(refs_page2):
        add_styled_paragraph(tf12_ex, [(ref_txt, False)], first=(idx == 0), font_name="Calibri", font_size=15, space_after=11, bullet=False, hanging=True)

    # Move s12_extra right before the final Thank You slide (which is currently at index len-2)
    move_slide(prs, len(prs.slides) - 1, len(prs.slides) - 2)

    # Save outputs
    prs.save(OUT_WORKSPACE)
    if OUT_DOWNLOADS != OUT_WORKSPACE:
        prs.save(OUT_DOWNLOADS)
    print(f"Saved Final Review PPT with {len(prs.slides)} slides to:\n  {OUT_WORKSPACE}\n  {OUT_DOWNLOADS}")


if __name__ == "__main__":
    main()
