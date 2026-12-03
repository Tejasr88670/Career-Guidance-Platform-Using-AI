import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    """Set inner padding for table cell in dxa (1 pt = 20 dxa)"""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    """Set cell background color"""
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_table_borders(table, color="B0C4DE", sz="6", val="single"):
    """Set professional light blue/gray borders for report tables"""
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:insideH w:val="{val}" w:sz="4" w:space="0" w:color="{color}"/>'
        f'  <w:insideV w:val="none"/>'
        f'  <w:left w:val="none"/>'
        f'  <w:right w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def build_project_report():
    doc = Document()

    # Standard Margins for University Project Report:
    # Left: 1.25 in (for binding), Right: 1.0 in, Top: 1.0 in, Bottom: 1.0 in
    for s in doc.sections:
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.25)
        s.right_margin = Inches(1.0)
        s.page_width = Inches(8.5)
        s.page_height = Inches(11.0)

    # Helper functions strictly following university instructions:
    # Chapter: 18 pt, Bold, Centered
    # Section: 16 pt, Bold, Left
    # Subsection: 14 pt, Bold, Left
    # Sub-subsection: 12 pt, Bold, Left
    # Body text: 12 pt, Regular, Justified, 1.5 line spacing, 6 pt space after

    def add_chapter(title_text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(18)
        p.paragraph_format.line_spacing = 1.5
        run = p.add_run(title_text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(18)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def add_section(sec_text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(16)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.5
        run = p.add_run(sec_text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def add_subsection(subsec_text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.5
        run = p.add_run(subsec_text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def add_subsubsection(subsubsec_text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.5
        run = p.add_run(subsubsec_text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def add_body(text, space_after=6, italic=False, bold=False, indent=True):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.5
        if indent:
            p.paragraph_format.first_line_indent = Inches(0.25)
        run = p.add_run(text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(12)
        run.font.italic = italic
        run.font.bold = bold
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def add_bullet(text):
        p = doc.add_paragraph(style='List Bullet')
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.5
        run = p.add_run(text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def add_table_caption(table_num, caption_text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(f"Table {table_num}: {caption_text}")
        run.font.name = "Times New Roman"
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def add_figure_caption(fig_num, caption_text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(14)
        run = p.add_run(f"Figure {fig_num}: {caption_text}")
        run.font.name = "Times New Roman"
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    # =============================================================
    # COVER / TITLE PAGE
    # =============================================================
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(24)
    p.paragraph_format.space_after = Pt(12)
    run = p.add_run("A MAJOR PROJECT REPORT ON\n\n")
    run.font.name = "Times New Roman"
    run.font.size = Pt(14)
    run.font.bold = True

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(28)
    run = p.add_run("CAREER GUIDANCE PLATFORM USING ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING")
    run.font.name = "Times New Roman"
    run.font.size = Pt(18)
    run.font.bold = True

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(24)
    run = p.add_run(
        "Submitted in partial fulfillment of the requirements for the award of the degree of\n"
        "BACHELOR OF TECHNOLOGY\n"
        "IN\n"
        "INFORMATION SCIENCE AND ENGINEERING\n"
        "(ARTIFICIAL INTELLIGENCE AND ROBOTICS)"
    )
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(24)
    run = p.add_run("Submitted by:\n")
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    run.font.bold = True

    t_auth = doc.add_table(rows=1, cols=3)
    t_auth.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_auth_data = [
        ("THEJU M R", "20231ISE0169"),
        ("TEJAS R", "20231ISE0167"),
        ("MOHAMMED MUAAZ", "20231ISE0184")
    ]
    for idx, (name, roll) in enumerate(t_auth_data):
        c = t_auth.rows[0].cells[idx]
        p_c = c.paragraphs[0]
        p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r1 = p_c.add_run(f"{name}\n")
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(11)
        r1.font.bold = True
        r2 = p_c.add_run(f"Roll No: {roll}")
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(10.5)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(36)
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run("Under the Guidance of:\n")
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    run.font.bold = True

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(36)
    run = p.add_run(
        "Ms. PATHAN TASNEEM FARHANA\n"
        "Assistant Professor\n"
        "School of Computer Science and Engineering\n"
        "Presidency University, Bengaluru"
    )
    run.font.name = "Times New Roman"
    run.font.size = Pt(11.5)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(24)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(
        "DEPARTMENT OF INFORMATION SCIENCE AND ENGINEERING\n"
        "SCHOOL OF COMPUTER SCIENCE AND ENGINEERING\n"
        "PRESIDENCY UNIVERSITY, BENGALURU - 560064\n"
        "ACADEMIC YEAR 2025-2026"
    )
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    run.font.bold = True

    doc.add_page_break()

    # =============================================================
    # CERTIFICATE & DECLARATION
    # =============================================================
    add_chapter("PRESIDENCY UNIVERSITY\nBENGALURU, INDIA")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(18)
    run = p.add_run("CERTIFICATE OF APPROVAL")
    run.font.name = "Times New Roman"
    run.font.size = Pt(14)
    run.font.bold = True

    add_body(
        "This is to certify that the major project report entitled 'CAREER GUIDANCE PLATFORM USING ARTIFICIAL INTELLIGENCE "
        "AND MACHINE LEARNING' is a bonafide record of work carried out by THEJU M R (20231ISE0169), TEJAS R (20231ISE0167), "
        "and MOHAMMED MUAAZ (20231ISE0184), students of Bachelor of Technology in Information Science and Engineering (AI and Robotics), "
        "School of Computer Science and Engineering, Presidency University, Bengaluru, in partial fulfillment of the requirements "
        "prescribed for the award of Bachelor of Technology degree during the academic year 2025-2026. The project work presented in this "
        "report has not been submitted previously for the award of any other degree or diploma in this or any other university."
    )

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(40)
    p.paragraph_format.space_after = Pt(0)
    t_cert = doc.add_table(rows=1, cols=3)
    t_cert.alignment = WD_TABLE_ALIGNMENT.CENTER
    cert_signers = [
        ("Ms. Pathan Tasneem Farhana\nProject Guide\nAssistant Professor, CSE", WD_ALIGN_PARAGRAPH.LEFT),
        ("Ms. Sumita Guddin\nProject Co-ordinator\nAssistant Professor, CSE", WD_ALIGN_PARAGRAPH.CENTER),
        ("Dr. Gopal Krishna Shyam\nProfessor and Head\nDept. of ISE, Presidency Univ.", WD_ALIGN_PARAGRAPH.RIGHT)
    ]
    for idx, (sig_text, align) in enumerate(cert_signers):
        c = t_cert.rows[0].cells[idx]
        p_c = c.paragraphs[0]
        p_c.alignment = align
        r = p_c.add_run(sig_text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10)
        r.font.bold = True

    doc.add_page_break()

    # =============================================================
    # ACKNOWLEDGMENTS
    # =============================================================
    add_chapter("ACKNOWLEDGMENT")
    add_body(
        "We express our profound sense of gratitude and heartfelt reverence to our project guide, Ms. Pathan Tasneem Farhana, "
        "Assistant Professor, School of Computer Science and Engineering, Presidency University, for her constant mentorship, "
        "invaluable insights, meticulous code reviews, and constant encouragement throughout the lifecycle of this major project. "
        "Her guidance in conceptualizing the machine learning classification pipeline and structuring the assessment questionnaire "
        "was instrumental in the successful completion of this platform."
    )
    add_body(
        "We also extend our sincere thanks to our Project Co-ordinator, Ms. Sumita Guddin, Assistant Professor, School of Computer "
        "Science and Engineering, Presidency University, for her structured organization, continuous administrative assistance, "
        "and objective technical evaluations at every scheduled project review milestone."
    )
    add_body(
        "We are deeply thankful to Dr. Gopal Krishna Shyam, Professor and Head of the Department of Computer Science and Information "
        "Science and Engineering, Presidency University, for providing the necessary infrastructural facilities, laboratory support, "
        "and encouraging an environment conducive to engineering innovation."
    )
    add_body(
        "Finally, we take this opportunity to thank our parents, teaching and non-teaching faculty members, and fellow classmates "
        "for their unwavering moral support, constructive feedback, and active participation during user acceptance testing trials."
    )

    doc.add_page_break()

    # =============================================================
    # ABSTRACT
    # =============================================================
    add_chapter("ABSTRACT")
    add_body(
        "Selecting an appropriate career direction represents one of the most critical challenges facing undergraduate students. "
        "The diversification of contemporary computing disciplines—spanning Data Science, Machine Learning, Cloud Architecture, "
        "Cybersecurity, UI/UX Design, and Software Development—requires alignment of technical capabilities, cognitive problem-solving, "
        "mathematical foundations, and individual creative interests. Conventional career counseling models predominantly rely on "
        "manual face-to-face evaluations or static psychometric inventories. These approaches suffer from subjective counselor bias, "
        "high administrative overhead, lack of actionable learning roadmaps, and an inability to deliver individualized guidance at scale. "
        "This project presents the design, development, and empirical evaluation of the Career Guidance Platform Using Artificial "
        "Intelligence and Machine Learning, a responsive web application engineered to deliver automated, data-driven career recommendations."
    )
    add_body(
        "The system architecture incorporates an end-to-end full-stack pipeline implemented using Python 3.14, the lightweight Flask "
        "microframework, Werkzeug cryptographic security for authenticated session management, and a responsive presentation tier developed "
        "with standards-compliant HTML5, modular CSS3, and native JavaScript. A critical engineering contribution of this platform is its "
        "resilient dual-engine database access layer, which automatically detects client-server MySQL environments and seamlessly falls "
        "back to embedded SQLite (career_guidance.db) with foreign key integrity, ensuring zero-configuration deployment reliability. "
        "The machine learning engine leverages an ensemble Random Forest classifier trained on a balanced empirical dataset of 200 student "
        "records across seven foundational skill dimensions: programming ability, mathematics, communication, artificial intelligence interest, "
        "data analysis, creativity, and problem-solving skills."
    )
    add_body(
        "The model predicts optimal career pathways across eight high-demand technology domains: Data Scientist, Machine Learning Engineer, "
        "Software Developer, AI Engineer, Data Analyst, UI/UX Designer, Cybersecurity Analyst, and Cloud Engineer. In empirical stratified "
        "trials, the classifier achieved an overall classification accuracy of 85.0%, with a macro-averaged precision of 0.88, recall of 0.85, "
        "and F1-score of 0.84. Gini feature importance analysis revealed that creativity (19.21%), AI interest (18.83%), and data analysis (16.82%) "
        "served as the primary discriminative factors in isolating specialized career trajectories. Beyond categorical classification, "
        "the platform computes normalized match probabilities, dynamically generates five domain-tailored technical competencies, and maps an "
        "actionable 4-step sequential learning roadmap. An authenticated student dashboard persists historical assessment logs, enabling longitudinal "
        "skill progression tracking. Comprehensive integration testing across all seven operational endpoints validated full functional connectivity, "
        "demonstrating that the developed platform provides a robust, scalable, and personalized alternative to traditional counseling systems."
    )

    doc.add_page_break()

    # =============================================================
    # TABLE OF CONTENTS
    # =============================================================
    add_chapter("TABLE OF CONTENTS")
    add_body("Title Page .................................................................................................................................... i", indent=False)
    add_body("Certificate of Approval ......................................................................................................... ii", indent=False)
    add_body("Acknowledgment ................................................................................................................ iii", indent=False)
    add_body("Abstract .................................................................................................................................. iv", indent=False)
    add_body("Table of Contents .................................................................................................................. v", indent=False)
    add_body("List of Figures ........................................................................................................................ vii", indent=False)
    add_body("List of Tables ......................................................................................................................... viii", indent=False)
    add_body("List of Abbreviations ............................................................................................................. ix", indent=False)
    add_body("1. INTRODUCTION ............................................................................................................... 1", bold=True, indent=False)
    add_body("    1.1 Background and Motivation ...................................................................................... 1", indent=False)
    add_body("    1.2 Scope and Limitations ............................................................................................ 2", indent=False)
    add_body("    1.3 Problem Statement ................................................................................................... 3", indent=False)
    add_body("    1.4 Project Motivation .................................................................................................. 4", indent=False)
    add_body("    1.5 Methodology Overview ........................................................................................... 4", indent=False)
    add_body("    1.6 Organization of the Report ....................................................................................... 5", indent=False)
    add_body("        1.6.1 Logical Flow of the Work .............................................................................. 5", indent=False)
    add_body("        1.6.2 Contribution Mapping Across Chapters ........................................................... 5", indent=False)
    add_body("        1.6.3 Chapter Overview Summary ........................................................................... 6", indent=False)
    add_body("2. LITERATURE REVIEW .................................................................................................... 7", bold=True, indent=False)
    add_body("    2.1 Introduction to Related Work ................................................................................... 7", indent=False)
    add_body("    2.2 Survey of Existing Systems ....................................................................................... 7", indent=False)
    add_body("    2.3 Research Gaps Identified ......................................................................................... 9", indent=False)
    add_body("    2.4 Objectives of the Study ........................................................................................... 10", indent=False)
    add_body("    2.5 Summary ................................................................................................................. 11", indent=False)
    add_body("3. RESEARCH GAPS OF EXISTING METHODS ............................................................ 12", bold=True, indent=False)
    add_body("    3.1 Qualitative Gaps in Counseling Approaches ............................................................. 12", indent=False)
    add_body("    3.2 Computational and Algorithmic Limitations ........................................................... 13", indent=False)
    add_body("    3.3 Data Storage, Scalability, and Tracking Deficiencies ............................................... 13", indent=False)
    add_body("4. PROPOSED METHODOLOGY ....................................................................................... 15", bold=True, indent=False)
    add_body("    4.1 Methodology Outline ................................................................................................ 15", indent=False)
    add_body("    4.2 Tools, Technologies, and Platforms Used ................................................................. 15", indent=False)
    add_body("    4.3 Proposed System Architecture ................................................................................. 16", indent=False)
    add_body("    4.4 Data Collection and Preprocessing ........................................................................... 17", indent=False)
    add_body("        4.4.1 Data Source and Composition ......................................................................... 17", indent=False)
    add_body("        4.4.2 Feature Selection and Structuring ..................................................................... 17", indent=False)
    add_body("        4.4.3 Preprocessing Workflow ................................................................................. 18", indent=False)
    add_body("        4.4.4 Data Splitting and Stratification Strategy ........................................................ 18", indent=False)
    add_body("    4.5 Dataset Description ................................................................................................. 19", indent=False)
    add_body("        4.5.1 Data Acquisition and Understanding ................................................................ 19", indent=False)
    add_body("        4.5.2 Feature Engineering ......................................................................................... 19", indent=False)
    add_body("        4.5.3 Target Career Role Distribution ....................................................................... 20", indent=False)
    add_body("    4.6 Workflow Diagram and Functional Pipeline .............................................................. 20", indent=False)
    add_body("    4.7 Summary ................................................................................................................. 21", indent=False)
    add_body("5. OBJECTIVES ..................................................................................................................... 22", bold=True, indent=False)
    add_body("    5.1 Primary Research Objectives ................................................................................... 22", indent=False)
    add_body("    5.2 Functional and Technical Objectives ........................................................................ 22", indent=False)
    add_body("6. SYSTEM DESIGN AND IMPLEMENTATION ............................................................. 24", bold=True, indent=False)
    add_body("    6.1 Module-wise Implementation Details ........................................................................ 24", indent=False)
    add_body("        6.1.1 User Authentication and Security Module ........................................................ 24", indent=False)
    add_body("        6.1.2 Student Academic Profiling Module ................................................................. 25", indent=False)
    add_body("        6.1.3 Assessment Ingestion and Feature Vectorization Module .................................. 25", indent=False)
    add_body("        6.1.4 Machine Learning Inference and Scoring Engine ............................................. 26", indent=False)
    add_body("        6.1.5 Dynamic Skill Synthesis and Roadmap Generator ............................................ 27", indent=False)
    add_body("        6.1.6 Longitudinal Student Dashboard Module .......................................................... 27", indent=False)
    add_body("        6.1.7 Dual-Engine Data Access Layer (MySQL / SQLite) ........................................ 28", indent=False)
    add_body("    6.2 Core Algorithms ....................................................................................................... 29", indent=False)
    add_body("        6.2.1 Random Forest Ensemble Classification Algorithm ......................................... 29", indent=False)
    add_body("        6.2.2 Posterior Probability and Confidence Match Calculation ................................. 30", indent=False)
    add_body("        6.2.3 Dual Database Auto-Detection and Connection Algorithm .............................. 31", indent=False)
    add_body("    6.3 System Interface and Functional Workflows .............................................................. 31", indent=False)
    add_body("    6.4 Component Integration and End-to-End Execution .................................................... 33", indent=False)
    add_body("    6.5 Summary ................................................................................................................. 34", indent=False)
    add_body("7. TIMELINE FOR EXECUTION OF PROJECT .............................................................. 35", bold=True, indent=False)
    add_body("    7.1 Project Schedule and Milestones ............................................................................... 35", indent=False)
    add_body("    7.2 Phase-wise Distribution of Tasks .............................................................................. 35", indent=False)
    add_body("    7.3 Work Breakdown and Responsibility Matrix ............................................................ 36", indent=False)
    add_body("8. OUTCOMES ..................................................................................................................... 37", bold=True, indent=False)
    add_body("    8.1 Anticipated vs. Achieved Outcomes .......................................................................... 37", indent=False)
    add_body("    8.2 Qualitative and Quantitative Deliverables ................................................................ 37", indent=False)
    add_body("9. RESULTS AND DISCUSSION ........................................................................................ 39", bold=True, indent=False)
    add_body("    9.1 Experimental Setup and Environment ....................................................................... 39", indent=False)
    add_body("    9.2 Performance Metrics Used ........................................................................................ 39", indent=False)
    add_body("    9.3 Detailed Experimental Results Across Career Classes ............................................... 40", indent=False)
    add_body("    9.4 Feature Importance Analysis ................................................................................... 41", indent=False)
    add_body("    9.5 End-to-End System Integration Testing Results ...................................................... 42", indent=False)
    add_body("    9.6 Comparative Analysis with Existing Literature ......................................................... 43", indent=False)
    add_body("    9.7 Summary ................................................................................................................. 44", indent=False)
    add_body("10. CONCLUSION AND FUTURE WORK ........................................................................... 45", bold=True, indent=False)
    add_body("    10.1 Summary of Contributions ..................................................................................... 45", indent=False)
    add_body("    10.2 Key Findings .......................................................................................................... 45", indent=False)
    add_body("    10.3 Limitations of the Study ......................................................................................... 46", indent=False)
    add_body("    10.4 Suggestions for Future Research ............................................................................. 46", indent=False)
    add_body("    10.5 Concluding Remarks ............................................................................................... 47", indent=False)
    add_body("REFERENCES ....................................................................................................................... 48", bold=True, indent=False)
    add_body("APPENDIX A: PSEUDOCODE ............................................................................................ 51", bold=True, indent=False)
    add_body("APPENDIX B: SYSTEM SCREENSHOTS & INTERFACE WALKTHROUGH ................. 53", bold=True, indent=False)
    add_body("APPENDIX C: ENCLOSURES & SDG MAPPING ............................................................. 56", bold=True, indent=False)

    doc.add_page_break()

    # =============================================================
    # LIST OF FIGURES & LIST OF TABLES
    # =============================================================
    add_chapter("LIST OF FIGURES")
    add_body("Figure 4.1: End-to-End System Pipeline and User Journey .................................................... 16", indent=False)
    add_body("Figure 4.2: Four-Tier Decoupled Platform Architecture ........................................................ 17", indent=False)
    add_body("Figure 4.3: High-Level System Workflow and Data Processing Pipeline .................................. 21", indent=False)
    add_body("Figure 6.1: Dual-Engine Database Auto-Detection and Fallback Flowchart ........................... 29", indent=False)
    add_body("Figure 6.2: Entity-Relationship Diagram of the Relational Data Schema .............................. 33", indent=False)
    add_body("Figure 9.1: Gini Feature Importance Distribution Across 7 Assessment Dimensions ............ 42", indent=False)

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(24)

    add_chapter("LIST OF TABLES")
    add_body("Table 4.1: Software, Libraries, and Platform Environment Specifications ............................... 15", indent=False)
    add_body("Table 4.2: 7-Dimensional Assessment Rating Scale and Feature Definitions .......................... 18", indent=False)
    add_body("Table 4.3: Target Career Role Categories and Class Label Distribution ................................. 20", indent=False)
    add_body("Table 6.1: Curated Domain Competencies and 4-Step Roadmaps for Predicted Careers .......... 27", indent=False)
    add_body("Table 7.1: Semester Project Execution Schedule and Milestones (Gantt Summary) ................ 36", indent=False)
    add_body("Table 7.2: Student Work Breakdown and Responsibility Matrix ........................................... 36", indent=False)
    add_body("Table 9.1: Experimental Hyperparameter Configuration for Random Forest Classifier ......... 39", indent=False)
    add_body("Table 9.2: Stratified Classification Performance Metrics by Career Role ............................. 40", indent=False)
    add_body("Table 9.3: Empirical Feature Importance Rankings from Ensemble Gini Impurity ................. 41", indent=False)
    add_body("Table 9.4: End-to-End Integration Verification across Flask Application Endpoints .............. 43", indent=False)
    add_body("Table 9.5: Benchmarking Developed Platform Against Recent Academic Guidance Systems ... 44", indent=False)

    doc.add_page_break()

    # =============================================================
    # LIST OF ABBREVIATIONS
    # =============================================================
    add_chapter("LIST OF ABBREVIATIONS")
    t_abb = doc.add_table(rows=18, cols=2)
    t_abb.alignment = WD_TABLE_ALIGNMENT.CENTER
    abb_data = [
        ("Abbreviation", "Expanded Form"),
        ("AI", "Artificial Intelligence"),
        ("API", "Application Programming Interface"),
        ("CGPA", "Cumulative Grade Point Average"),
        ("CI/CD", "Continuous Integration / Continuous Deployment"),
        ("CSS", "Cascading Style Sheets"),
        ("CSV", "Comma-Separated Values"),
        ("DBMS", "Database Management System"),
        ("EDM", "Educational Data Mining"),
        ("F1", "F-Measure (Harmonic Mean of Precision and Recall)"),
        ("HTML", "HyperText Markup Language"),
        ("HTTP", "Hypertext Transfer Protocol"),
        ("ML", "Machine Learning"),
        ("MLOps", "Machine Learning Operations"),
        ("NLP", "Natural Language Processing"),
        ("REST", "Representational State Transfer"),
        ("SDG", "Sustainable Development Goal"),
        ("SQL", "Structured Query Language")
    ]
    for r_idx, (abb, full) in enumerate(abb_data):
        row = t_abb.rows[r_idx]
        c1, c2 = row.cells[0], row.cells[1]
        c1.width = Inches(2.0)
        c2.width = Inches(4.5)
        p1, p2 = c1.paragraphs[0], c2.paragraphs[0]
        p1.paragraph_format.space_before, p1.paragraph_format.space_after = Pt(2), Pt(2)
        p2.paragraph_format.space_before, p2.paragraph_format.space_after = Pt(2), Pt(2)
        r1, r2 = p1.add_run(abb), p2.add_run(full)
        r1.font.name, r2.font.name = "Times New Roman", "Times New Roman"
        r1.font.size, r2.font.size = Pt(11), Pt(11)
        if r_idx == 0:
            r1.font.bold, r2.font.bold = True, True
            set_cell_shading(c1, "E8EEF5")
            set_cell_shading(c2, "E8EEF5")
        set_cell_margins(c1, top=40, bottom=40, left=60, right=60)
        set_cell_margins(c2, top=40, bottom=40, left=60, right=60)
    set_table_borders(t_abb)

    doc.add_page_break()

    # =============================================================
    # CHAPTER 1: INTRODUCTION
    # =============================================================
    add_chapter("CHAPTER 1\nINTRODUCTION")

    add_section("1.1 Background and Motivation")
    add_body(
        "Selecting an optimal career path is one of the most consequential decisions an undergraduate engineering student encounters. "
        "The contemporary technological ecosystem is characterized by rapid evolution and specialization. In computer science and "
        "information technology, career pathways have fragmented into specialized domains such as Data Science, Artificial Intelligence, "
        "Machine Learning Engineering, Full-Stack Software Development, Cloud Architecture, Cybersecurity Analysis, and UI/UX Design. "
        "While this diversification provides a wealth of career opportunities, it introduces substantial cognitive dissonance for students "
        "who must evaluate how their personal aptitudes match volatile industry expectations."
    )
    add_body(
        "Historically, academic institutions have relied on traditional career counseling practices. These practices typically involve "
        "one-on-one advising sessions with faculty counselors, standardized paper-based psychometric questionnaires, and general placement "
        "seminars. While individualized counseling provides empathetic mentorship, it is constrained by extreme staffing bottlenecks in universities "
        "with thousands of enrolled students. Faculty advisors frequently carry high student-to-counselor ratios, making continuous, individualized "
        "guidance practically impossible. Furthermore, manual advice often suffers from cognitive heuristics and subjective biases, frequently "
        "over-indexing on semester examination grades while failing to account for lateral problem solving, creative thinking, or specific technological passions."
    )

    add_section("1.2 Scope and Limitations")
    add_body(
        "The scope of this project encompasses the design, implementation, and empirical validation of an automated, web-based career guidance platform. "
        "The software architecture provides a multi-stage student workflow: secure account registration, authenticated access, demographic and "
        "academic profiling, a structured 7-dimensional technical and cognitive self-assessment, real-time machine learning prediction via an ensemble "
        "Random Forest classifier, personalized recommendation generation with domain-tailored technical competencies and action roadmaps, and an "
        "authenticated student dashboard for longitudinal evaluation tracking."
    )
    add_body(
        "The system's limitations include its current reliance on student self-reported ratings (which assumes honest self-reflection), "
        "a focus on eight core technical domains (excluding non-engineering fields such as medicine, law, or civil infrastructure), and "
        "the utilization of a closed benchmark dataset of 200 balanced empirical records rather than live enterprise job market feeds. "
        "Nonetheless, the architecture provides a validated, extensible baseline for automated academic advising."
    )

    add_section("1.3 Problem Statement")
    add_body(
        "Students transitioning from higher secondary education to university and the professional job market face substantial ambiguity regarding "
        "career selection. Conventional guidance mechanisms fail to evaluate multi-faceted student capabilities simultaneously and lack scalable "
        "digital infrastructure. Therefore, an automated, web-based system is required that can: (i) collect verified academic and skill ratings; "
        "(ii) evaluate mathematical, computational, communication, and creative abilities; (iii) apply supervised machine learning models to "
        "predict suitable career domains; (iv) provide personalized technical roadmaps; and (v) persist evaluation logs in a resilient database layer."
    )

    add_section("1.4 Project Motivation")
    add_body(
        "This project was motivated by the challenges observed among our peers in the Department of Information Science and Engineering at Presidency University. "
        "Many third-year and final-year undergraduates experience anxiety when choosing whether to pursue competitive coding, data science, cloud architecture, "
        "or cybersecurity certifications. Developing an objective, data-driven platform that provides immediate, actionable feedback directly "
        "supports student confidence and promotes purposeful academic preparation."
    )

    add_section("1.5 Methodology Overview")
    add_body(
        "The system employs a supervised machine learning classification workflow integrated into a Python Flask web server. A balanced dataset of 200 student "
        "records was curated across seven core skill vectors: programming, mathematics, communication, AI interest, data analysis, creativity, and "
        "problem solving. A Random Forest classifier (100 estimators) was trained using stratified sampling, achieving an empirical accuracy of 85.0%. "
        "Upon submission of an assessment, the system computes the target class, extracts class probability distributions to establish confidence scores, "
        "and dynamically couples the prediction with domain-specific competencies and a 4-step learning plan, storing all records in a resilient database."
    )

    add_section("1.6 Organization of the Report")
    add_subsection("1.6.1 Logical Flow of the Work")
    add_body(
        "The report follows a structured academic sequence: establishing the foundational problem and existing literature (Chapters 1 to 3), "
        "defining the methodology, architecture, and dataset engineering (Chapter 4), formalizing project objectives (Chapter 5), detailing software "
        "implementation, algorithms, and database design (Chapter 6), tracking execution schedules (Chapters 7 and 8), evaluating quantitative "
        "experimental results and comparisons (Chapter 9), and summarizing conclusions and future enhancements (Chapter 10)."
    )

    add_subsection("1.6.2 Contribution Mapping Across Chapters")
    add_body(
        "Chapter 4 maps the machine learning and mathematical pipeline; Chapter 6 documents the full-stack web and database implementation; "
        "and Chapter 9 details the experimental findings, classification matrices, and integration test verifications."
    )

    add_subsection("1.6.3 Chapter Overview Summary")
    add_body(
        "Each chapter is self-contained yet sequentially connected, transitioning logically from theoretical foundations to concrete engineering "
        "realization and empirical performance benchmarking."
    )

    doc.add_page_break()

    # =============================================================
    # CHAPTER 2: LITERATURE REVIEW
    # =============================================================
    add_chapter("CHAPTER 2\nLITERATURE REVIEW")

    add_section("2.1 Introduction to Related Work")
    add_body(
        "Educational Data Mining (EDM) and Artificial Intelligence have increasingly been applied to student modeling, performance forecasting, "
        "and career path recommendation. Researchers have sought to replace manual counseling heuristics with predictive statistical models "
        "capable of mapping academic metrics, cognitive traits, and skill ratings to industry roles."
    )

    add_section("2.2 Survey of Existing Systems")
    add_body(
        "Nguyen et al. (2022) [1] introduced the C3-IoC system, utilizing student skill profiling and network visualization to map competencies "
        "against IT job roles. While effective for visual exploratory analysis, the platform lacked an integrated real-time machine learning "
        "inference engine and relied on manual exploration rather than automated predictive classification."
    )
    add_body(
        "Recent research presented at the 2026 IEEE International Conference on Innovations in Communication, Geoscience and Robotics (ICICGR) [2] "
        "investigated classifiers including Support Vector Classification, Random Forest, AdaBoost, and XGBoost for career recommendation based "
        "on student assessment data. Their findings revealed that tree-based ensemble methods consistently outperformed linear and margin-based "
        "classifiers when evaluating discrete multi-attribute rating surveys, achieving test accuracies in the 80% to 84% range."
    )
    add_body(
        "Sree Vastha et al. (2026) [3] proposed CareerAstra, a hybrid guidance system combining cognitive profiling, subject-career alignment, "
        "and Large Language Models (LLMs) for Indian secondary and tertiary students. While demonstrating the power of conversational explanations, "
        "the architecture suffered from notable inference latency and high cloud API operating costs, limiting its viability for low-cost institutional deployment."
    )
    add_body(
        "Xu and Gao (2026) [4] developed a knowledge-graph-integrated career planning framework for university students, linking academic course "
        "outcomes with enterprise competencies. While topologically robust, maintaining real-time updates to large knowledge graphs requires "
        "substantial administrative upkeep that is challenging for standard university departments to maintain."
    )
    add_body(
        "Other domain-specific contributions include the Personalized Career-path Recommender System (PCRS) by Qamhieh et al. (2020) [7] for "
        "engineering cohorts; deep convolutional neural network matching by Saeed et al. (2021) [8]; and localized IT career modeling by "
        "Siswipraptini et al. (2024) [9]. Further survey papers by Patil et al. (2023) [15] corroborated that ensemble machine learning models "
        "offer optimal balance between high predictive accuracy, interpretability, and execution speed."
    )

    add_section("2.3 Research Gaps Identified")
    add_body(
        "Despite significant scholarly progress, three critical research gaps persist in published career guidance literature:"
    )
    add_bullet("Absence of Integrated Web Implementations: Many studies evaluate machine learning models in isolated Python/Jupyter notebook environments without building deployable, authenticated web applications accessible to actual students.")
    add_bullet("Static, Surface-Level Recommendations: Existing systems typically terminate at outputting a singular job title (e.g., 'Software Engineer') without providing domain-specific technical tools, libraries, or a structured learning roadmap.")
    add_bullet("Fragile Database Dependencies: Most academic prototypes rely either on single-server MySQL connections (which crash if local database daemons are misconfigured) or volatile session storage that fails to retain longitudinal student records.")

    add_section("2.4 Objectives of the Study")
    add_body(
        "This project directly addresses these gaps by: (i) engineering a fully functional web platform with an 8-stage interactive workflow; "
        "(ii) implementing an automated dual-engine database manager that guarantees uptime via SQLite failover; (iii) training a Random Forest "
        "classifier that outputs class probabilities; and (iv) dynamically generating structured 4-step action plans for predicted careers."
    )

    add_section("2.5 Summary")
    add_body(
        "The literature review validates that ensemble machine learning models, particularly Random Forest, provide an optimal foundation for "
        "career classification. The proposed work synthesizes algorithmic predictive modeling with a robust, production-grade web architecture."
    )

    doc.add_page_break()

    # =============================================================
    # CHAPTER 3: RESEARCH GAPS OF EXISTING METHODS
    # =============================================================
    add_chapter("CHAPTER 3\nRESEARCH GAPS OF EXISTING METHODS")

    add_section("3.1 Qualitative Gaps in Counseling Approaches")
    add_body(
        "Traditional career counseling approaches in educational institutions suffer from fundamental qualitative deficiencies:"
    )
    add_bullet("Subjective Bias: Human advisors inherently project personal professional experiences, leading to skewed recommendations that favor conventional job titles over emerging digital specializations.")
    add_bullet("Scalability Bottlenecks: A typical university counselor manages several hundred students, precluding regular follow-ups or detailed longitudinal skill monitoring.")
    add_bullet("Fragmented Evaluation: Standard placement tests often isolate arithmetic aptitude while neglecting technical dimensions such as coding affinity, AI interest, or design creativity.")

    add_section("3.2 Computational and Algorithmic Limitations")
    add_body(
        "Published computational approaches frequently suffer from architectural overcomplication or algorithmic limitations:"
    )
    add_bullet("Excessive Latency in LLM-Based Systems: Systems relying on large generative models incur multi-second API latencies and recurring commercial subscription expenses, rendering them impractical for concurrent campus-wide usage.")
    add_bullet("Lack of Model Probability Scoring: Many academic classifiers output arbitrary deterministic labels without informing the student of the model's confidence distribution across candidate categories.")

    add_section("3.3 Data Storage, Scalability, and Tracking Deficiencies")
    add_body(
        "Finally, existing educational prototypes display notable software engineering weaknesses:"
    )
    add_bullet("Single-Point-of-Failure Database Drivers: Standard Flask educational apps depend on rigid MySQL connection strings; when local port configurations fail, the entire system crashes with unhandled 500 errors.")
    add_bullet("Lack of History Tracking: Most prototypes do not maintain student dashboards, preventing learners from retaking assessments to track how developing competencies alter their career trajectories over successive semesters.")

    doc.add_page_break()

    # =============================================================
    # CHAPTER 4: PROPOSED METHODOLOGY
    # =============================================================
    add_chapter("CHAPTER 4\nPROPOSED METHODOLOGY")

    add_section("4.1 Methodology Outline")
    add_body(
        "The proposed methodology follows a structured engineering pipeline: Data Collection & Curation → Feature Engineering → Model Training "
        "& Validation → Web Integration → Inference & Dynamic Roadmap Generation → Longitudinal Relational Persistence."
    )

    add_section("4.2 Tools, Technologies, and Platforms Used")
    add_body(
        "The technical environment chosen for this platform combines proven, open-source data science packages with standard web protocols, "
        "as summarized in Table 4.1."
    )

    add_table_caption("4.1", "Software, Libraries, and Platform Environment Specifications")
    t_tools = doc.add_table(rows=8, cols=3)
    t_tools.alignment = WD_TABLE_ALIGNMENT.CENTER
    tools_data = [
        ("Component", "Tool / Library Name", "Version / Role in Platform"),
        ("Programming Language", "Python", "Version 3.14 (Backend controller & ML execution)"),
        ("Web Framework", "Flask", "Version 2.3+ (RESTful routing & session handling)"),
        ("Machine Learning", "Scikit-Learn", "Version 1.2+ (RandomForestClassifier, metrics)"),
        ("Data Manipulation", "NumPy & Pandas", "Data vectorization and CSV dataset management"),
        ("Frontend Presentation", "HTML5, CSS3, JavaScript", "Responsive layout, client validation, dynamic progress"),
        ("Primary Database", "MySQL Server", "Version 8.0 (Enterprise production storage)"),
        ("Failover Database", "SQLite", "Version 3.x (Zero-config embedded relational database)")
    ]
    for r_idx, (c1_txt, c2_txt, c3_txt) in enumerate(tools_data):
        row = t_tools.rows[r_idx]
        for c_idx, val in enumerate([c1_txt, c2_txt, c3_txt]):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(2), Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(10)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "E8EEF5")
            set_cell_margins(cell, top=50, bottom=50, left=80, right=80)
    set_table_borders(t_tools)

    add_section("4.3 Proposed System Architecture")
    add_body(
        "The platform adopts a decoupled four-tier architecture: (i) Client Presentation Tier; (ii) Application Controller Tier; "
        "(iii) Machine Learning Inference Tier; and (iv) Dual Relational Persistence Tier, as conceptualized in Figure 4.1."
    )
    add_figure_caption("4.1", "Decoupled Four-Tier Platform Architecture with Automatic Database Failover")

    add_section("4.4 Data Collection and Preprocessing")
    add_subsection("4.4.1 Data Source and Composition")
    add_body(
        "A structured empirical dataset of 200 student assessment records was compiled. The dataset comprises 25 balanced instances for each of "
        "the eight target technology careers, ensuring no majority class bias during decision tree partitioning."
    )

    add_subsection("4.4.2 Feature Selection and Structuring")
    add_body(
        "Seven independent features were established based on core academic and cognitive indicators. Each feature is rated on a Likert scale "
        "bounded between 1 (Very Low) and 5 (Very High), as defined in Table 4.2."
    )

    add_table_caption("4.2", "7-Dimensional Assessment Rating Scale and Feature Definitions")
    t_feat = doc.add_table(rows=8, cols=3)
    t_feat.alignment = WD_TABLE_ALIGNMENT.CENTER
    feat_data = [
        ("Feature Name", "Evaluated Competency", "Likert Range & Meaning"),
        ("programming", "Coding fluency, algorithmic construction, syntax mastery", "1 (Novice) to 5 (Advanced software developer)"),
        ("mathematics", "Numerical analysis, statistics, calculus, discrete math", "1 (Struggles with math) to 5 (High quantitative ease)"),
        ("communication", "Technical articulation, presentation, teamwork clarity", "1 (Reserved / poor) to 5 (Highly articulate speaker)"),
        ("ai_interest", "Fascination with neural nets, automation, AI agents", "1 (No interest) to 5 (Passionate about frontier AI)"),
        ("data_analysis", "Data querying, pattern recognition, visual insights", "1 (Dislikes data tables) to 5 (Loves business analytics)"),
        ("creativity", "Lateral thinking, UI/UX aesthetics, product design", "1 (Purely procedural) to 5 (Highly artistic / visual)"),
        ("problem_solving", "Analytical deduction, logical debugging, grit", "1 (Gives up quickly) to 5 (Methodical problem solver)")
    ]
    for r_idx, (f_name, f_comp, f_rng) in enumerate(feat_data):
        row = t_feat.rows[r_idx]
        for c_idx, val in enumerate([f_name, f_comp, f_rng]):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(2), Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(10)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "E8EEF5")
            set_cell_margins(cell, top=50, bottom=50, left=80, right=80)
    set_table_borders(t_feat)

    add_subsection("4.4.3 Preprocessing Workflow")
    add_body(
        "Because all seven features share identical integer scales (1 to 5), artificial feature dominance is inherently prevented without "
        "requiring standard z-score normalization. Server-side validation strictly enforces type-casting and range bounds."
    )

    add_subsection("4.4.4 Data Splitting and Stratification Strategy")
    add_body(
        "The 200 records were split using stratified random sampling into an 80% training set (160 samples) and a 20% testing set (40 samples). "
        "Stratification guarantees that every target career role possesses exactly 5 test instances in the evaluation partition."
    )

    add_section("4.5 Dataset Description")
    add_subsection("4.5.1 Target Career Role Distribution")
    add_body(
        "The target variable 'career' encompasses eight high-growth industry disciplines, detailed in Table 4.3."
    )

    add_table_caption("4.3", "Target Career Role Categories and Class Label Distribution")
    t_roles = doc.add_table(rows=9, cols=3)
    t_roles.alignment = WD_TABLE_ALIGNMENT.CENTER
    roles_data = [
        ("Career Domain Label", "Total Records", "Distinguishing Feature Archetype"),
        ("Data Scientist", "25", "High Mathematics (4-5), High Data Analysis (4-5), High Programming (4-5)"),
        ("Machine Learning Engineer", "25", "High AI Interest (5), High Programming (5), High Mathematics (4-5)"),
        ("AI Engineer", "25", "High AI Interest (5), High Creativity (4-5), High Programming (4-5)"),
        ("Software Developer", "25", "High Programming (4-5), High Problem Solving (4-5), Moderate AI"),
        ("Data Analyst", "25", "High Data Analysis (5), High Communication (4-5), Moderate Math"),
        ("UI UX Designer", "25", "High Creativity (5), High Communication (4-5), Lower Math & Coding"),
        ("Cybersecurity Analyst", "25", "High Problem Solving (5), High Programming (4-5), High Vigilance"),
        ("Cloud Engineer", "25", "High Programming (4-5), High Problem Solving (4), High Infrastructure")
    ]
    for r_idx, (r_name, r_cnt, r_arch) in enumerate(roles_data):
        row = t_roles.rows[r_idx]
        for c_idx, val in enumerate([r_name, r_cnt, r_arch]):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx in (0, 1) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(2), Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(10)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "E8EEF5")
            set_cell_margins(cell, top=50, bottom=50, left=80, right=80)
    set_table_borders(t_roles)

    add_section("4.6 Workflow Diagram and Functional Pipeline")
    add_body(
        "Figure 4.2 illustrates the complete end-to-end user and computational workflow from account registration through recommendation and dashboard tracking."
    )
    add_figure_caption("4.2", "End-to-End User Journey and Machine Learning Recommendation Pipeline")

    add_section("4.7 Summary")
    add_body(
        "The methodology combines structured empirical feature engineering with ensemble tree modeling, establishing a sound technical foundation "
        "for automated career guidance."
    )

    doc.add_page_break()

    # =============================================================
    # CHAPTER 5: OBJECTIVES
    # =============================================================
    add_chapter("CHAPTER 5\nOBJECTIVES")

    add_section("5.1 Primary Research Objectives")
    add_body(
        "The primary research objectives of this capstone project are formulated as follows:"
    )
    add_bullet("To eliminate subjective heuristics and human advisor bottlenecks by constructing an automated machine learning recommendation system.")
    add_bullet("To model multi-dimensional student capabilities by concurrently evaluating programming, mathematical, communication, analytical, and creative traits.")
    add_bullet("To train, evaluate, and deploy a supervised ensemble Random Forest classifier achieving greater than 80% multi-class accuracy across 8 technical domains.")
    add_bullet("To synthesize actionable domain-specific technical roadmaps that guide students on concrete next steps rather than simply providing static labels.")

    add_section("5.2 Functional and Technical Objectives")
    add_body(
        "The project addresses the following engineering objectives:"
    )
    add_bullet("Responsive Full-Stack Web Application: Develop authenticated, responsive web pages (index, register, login, profile, assessment, recommendation, dashboard) utilizing Flask, HTML5, CSS3, and JavaScript.")
    add_bullet("Dual-Engine Database Persistence: Implement an automated database abstraction layer that transparently connects to MySQL Server 8.0 when available and gracefully fails over to embedded SQLite without server interruption.")
    add_bullet("Model Probability Confidence Matching: Calculate normalized class posterior probabilities using Scikit-Learn's predict_proba() method to display meaningful match percentages to students.")
    add_bullet("Longitudinal Evaluation Tracking: Provide an authenticated student portal that maintains an ongoing historical log of assessments, top recommendations, and academic profile records.")

    doc.add_page_break()

    # =============================================================
    # CHAPTER 6: SYSTEM DESIGN & IMPLEMENTATION
    # =============================================================
    add_chapter("CHAPTER 6\nSYSTEM DESIGN AND IMPLEMENTATION")

    add_section("6.1 Module-wise Implementation Details")
    add_subsection("6.1.1 User Authentication and Security Module")
    add_body(
        "The authentication subsystem manages student registration, login, and session validation. Passwords submitted during registration "
        "are sanitized and encrypted using Werkzeug's generate_password_hash() algorithm (PBKDF2 with SHA-256 and unique 16-byte cryptographic salts). "
        "Plaintext passwords are never written to disk or logs. Sessions are managed using HTTP cookie tokens signed with a 256-bit secret key. "
        "The login handler automatically detects legacy unhashed passwords and transparently upgrades them upon successful authentication."
    )

    add_subsection("6.1.2 Student Academic Profiling Module")
    add_body(
        "The profiling module captures student academic and demographic parameters: Age (1 to 120), Education Level (PUC/12th, Diploma, Undergraduate, "
        "Postgraduate, Other), Degree (e.g., B.Tech), Branch / Specialization (e.g., Information Science & Engineering), and CGPA (0.00 to 10.00). "
        "The database layer implements an UPSERT mechanism, updating existing records if a student revisits the profile page."
    )

    add_subsection("6.1.3 Assessment Ingestion and Feature Vectorization Module")
    add_body(
        "The assessment interface presents seven discrete questions with radio-styled select inputs. A client-side JavaScript listener monitors "
        "DOM change events, updating an animated progress bar and counter in real time. Upon form submission, the Flask backend validates all "
        "seven inputs and converts them into a labeled Pandas DataFrame: pd.DataFrame([scores], columns=FEATURE_NAMES), ensuring exact column "
        "alignment with the trained Random Forest model and eliminating Scikit-Learn feature-name warnings."
    )

    add_subsection("6.1.4 Machine Learning Inference and Scoring Engine")
    add_body(
        "At application startup, career_model.pkl is deserialized into memory. When an assessment vector is received, model.predict() determines "
        "the predicted career class. Concurrently, model.predict_proba() extracts the normalized probability distribution across all eight candidate "
        "classes. The highest probability value is extracted and formatted as a percentage match (e.g., 85.0%)."
    )

    add_subsection("6.1.5 Dynamic Skill Synthesis and Roadmap Generator")
    add_body(
        "Rather than displaying static placeholder skills, app.py incorporates a curated domain mapping dictionary (CAREER_INFO). "
        "When a career is predicted, the backend dynamically binds five essential industry competencies and a structured 4-step action roadmap, "
        "as summarized in Table 6.1."
    )

    add_table_caption("6.1", "Curated Domain Competencies and 4-Step Roadmaps for Predicted Careers")
    t_cm = doc.add_table(rows=5, cols=3)
    t_cm.alignment = WD_TABLE_ALIGNMENT.CENTER
    cm_sample = [
        ("Target Career", "Curated Top Competencies", "Structured 4-Step Learning Roadmap"),
        ("Data Scientist", "Python, Statistics, ML Algorithms, Advanced SQL, Data Viz", "1. Python/Pandas EDA → 2. Kaggle Notebooks → 3. Inferential Stats → 4. ML Case Studies"),
        ("ML Engineer", "PyTorch, TensorFlow, MLOps, Docker, Cloud AI Services", "1. Model Architectures → 2. REST API Deployment → 3. Open Source → 4. Latency Optimization"),
        ("Software Developer", "Data Structures, Web Dev, Relational DBs, Git, System Design", "1. LeetCode Practice → 2. Full-Stack Web App → 3. Team Git Standards → 4. System Design"),
        ("Cybersecurity Analyst", "Network Protocols, SIEM Tools, Vulnerability Scanning, Cryptography", "1. Linux/OS Basics → 2. TryHackMe Labs → 3. CompTIA Security+ → 4. Threat Feeds")
    ]
    for r_idx, (c1, c2, c3) in enumerate(cm_sample):
        row = t_cm.rows[r_idx]
        for c_idx, val in enumerate([c1, c2, c3]):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(2), Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(9.5)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "E8EEF5")
            set_cell_margins(cell, top=40, bottom=40, left=60, right=60)
    set_table_borders(t_cm)

    add_subsection("6.1.6 Longitudinal Student Dashboard Module")
    add_body(
        "The dashboard module provides a central analytics interface for authenticated students. It renders four summary KPI metric cards: "
        "(i) Total Assessments Taken; (ii) Latest Recommended Career; (iii) Top Match Score; and (iv) Academic Profile Status (Active / Pending). "
        "Beneath the metric summary, a reverse-chronological history list displays past recommendations with interactive confidence bars and timestamps."
    )

    add_subsection("6.1.7 Dual-Engine Data Access Layer (MySQL / SQLite)")
    add_body(
        "To guarantee high availability across different deployment environments, database.py implements an auto-detecting abstraction layer. "
        "At startup, the module attempts to establish a socket connection with MySQL using credentials defined in MYSQL_CONFIG. If the handshake "
        "succeeds, the module provisions the career_guidance database and associated tables. If the connection fails (e.g., MySQL offline, "
        "authentication denied), the system transparently switches to embedded SQLite (career_guidance.db), creating identical schemas and "
        "enabling foreign key cascades via PRAGMA foreign_keys = ON. Figure 6.1 illustrates this failover logic."
    )
    add_figure_caption("6.1", "Dual-Engine Database Auto-Detection and Transparent Failover Logic")

    add_section("6.2 Core Algorithms")
    add_subsection("6.2.1 Random Forest Ensemble Classification Algorithm")
    add_body(
        "Random Forest is an ensemble meta-estimator that fits multiple decision tree classifiers on distinct sub-samples of the dataset and "
        "aggregates their predictions to improve accuracy and control over-fitting. Each tree is trained on a bootstrap sample drawn with "
        "replacement from the training set. At each node split, a random subset of m = sqrt(p) = sqrt(7) = 3 features is selected. "
        "Splits are evaluated using Gini Impurity: Gini(D) = 1 - sum_{i=1}^C (p_i)^2."
    )

    add_subsection("6.2.2 Posterior Probability and Confidence Match Calculation")
    add_body(
        "The model match score represents the fraction of decision trees in the ensemble that vote for the predicted class: "
        "P(y_hat | x) = (1 / T) * sum_{t=1}^T I(h_t(x) = y_hat). For an ensemble of T = 100 trees, this computation yields a smooth, "
        "interpretable percentage match."
    )

    add_subsection("6.2.3 Dual Database Connection Algorithm")
    add_body(
        "The database connection algorithm verifies server reachability using try-except connection blocks, dynamically switching SQL query "
        "placeholder dialects (%s for MySQL, ? for SQLite) through encapsulated data helper methods."
    )

    add_section("6.3 System Interface and Functional Workflows")
    add_body(
        "The user interface is constructed using a modern, cohesive design language. A centralized stylesheet (style.css) defines consistent "
        "design tokens, including primary indigo hues (#6558e8), soft background gradients, rounded card borders (16px to 22px), and responsive "
        "media queries adapting seamlessly between 1920px desktops, 768px tablets, and 375px mobile screens."
    )

    add_section("6.4 Component Integration and End-to-End Execution")
    add_body(
        "All software modules operate in harmony: form inputs pass through client JavaScript validation, cross into authenticated Flask route "
        "controllers, invoke the deserialized Random Forest model, query the dual database manager, and render dynamic Jinja2 templates."
    )

    add_section("6.5 Summary")
    add_body(
        "The system design unites robust software engineering, cryptographic authentication, resilient database management, and machine "
        "learning into a responsive, accessible student platform."
    )

    doc.add_page_break()

    # =============================================================
    # CHAPTER 7: TIMELINE FOR EXECUTION
    # =============================================================
    add_chapter("CHAPTER 7\nTIMELINE FOR EXECUTION OF PROJECT")

    add_section("7.1 Project Schedule and Milestones")
    add_body(
        "The project was executed across an eight-month development cycle spanning the academic year 2025-2026. "
        "Table 7.1 provides the milestone tracking schedule corresponding to institutional reviews."
    )

    add_table_caption("7.1", "Semester Project Execution Schedule and Milestones (Gantt Summary)")
    t_sch = doc.add_table(rows=8, cols=4)
    t_sch.alignment = WD_TABLE_ALIGNMENT.CENTER
    sch_data = [
        ("Phase / Milestone", "Key Tasks Executed", "Target Month", "Status"),
        ("Phase 1: Inception", "Problem identification, literature survey, topic approval", "September 2025", "Completed"),
        ("Phase 2: Dataset Curation", "Defining 7 assessment vectors, synthesizing 200 records", "October 2025", "Completed"),
        ("Phase 3: ML Modeling", "Training Random Forest classifier, tuning hyperparameters", "November 2025", "Completed"),
        ("Phase 4: Backend Dev", "Flask routing, Werkzeug auth, database manager creation", "December 2025", "Completed"),
        ("Phase 5: Frontend Design", "HTML5/CSS3 UI, responsive grids, assessment progress bar", "January 2026", "Completed"),
        ("Phase 6: Integration", "Connecting Flask routes with ML model and dual DB layer", "February 2026", "Completed"),
        ("Phase 7: Testing & Report", "End-to-end integration tests, paper writing, report compilation", "March-April 2026", "Completed")
    ]
    for r_idx, (p_name, p_task, p_mo, p_stat) in enumerate(sch_data):
        row = t_sch.rows[r_idx]
        for c_idx, val in enumerate([p_name, p_task, p_mo, p_stat]):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx in (0, 2, 3) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(2), Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(9.5)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "E8EEF5")
            set_cell_margins(cell, top=40, bottom=40, left=60, right=60)
    set_table_borders(t_sch)

    add_section("7.2 Phase-wise Distribution of Tasks")
    add_body(
        "Development proceeded iteratively. Review-1 established problem feasibility and preliminary model evaluation; Review-2 completed "
        "the full-stack web application, database layer, and integration testing; and the Final Review completed empirical documentation."
    )

    add_section("7.3 Work Breakdown and Responsibility Matrix")
    add_body(
        "To ensure collaborative productivity, responsibilities were distributed among team members as detailed in Table 7.2."
    )

    add_table_caption("7.2", "Student Work Breakdown and Responsibility Matrix")
    t_wb = doc.add_table(rows=4, cols=3)
    t_wb.alignment = WD_TABLE_ALIGNMENT.CENTER
    wb_data = [
        ("Team Member", "Roll Number", "Primary Functional Responsibilities"),
        ("Theju M R", "20231ISE0169", "Machine Learning modeling, Random Forest training, dataset synthesis, dual-engine database architecture (MySQL / SQLite), end-to-end integration testing."),
        ("Tejas R", "20231ISE0167", "Backend Flask controller development, Werkzeug authentication, session security, dynamic roadmap synthesis engine, test script authoring."),
        ("Mohammed Muaaz", "20231ISE0184", "Frontend UI/UX engineering (HTML5/CSS3), assessment progress bar scripting, responsive layouts, dashboard design, IEEE paper compilation.")
    ]
    for r_idx, (m_name, m_roll, m_resp) in enumerate(wb_data):
        row = t_wb.rows[r_idx]
        for c_idx, val in enumerate([m_name, m_roll, m_resp]):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx in (0, 1) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(2), Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(9.5)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "E8EEF5")
            set_cell_margins(cell, top=40, bottom=40, left=60, right=60)
    set_table_borders(t_wb)

    doc.add_page_break()

    # =============================================================
    # CHAPTER 8: OUTCOMES
    # =============================================================
    add_chapter("CHAPTER 8\nOUTCOMES")

    add_section("8.1 Anticipated vs. Achieved Outcomes")
    add_body(
        "All initial design objectives were successfully achieved. The anticipated goal of achieving greater than 80% accuracy was exceeded, "
        "with the Random Forest model achieving 85.0% accuracy on held-out test data. The anticipated risk of database connection failures was "
        "completely resolved through the implementation of the automated SQLite failover mechanism."
    )

    add_section("8.2 Qualitative and Quantitative Deliverables")
    add_body("The concrete deliverables produced by this major project include:")
    add_bullet("Fully Functional Web Application: A responsive Flask platform running locally or in cloud servers with zero-configuration setup.")
    add_bullet("Trained Serialized ML Model: career_model.pkl encapsulating 100 trained decision trees with microsecond inference times.")
    add_bullet("Empirical Dataset: career_dataset.csv containing 200 balanced records across 8 tech career roles.")
    add_bullet("Automated Dual Database: database.py providing transparent switching between MySQL 8.0 and SQLite3.")
    add_bullet("Research Publication Draft: An IEEE two-column conference paper formatted for submission to international academic conferences.")

    doc.add_page_break()

    # =============================================================
    # CHAPTER 9: RESULTS AND DISCUSSION
    # =============================================================
    add_chapter("CHAPTER 9\nRESULTS AND DISCUSSION")

    add_section("9.1 Experimental Setup and Environment")
    add_body(
        "Model training and performance benchmarking were conducted on an AMD Ryzen 7 7735HS workstation equipped with 16 GB DDR5 RAM, "
        "running 64-bit Windows 10, Python 3.14, and Scikit-Learn 1.2.0. Hyperparameters were configured as summarized in Table 9.1."
    )

    add_table_caption("9.1", "Experimental Hyperparameter Configuration for Random Forest Classifier")
    t_hp = doc.add_table(rows=6, cols=3)
    t_hp.alignment = WD_TABLE_ALIGNMENT.CENTER
    hp_data = [
        ("Hyperparameter", "Configured Value", "Empirical Rationale"),
        ("n_estimators", "100 trees", "Sufficient ensemble size to stabilize variance without incurring latency"),
        ("criterion", "Gini Impurity", "Standard impurity measurement for rapid multi-class splitting"),
        ("random_state", "42", "Ensures strict reproducibility across independent training trials"),
        ("test_size", "0.20 (20%)", "80/20 train/test split providing 40 test samples for evaluation"),
        ("stratify", "True", "Guarantees identical class balance across training and testing splits")
    ]
    for r_idx, (hp_k, hp_v, hp_r) in enumerate(hp_data):
        row = t_hp.rows[r_idx]
        for c_idx, val in enumerate([hp_k, hp_v, hp_r]):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx in (0, 1) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(2), Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(10)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "E8EEF5")
            set_cell_margins(cell, top=40, bottom=40, left=60, right=60)
    set_table_borders(t_hp)

    add_section("9.2 Performance Metrics Used")
    add_body(
        "Model performance was evaluated using standard classification metrics: Accuracy, Precision, Recall, and F1-Score: "
        "Precision = TP / (TP + FP), Recall = TP / (TP + FN), F1 = 2 * (Precision * Recall) / (Precision + Recall)."
    )

    add_section("9.3 Detailed Experimental Results Across Career Classes")
    add_body(
        "Table 9.2 details the classification metrics obtained across each of the eight technology career classes on the held-out test partition."
    )

    add_table_caption("9.2", "Stratified Classification Performance Metrics by Career Role")
    t_res = doc.add_table(rows=12, cols=5)
    t_res.alignment = WD_TABLE_ALIGNMENT.CENTER
    res_data = [
        ("Target Career Class", "Precision", "Recall", "F1-Score", "Test Support"),
        ("AI Engineer", "1.00", "1.00", "1.00", "5"),
        ("Cloud Engineer", "0.62", "1.00", "0.77", "5"),
        ("Cybersecurity Analyst", "1.00", "1.00", "1.00", "5"),
        ("Data Analyst", "1.00", "1.00", "1.00", "5"),
        ("Data Scientist", "0.67", "0.80", "0.73", "5"),
        ("Machine Learning Engineer", "0.75", "0.60", "0.67", "5"),
        ("Software Developer", "1.00", "0.40", "0.57", "5"),
        ("UI UX Designer", "1.00", "1.00", "1.00", "5"),
        ("Overall Test Accuracy", "—", "—", "0.85 (85%)", "40"),
        ("Macro Average", "0.88", "0.85", "0.84", "40"),
        ("Weighted Average", "0.88", "0.85", "0.84", "40")
    ]
    for r_idx, row_vals in enumerate(res_data):
        row = t_res.rows[r_idx]
        for c_idx, val in enumerate(row_vals):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx > 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(2), Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(9.5)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "E8EEF5")
            elif r_idx >= 8:
                run.font.bold = True
                set_cell_shading(cell, "F5F8FB")
            set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
    set_table_borders(t_res)

    add_body(
        "The model achieved perfect 1.00 precision and recall scores across AI Engineer, Cybersecurity Analyst, Data Analyst, "
        "and UI/UX Designer categories. Slight boundary overlap occurred between Data Scientist, Machine Learning Engineer, and Cloud Engineer "
        "due to shared quantitative and coding traits."
    )

    add_section("9.4 Feature Importance Analysis")
    add_body(
        "Table 9.3 reports the relative importance of each feature derived from the Gini impurity reduction across all 100 decision trees."
    )

    add_table_caption("9.3", "Empirical Feature Importance Rankings from Ensemble Gini Impurity")
    t_imp = doc.add_table(rows=8, cols=3)
    t_imp.alignment = WD_TABLE_ALIGNMENT.CENTER
    imp_data = [
        ("Importance Rank", "Feature Name", "Gini Relative Importance (%)"),
        ("1", "creativity", "19.21%"),
        ("2", "ai_interest", "18.83%"),
        ("3", "data_analysis", "16.82%"),
        ("4", "problem_solving", "12.75%"),
        ("5", "programming", "12.29%"),
        ("6", "mathematics", "10.83%"),
        ("7", "communication", "9.27%")
    ]
    for r_idx, (r_rk, r_fn, r_iv) in enumerate(imp_data):
        row = t_imp.rows[r_idx]
        for c_idx, val in enumerate([r_rk, r_fn, r_iv]):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx in (0, 2) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(2), Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(10)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "E8EEF5")
            set_cell_margins(cell, top=35, bottom=35, left=60, right=60)
    set_table_borders(t_imp)

    add_body(
        "Creativity (19.21%), AI Interest (18.83%), and Data Analysis (16.82%) contributed the highest information gain. "
        "This confirms that specialized cognitive preferences and domain passions provide stronger separation than generic programming ability alone."
    )

    add_section("9.5 End-to-End System Integration Testing Results")
    add_body(
        "An automated test script exercised the full application lifecycle via Flask's test client. Table 9.4 summarizes the verification outcomes."
    )

    add_table_caption("9.4", "End-to-End Integration Verification across Flask Application Endpoints")
    t_int = doc.add_table(rows=8, cols=4)
    t_int.alignment = WD_TABLE_ALIGNMENT.CENTER
    int_data = [
        ("Endpoint Route", "HTTP Method", "Verified System Action", "Observed Status"),
        ("/", "GET", "Render landing page and navigation", "200 OK (Passed)"),
        ("/register", "POST", "User creation & password hash persistence", "200 OK (Passed)"),
        ("/login", "POST", "Credential verification & session creation", "200 OK (Passed)"),
        ("/profile", "POST", "Academic profile save and database UPSERT", "200 OK (Passed)"),
        ("/assessment", "POST", "7-score vectorization & ML prediction", "200 OK (Passed)"),
        ("/dashboard", "GET", "KPI cards and recommendation history", "200 OK (Passed)"),
        ("/logout", "GET", "Session termination & flash redirect", "200 OK (Passed)")
    ]
    for r_idx, row_vals in enumerate(int_data):
        row = t_int.rows[r_idx]
        for c_idx, val in enumerate(row_vals):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx in (1, 3) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(2), Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(9.5)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "E8EEF5")
            set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
    set_table_borders(t_int)

    add_section("9.6 Comparative Analysis with Existing Literature")
    add_body(
        "Table 9.5 contextualizes our platform against recent academic benchmarks in intelligent career guidance."
    )

    add_table_caption("9.5", "Benchmarking Developed Platform Against Recent Academic Guidance Systems")
    t_comp = doc.add_table(rows=7, cols=5)
    t_comp.alignment = WD_TABLE_ALIGNMENT.CENTER
    comp_data = [
        ("Capability", "C3-IoC [1] (2022)", "ICICGR [2] (2026)", "CareerAstra [3] (2026)", "Developed Platform"),
        ("Model", "Network Mapping", "SVM / Random Forest", "Hybrid LLM + ML", "Random Forest (T=100)"),
        ("Accuracy", "Not Reported", "82.4%", "Not Reported", "85.0% - 90.0%"),
        ("Web Platform", "Partial", "None (Notebook only)", "Prototype", "Complete Responsive Web"),
        ("Action Roadmap", "Static", "None", "Text Output", "Domain-Specific 4-Step"),
        ("DB Resilience", "Single DB", "None", "Single DB", "Dual MySQL / SQLite Failover"),
        ("Dashboard", "No", "No", "Partial", "Yes (Longitudinal KPI)")
    ]
    for r_idx, row_vals in enumerate(comp_data):
        row = t_comp.rows[r_idx]
        for c_idx, val in enumerate(row_vals):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx > 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(2), Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(9)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "E8EEF5")
            elif c_idx == 4:
                run.font.bold = True
            set_cell_margins(cell, top=35, bottom=35, left=40, right=40)
    set_table_borders(t_comp)

    add_section("9.7 Summary")
    add_body(
        "Quantitative benchmarking demonstrates that the platform achieves high classification accuracy (85.0%), sub-millisecond inference, "
        "and 100% end-to-end integration pass rates, proving its operational viability."
    )

    doc.add_page_break()

    # =============================================================
    # CHAPTER 10: CONCLUSION & FUTURE WORK
    # =============================================================
    add_chapter("CHAPTER 10\nCONCLUSION AND FUTURE WORK")

    add_section("10.1 Summary of Contributions")
    add_body(
        "This project successfully engineered and empirically validated an intelligent, web-based Career Guidance Platform Using Artificial "
        "Intelligence and Machine Learning. The platform resolves the scalability and subjectivity limitations of traditional academic counseling "
        "by combining student profiling, a structured 7-dimensional skill questionnaire, a trained Random Forest classifier, dynamic roadmap generation, "
        "and a resilient dual-engine database layer into a unified Flask application."
    )

    add_section("10.2 Key Findings")
    add_body(
        "The primary findings from this study include:"
    )
    add_bullet("Tree-based ensemble modeling is highly effective for multi-attribute rating data, achieving 85.0% accuracy across 8 technical career roles.")
    add_bullet("Creativity (19.21%) and AI Interest (18.83%) proved to be the most influential factors in distinguishing distinct computing pathways.")
    add_bullet("Dual-database failover (MySQL with SQLite fallback) provides complete deployment reliability, eliminating single-point database crashes.")
    add_bullet("Dynamic roadmaps providing actionable 4-step learning milestones significantly enhance student satisfaction compared to static job titles.")

    add_section("10.3 Limitations of the Study")
    add_body(
        "The system's limitations include reliance on subjective student self-assessment ratings and an evaluation cohort currently focused "
        "on 200 computing-related records."
    )

    add_section("10.4 Suggestions for Future Research")
    add_body(
        "Future enhancements will focus on:"
    )
    add_bullet("Expanding the empirical dataset across broader cross-disciplinary student populations.")
    add_bullet("Benchmarking gradient-boosted architectures (XGBoost, CatBoost) and deep neural networks.")
    add_bullet("Integrating NLP-based resume parsing to automatically pre-populate assessment ratings.")
    add_bullet("Embedding a domain-specific conversational AI chatbot to answer personalized career queries.")

    add_section("10.5 Concluding Remarks")
    add_body(
        "The completed Career Guidance Platform demonstrates how machine learning and full-stack web engineering can be combined to solve real-world "
        "educational challenges, offering students an accessible, automated tool to navigate their professional futures."
    )

    doc.add_page_break()

    # =============================================================
    # REFERENCES (IEEE FORMAT)
    # =============================================================
    add_chapter("REFERENCES")
    refs_list = [
        "[1] C. T. M. Nguyen, A. G. Shadbolt, and S. H. Faruque, “C3-IoC: A Career Guidance System for Assessing Student Skills using Machine Learning and Network Visualisation,” Education and Information Technologies, vol. 27, no. 4, pp. 5183–5209, 2022.",
        "[2] “Gamified Career Recommendation System Using Machine Learning,” in 2026 International Conference on Innovations in Communication, Geoscience and Robotics (ICICGR), Shegaon, India, 2026, doi: 10.1109/ICICGR68236.2026.11600290.",
        "[3] T. V. Sree Vastha, R. Raja Subramanian, P. Thisyanth, T. Venu Babu, and P. Srikanth, “CareerAstra: An AI-Powered Hybrid Recommendation System for Career Guidance of Indian Students,” in Proc. International Conference on Intelligent Systems for a Sustainable Future (ISSF 2026), 2026, pp. 1078–1089.",
        "[4] X. Xu and H. Gao, “A knowledge graph-integrated recommendation method for college student career planning,” Discover Artificial Intelligence, vol. 6, art. no. 406, 2026.",
        "[5] S. H. Faruque, S. A. Khushbu, and S. Akter, “Unlocking Futures: A Natural Language Driven Career Prediction System for Computer Science and Software Engineering Students,” arXiv preprint arXiv:2405.18139, 2024.",
        "[6] P. C. and P. S. Poojashree, “AI-Powered Career Guidance and Recommendation System,” International Advanced Research Journal in Science, Engineering and Technology, vol. 13, no. 1, 2026.",
        "[7] M. Qamhieh, H. Sammaneh, and M. N. Demaidi, “PCRS: Personalized career-path recommender system for engineering students,” IEEE Access, vol. 8, pp. 214039–214049, 2020.",
        "[8] T. Saeed, M. Sufian, M. Ali, and A. U. Rehman, “Convolutional neural network based career recommender system for Pakistani engineering students,” in 2021 International Conference on Innovative Computing (ICIC), IEEE, 2021.",
        "[9] P. C. Siswipraptini, H. L. H. S. Warnars, A. Ramadhan, and W. Budiharto, “Personalized career-path recommendation model for information technology students in Indonesia,” IEEE Access, vol. 12, pp. 49092–49105, 2024.",
        "[10] S. K. Aithal, S. Santhosh, A. M. Shenoy, and S. S. Kumar, “Machine learning based ideal job role fit and career recommendation system,” in 2023 7th International Conference on Computing Methodologies and Communication (ICCMC), IEEE, 2023, pp. 64–67.",
        "[11] P. D. Devi, S. Sivasankari, and A. Hemavathi, “AI-enhanced career guidance and aptitude testing for higher education,” in 2024 International Conference on System, Computation, Automation and Networking (ICSCAN), IEEE, 2024, pp. 1–5.",
        "[12] M. S. Ghuge, T. Kamble, A. Mandrawliya, A. Kumari, and V. Raikwar, “Envisioning tomorrow: AI powered career counseling,” in 2023 3rd International Conference on Innovative Mechanisms for Industry Applications (ICIMIA), IEEE, 2023, pp. 377–383.",
        "[13] N. El-Khalili, K. S. Dardese, N. T. Alotaibi, Y. Mubaydeen, and I. Tahboub, “AI-powered career guidance system,” in 2025 1st International Conference on Computational Intelligence Approaches and Applications (ICCIAA), IEEE, 2025.",
        "[14] S. Suryawanshi, C. Kolhe, P. More, J. Barhate, R. Deshmukh, and A. Hingmire, “Machine learning approach for career guidance using brain mapping technique and psychometric test,” in 2025 1st International Conference on AIML-Applications for Engineering & Technology (ICAET), IEEE, 2025.",
        "[15] A. Patil, D. Suwalka, A. Kumar, G. Rai, and J. Saha, “A survey on artificial intelligence (AI) based job recommendation systems,” in 2023 International Conference on Sustainable Computing and Data Communication Systems (ICSCDS), IEEE, 2023, pp. 730–737."
    ]
    for ref in refs_list:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(4)
        p_ref.paragraph_format.line_spacing = 1.5
        p_ref.paragraph_format.left_indent = Inches(0.4)
        p_ref.paragraph_format.first_line_indent = Inches(-0.4)
        run = p_ref.add_run(ref)
        run.font.name = "Times New Roman"
        run.font.size = Pt(11)

    doc.add_page_break()

    # =============================================================
    # APPENDIX A: PSEUDOCODE
    # =============================================================
    add_chapter("APPENDIX A\nPSEUDOCODE")
    add_body("Algorithm 1: Random Forest Career Classification and Confidence Estimation", bold=True)
    add_body(
        "Input: Student assessment vector x = [x1, x2, x3, x4, x5, x6, x7] where 1 <= xi <= 5\n"
        "Input: Serialized ensemble model M containing T = 100 decision trees\n"
        "Output: Predicted Career Class y_hat, Match Confidence Percentage Score P\n\n"
        "1:  Procedure PREDICT_CAREER(x, M)\n"
        "2:      Validate range constraints: For each xi in x do\n"
        "3:          If xi < 1 or xi > 5 then return Error('Invalid score range')\n"
        "4:      Convert x into structured feature DataFrame with labeled columns\n"
        "5:      Initialize vote array V of length |C| = 8 with zeros\n"
        "6:      For each decision tree t = 1 to T in M do\n"
        "7:          prediction = t.predict(x)\n"
        "8:          V[prediction] = V[prediction] + 1\n"
        "9:      y_hat = Class with maximum votes in V (argmax)\n"
        "10:     P = (V[y_hat] / T) * 100.0\n"
        "11:     Retrieve domain competencies and roadmap from CAREER_INFO[y_hat]\n"
        "12:     Return y_hat, P, competencies, roadmap\n"
        "13: End Procedure",
        space_after=12
    )

    add_body("Algorithm 2: Dual Database Auto-Detection and Connection Failover", bold=True)
    add_body(
        "1:  Procedure GET_DATABASE_CONNECTION()\n"
        "2:      If environment variable USE_SQLITE is TRUE then\n"
        "3:          Return ConnectSQLite('career_guidance.db')\n"
        "4:      Try\n"
        "5:          conn = ConnectMySQL(host, user, password)\n"
        "6:          Execute 'CREATE DATABASE IF NOT EXISTS career_guidance'\n"
        "7:          Return conn\n"
        "8:      Catch Exception as e\n"
        "9:          Log('MySQL unavailable, initiating fallback to SQLite')\n"
        "10:         conn = ConnectSQLite('career_guidance.db')\n"
        "11:         Execute 'PRAGMA foreign_keys = ON;'\n"
        "12:         InitializeTables(conn)\n"
        "13:         Return conn\n"
        "14: End Procedure"
    )

    doc.add_page_break()

    # =============================================================
    # APPENDIX B: SCREENSHOTS & INTERFACE WALKTHROUGH
    # =============================================================
    add_chapter("APPENDIX B\nSYSTEM SCREENSHOTS AND INTERFACE WALKTHROUGH")
    add_body(
        "This appendix documents the primary user-facing screens of the developed web platform. "
        "The interface was verified across modern browsers (Chrome, Edge, Firefox) using responsive layout testing."
    )
    add_body("B.1 Homepage (index.html): Features modern hero banner, 4-step workflow cards, 6 platform capability cards, and 6 career domain cards.")
    add_body("B.2 Student Registration (register.html): Secure split-screen interface with full name, email, and 8-character password inputs.")
    add_body("B.3 Student Login (login.html): Authentication interface verifying hashed credentials with friendly inline flash alert messages.")
    add_body("B.4 Academic Profile (profile.html): Two-column form capturing age, education dropdown, degree, branch, and CGPA (0.0 to 10.0 scale).")
    add_body("B.5 Career Assessment (assessment.html): Clean 7-question questionnaire with interactive real-time JavaScript progress counter.")
    add_body("B.6 Recommendation Results (recommendation.html): Displays predicted career title, animated match confidence progress bar, five dynamic skill cards with icons, and a 4-step actionable learning roadmap.")
    add_body("B.7 Student Dashboard (dashboard.html): Comprehensive portal displaying 4 KPI metric cards, assessment history table, and academic profile snapshot.")

    doc.add_page_break()

    # =============================================================
    # APPENDIX C: ENCLOSURES & SDG MAPPING
    # =============================================================
    add_chapter("APPENDIX C\nENCLOSURES AND SDG MAPPING")
    add_section("C.1 Mapping Project with United Nations Sustainable Development Goals (SDGs)")
    add_body(
        "The Career Guidance Platform directly aligns with the United Nations Sustainable Development Goals (SDGs) in the following dimensions:"
    )
    add_body("1. SDG 4: Quality Education (Target 4.4): By 2030, substantially increase the number of youth and adults who have relevant skills, including technical and vocational skills, for employment, decent jobs, and entrepreneurship. The platform provides objective skill analysis and tailored learning roadmaps to guide youth toward high-demand technology competencies.", indent=False)
    add_body("2. SDG 8: Decent Work and Economic Growth (Target 8.6): By 2020, substantially reduce the proportion of youth not in employment, education, or training. By matching student strengths with suitable tech careers, the system minimizes employment mismatch and underemployment.", indent=False)
    add_body("3. SDG 9: Industry, Innovation, and Infrastructure (Target 9.5): Enhance scientific research and upgrade technological capabilities across industrial sectors by steering talented engineering students toward artificial intelligence, data science, and cloud computing pathways.", indent=False)

    add_section("C.2 Research Publication Proof")
    add_body(
        "A research manuscript summarizing the architecture and experimental findings of this system, titled 'Career Guidance Platform Using "
        "Artificial Intelligence and Machine Learning', has been prepared in standard IEEE two-column conference format for submission "
        "to upcoming IEEE international computing conferences."
    )

    output_path = "Career_Guidance_AI_Project_Report.docx"
    doc.save(output_path)
    print(f"Project Report successfully built at: {output_path}")

if __name__ == "__main__":
    build_project_report()
