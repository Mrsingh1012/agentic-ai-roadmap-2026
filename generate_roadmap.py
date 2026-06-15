
# -*- coding: utf-8 -*-
"""
90-Day Agentic AI Fresher Job Roadmap 2026
Professional PDF Generator
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import (
    HexColor, white, black, Color
)
from reportlab.lib.units import inch, cm
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, KeepTogether
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib import colors
import datetime

# ── Color palette ──────────────────────────────────────────────────────────
DEEP_NAVY   = HexColor('#0A0E27')
ELECTRIC    = HexColor('#6C63FF')
CYAN_BRIGHT = HexColor('#00D4FF')
GOLD        = HexColor('#FFD700')
EMERALD     = HexColor('#00C896')
CORAL       = HexColor('#FF6B6B')
LAVENDER    = HexColor('#E8E6FF')
MINT        = HexColor('#E6FFF8')
CREAM       = HexColor('#FFFDE7')
LIGHT_GRAY  = HexColor('#F5F5F5')
DARK_GRAY   = HexColor('#37474F')
MID_GRAY    = HexColor('#78909C')
ORANGE      = HexColor('#FF8C00')
STEEL       = HexColor('#455A64')
SOFT_BLUE   = HexColor('#E3F2FD')
PURPLE_DARK = HexColor('#4A148C')

PAGE_W, PAGE_H = A4

# ── Helper: styles ──────────────────────────────────────────────────────────
def make_styles():
    base = getSampleStyleSheet()

    def s(name, **kw):
        return ParagraphStyle(name, **kw)

    cover_title = s('CoverTitle',
        fontName='Helvetica-Bold', fontSize=28, textColor=white,
        spaceAfter=8, alignment=TA_CENTER, leading=34)

    cover_sub = s('CoverSub',
        fontName='Helvetica', fontSize=14, textColor=CYAN_BRIGHT,
        spaceAfter=6, alignment=TA_CENTER, leading=20)

    cover_tag = s('CoverTag',
        fontName='Helvetica-Oblique', fontSize=11, textColor=GOLD,
        spaceAfter=4, alignment=TA_CENTER, leading=16)

    h1 = s('H1',
        fontName='Helvetica-Bold', fontSize=22, textColor=ELECTRIC,
        spaceBefore=18, spaceAfter=10, leading=28,
        borderPad=4)

    h2 = s('H2',
        fontName='Helvetica-Bold', fontSize=16, textColor=DEEP_NAVY,
        spaceBefore=14, spaceAfter=7, leading=22)

    h3 = s('H3',
        fontName='Helvetica-Bold', fontSize=13, textColor=STEEL,
        spaceBefore=10, spaceAfter=5, leading=18)

    h4 = s('H4',
        fontName='Helvetica-Bold', fontSize=11, textColor=ELECTRIC,
        spaceBefore=8, spaceAfter=4, leading=15)

    body = s('Body',
        fontName='Helvetica', fontSize=10, textColor=DARK_GRAY,
        spaceAfter=6, leading=15, alignment=TA_JUSTIFY)

    body_sm = s('BodySm',
        fontName='Helvetica', fontSize=9, textColor=DARK_GRAY,
        spaceAfter=4, leading=13)

    bullet = s('Bullet',
        fontName='Helvetica', fontSize=10, textColor=DARK_GRAY,
        spaceAfter=4, leading=14, leftIndent=16,
        bulletIndent=6)

    bullet_sm = s('BulletSm',
        fontName='Helvetica', fontSize=9, textColor=DARK_GRAY,
        spaceAfter=3, leading=12, leftIndent=20,
        bulletIndent=8)

    highlight = s('Highlight',
        fontName='Helvetica-Bold', fontSize=10, textColor=DEEP_NAVY,
        spaceAfter=5, leading=14, backColor=LAVENDER,
        borderPad=6, leftIndent=10, rightIndent=10)

    tip_box = s('TipBox',
        fontName='Helvetica-Oblique', fontSize=10, textColor=HexColor('#1B5E20'),
        spaceAfter=5, leading=14, backColor=MINT,
        borderPad=6, leftIndent=10, rightIndent=10)

    warn_box = s('WarnBox',
        fontName='Helvetica-Oblique', fontSize=10, textColor=HexColor('#B71C1C'),
        spaceAfter=5, leading=14, backColor=HexColor('#FFEBEE'),
        borderPad=6, leftIndent=10, rightIndent=10)

    gold_box = s('GoldBox',
        fontName='Helvetica-Bold', fontSize=10, textColor=HexColor('#4E342E'),
        spaceAfter=5, leading=14, backColor=CREAM,
        borderPad=6, leftIndent=10, rightIndent=10)

    center_bold = s('CenterBold',
        fontName='Helvetica-Bold', fontSize=11, textColor=DEEP_NAVY,
        spaceAfter=6, alignment=TA_CENTER, leading=16)

    phase_title = s('PhaseTitle',
        fontName='Helvetica-Bold', fontSize=14, textColor=white,
        spaceAfter=6, alignment=TA_CENTER, leading=20,
        backColor=ELECTRIC, borderPad=8)

    code_style = s('Code',
        fontName='Courier', fontSize=9, textColor=HexColor('#1A237E'),
        spaceAfter=4, leading=13, backColor=HexColor('#EDE7F6'),
        borderPad=5, leftIndent=12)

    return {
        'cover_title': cover_title, 'cover_sub': cover_sub,
        'cover_tag': cover_tag, 'h1': h1, 'h2': h2, 'h3': h3,
        'h4': h4, 'body': body, 'body_sm': body_sm,
        'bullet': bullet, 'bullet_sm': bullet_sm,
        'highlight': highlight, 'tip_box': tip_box, 'warn_box': warn_box,
        'gold_box': gold_box, 'center_bold': center_bold,
        'phase_title': phase_title, 'code_style': code_style,
    }

# ── Reusable building blocks ────────────────────────────────────────────────
def hr(color=ELECTRIC, width=1.5, spaceB=6, spaceA=6):
    return HRFlowable(width="100%", thickness=width, color=color,
                      spaceAfter=spaceA, spaceBefore=spaceB)

def section_banner(text, st):
    data = [[Paragraph(text, st['cover_title'])]]
    t = Table(data, colWidths=[PAGE_W - 2*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), ELECTRIC),
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [ELECTRIC]),
        ('TOPPADDING', (0,0), (-1,-1), 14),
        ('BOTTOMPADDING', (0,0), (-1,-1), 14),
        ('LEFTPADDING', (0,0), (-1,-1), 18),
        ('RIGHTPADDING', (0,0), (-1,-1), 18),
        ('ROUNDED', (0,0), (-1,-1), 8),
    ]))
    return t

def phase_banner(text, color, st):
    style = ParagraphStyle('PBanner',
        fontName='Helvetica-Bold', fontSize=13, textColor=white,
        alignment=TA_CENTER, leading=18)
    data = [[Paragraph(text, style)]]
    t = Table(data, colWidths=[PAGE_W - 2*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), color),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 14),
        ('RIGHTPADDING', (0,0), (-1,-1), 14),
    ]))
    return t

def info_box(text, bg=LAVENDER, text_color=DEEP_NAVY):
    style = ParagraphStyle('IBox',
        fontName='Helvetica', fontSize=10, textColor=text_color,
        leading=15, leftIndent=8, rightIndent=8)
    data = [[Paragraph(text, style)]]
    t = Table(data, colWidths=[PAGE_W - 2.2*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ('BOX', (0,0), (-1,-1), 1, ELECTRIC),
        ('ROUNDED', (0,0), (-1,-1), 6),
    ]))
    return t

def two_col_table(rows, col_widths=None, header_bg=ELECTRIC, alt_bg=LAVENDER):
    if col_widths is None:
        col_widths = [(PAGE_W - 2*inch)*0.35, (PAGE_W - 2*inch)*0.65]
    t = Table(rows, colWidths=col_widths)
    style = [
        ('BACKGROUND', (0,0), (-1,0), header_bg),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 10),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
        ('TEXTCOLOR', (0,1), (-1,-1), DARK_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('GRID', (0,0), (-1,-1), 0.5, MID_GRAY),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, alt_bg]),
    ]
    t.setStyle(TableStyle(style))
    return t

def three_col_table(rows, col_widths=None, header_bg=DEEP_NAVY):
    w = PAGE_W - 2*inch
    if col_widths is None:
        col_widths = [w*0.25, w*0.45, w*0.30]
    t = Table(rows, colWidths=col_widths)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), header_bg),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 9),
        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,1), (-1,-1), 8.5),
        ('TEXTCOLOR', (0,1), (-1,-1), DARK_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 7),
        ('RIGHTPADDING', (0,0), (-1,-1), 7),
        ('GRID', (0,0), (-1,-1), 0.5, MID_GRAY),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, SOFT_BLUE]),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    return t

def checklist_table(items, title="✅ Checklist"):
    rows = [[title]]
    for item in items:
        rows.append([f"  ☐  {item}"])
    t = Table(rows, colWidths=[PAGE_W - 2.2*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,0), EMERALD),
        ('TEXTCOLOR', (0,0), (0,0), white),
        ('FONTNAME', (0,0), (0,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (0,0), 10),
        ('FONTNAME', (0,1), (0,-1), 'Helvetica'),
        ('FONTSIZE', (0,1), (0,-1), 9.5),
        ('TEXTCOLOR', (0,1), (0,-1), DARK_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, MINT]),
        ('BOX', (0,0), (-1,-1), 1, EMERALD),
        ('GRID', (0,0), (-1,-1), 0.3, HexColor('#B2DFDB')),
    ]))
    return t

# ─────────────────────────────────────────────────────────────────────────────
#  PAGE SECTIONS
# ─────────────────────────────────────────────────────────────────────────────

def build_cover(st):
    elems = []

    # Top decorative bar
    data = [['']]
    top_bar = Table(data, colWidths=[PAGE_W - 2*inch], rowHeights=[8])
    top_bar.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), ELECTRIC),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
    ]))
    elems.append(top_bar)
    elems.append(Spacer(1, 0.4*inch))

    # Main cover block
    title_style = ParagraphStyle('CT2',
        fontName='Helvetica-Bold', fontSize=10, textColor=CYAN_BRIGHT,
        alignment=TA_CENTER, leading=14)
    main_title_style = ParagraphStyle('CT3',
        fontName='Helvetica-Bold', fontSize=32, textColor=DEEP_NAVY,
        alignment=TA_CENTER, leading=40)
    year_style = ParagraphStyle('CT4',
        fontName='Helvetica-Bold', fontSize=48, textColor=ELECTRIC,
        alignment=TA_CENTER, leading=54)
    sub_style = ParagraphStyle('CT5',
        fontName='Helvetica', fontSize=13, textColor=STEEL,
        alignment=TA_CENTER, leading=20)

    cover_data = [
        [Paragraph("🤖  THE ULTIMATE GUIDE", title_style)],
        [Paragraph("90-Day Agentic AI", main_title_style)],
        [Paragraph("Fresher Job Roadmap", main_title_style)],
        [Paragraph("2026", year_style)],
        [Spacer(1, 0.15*inch)],
        [Paragraph("Complete Hindi + English Mix Guide for Getting an", sub_style)],
        [Paragraph("Agentic AI Job as a Fresher", sub_style)],
    ]
    cover_tbl = Table(cover_data, colWidths=[PAGE_W - 2*inch])
    cover_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), LAVENDER),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 20),
        ('RIGHTPADDING', (0,0), (-1,-1), 20),
        ('BOX', (0,0), (-1,-1), 3, ELECTRIC),
    ]))
    elems.append(cover_tbl)
    elems.append(Spacer(1, 0.3*inch))

    # Target Audience tags
    tags_style = ParagraphStyle('Tags',
        fontName='Helvetica-Bold', fontSize=10, textColor=white,
        alignment=TA_CENTER, leading=14)
    tag_data = [[
        Paragraph("🎓 Freshers", tags_style),
        Paragraph("💻 Non-CS Students", tags_style),
        Paragraph("🔄 Career Switchers", tags_style),
        Paragraph("🏫 College Students", tags_style),
    ]]
    tag_tbl = Table(tag_data, colWidths=[(PAGE_W-2*inch)/4]*4)
    tag_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,0), ELECTRIC),
        ('BACKGROUND', (1,0), (1,0), EMERALD),
        ('BACKGROUND', (2,0), (2,0), CORAL),
        ('BACKGROUND', (3,0), (3,0), ORANGE),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ]))
    elems.append(tag_tbl)
    elems.append(Spacer(1, 0.3*inch))

    # What you will get
    wg_style = ParagraphStyle('WG',
        fontName='Helvetica', fontSize=10, textColor=DARK_GRAY,
        leading=16, leftIndent=0)
    wg_bold = ParagraphStyle('WGB',
        fontName='Helvetica-Bold', fontSize=11, textColor=DEEP_NAVY,
        alignment=TA_CENTER, leading=16)
    features = [
        ["📅 90 Daily Study Plans", "💼 8+ Real Projects", "❓ 100 Interview Q&A"],
        ["📝 Resume Templates", "🔗 LinkedIn Strategy", "💰 Freelancing Guide"],
        ["🏗️ System Design", "🚀 Deployment Guide", "📚 Resource Library"],
    ]
    feat_tbl_data = [[Paragraph("🎁 What You Will Get in This Guide", wg_bold)]]
    feat_tbl_hdr = Table(feat_tbl_data, colWidths=[PAGE_W - 2*inch])
    feat_tbl_hdr.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), DEEP_NAVY),
        ('TEXTCOLOR', (0,0), (-1,-1), white),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ]))
    elems.append(feat_tbl_hdr)

    feat_rows = []
    for row in features:
        feat_rows.append([Paragraph(c, wg_style) for c in row])
    feat_tbl = Table(feat_rows, colWidths=[(PAGE_W-2*inch)/3]*3)
    feat_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), SOFT_BLUE),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('GRID', (0,0), (-1,-1), 0.5, HexColor('#BBDEFB')),
    ]))
    elems.append(feat_tbl)
    elems.append(Spacer(1, 0.3*inch))

    # Author / Info block
    auth_style = ParagraphStyle('Auth',
        fontName='Helvetica', fontSize=9.5, textColor=STEEL,
        alignment=TA_CENTER, leading=14)
    auth_bold = ParagraphStyle('AuthB',
        fontName='Helvetica-Bold', fontSize=11, textColor=DEEP_NAVY,
        alignment=TA_CENTER, leading=16)
    auth_data = [
        [Paragraph("Prepared for Agentic AI Aspirants — India & Global", auth_bold)],
        [Paragraph("Inspired by IIT Roorkee Teaching Methodology | Language: Hindi + English Mix", auth_style)],
        [Paragraph(f"Version 1.0 | June 2026 | Powered by AI Engineering Best Practices", auth_style)],
    ]
    auth_tbl = Table(auth_data, colWidths=[PAGE_W - 2*inch])
    auth_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), CREAM),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('BOX', (0,0), (-1,-1), 1, GOLD),
    ]))
    elems.append(auth_tbl)
    elems.append(Spacer(1, 0.2*inch))

    # Bottom decorative bar
    bottom_bar = Table([['']], colWidths=[PAGE_W - 2*inch], rowHeights=[8])
    bottom_bar.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), GOLD),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
    ]))
    elems.append(bottom_bar)
    elems.append(PageBreak())
    return elems


def build_toc_page(st):
    elems = []
    elems.append(section_banner("📋 TABLE OF CONTENTS", st))
    elems.append(Spacer(1, 0.2*inch))

    toc_items = [
        ("1", "Industry Overview — Agentic AI kya hai?", "3"),
        ("2", "Job Opportunities & Career Paths", "6"),
        ("3", "Complete 90-Day Skill Roadmap", "12"),
        ("4", "Day-by-Day Study Plan (All 90 Days)", "20"),
        ("5", "Practical Projects (Beginner to Advanced)", "36"),
        ("6", "Open Source Contributions", "50"),
        ("7", "Resume & ATS Template", "53"),
        ("8", "LinkedIn Optimization Strategy", "57"),
        ("9", "100 Interview Questions & Answers", "61"),
        ("10", "Freelancing Roadmap", "78"),
        ("11", "Job Search Strategy", "81"),
        ("12", "IIT Roorkee Style Capstone Project", "84"),
        ("13", "Final Success Plan & Checklists", "89"),
        ("14", "Resources — Books, Channels, Repos", "94"),
    ]

    rows = [["#", "Section", "Page"]]
    for num, title, page in toc_items:
        rows.append([num, title, page])

    w = PAGE_W - 2*inch
    t = Table(rows, colWidths=[w*0.06, w*0.80, w*0.14])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), DEEP_NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 10),
        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,1), (-1,-1), 10),
        ('TEXTCOLOR', (0,1), (-1,-1), DARK_GRAY),
        ('ALIGN', (2,0), (2,-1), 'CENTER'),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('GRID', (0,0), (-1,-1), 0.5, MID_GRAY),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, LAVENDER]),
    ]))
    elems.append(t)
    elems.append(Spacer(1, 0.2*inch))
    elems.append(info_box(
        "💡 Pro Tip: Is guide ko end-to-end follow karo. Ek din bhi miss mat karo. "
        "Consistency is the key to landing your first Agentic AI job! "
        "| Daily 3-4 hours dedicate karo aur projects banao.",
        bg=CREAM, text_color=HexColor('#4E342E')
    ))
    elems.append(PageBreak())
    return elems


def build_industry_overview(st):
    elems = []
    elems.append(section_banner("SECTION 1: INDUSTRY OVERVIEW", st))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph("Agentic AI kya hai? (What is Agentic AI?)", st['h1']))
    elems.append(hr())
    elems.append(Paragraph(
        "Agentic AI ek aisi artificial intelligence hai jo sirf questions ka jawab nahi deti — "
        "balkay <b>khud goals set karti hai, plan banati hai, tools use karti hai, aur kaam "
        "autonomously complete karti hai</b>. Sochiye ek AI jo aapke liye research kare, "
        "email likhe, code run kare, aur results analyze kare — bina aapke baar baar bolo. "
        "Yahi hai Agentic AI!",
        st['body']
    ))
    elems.append(Spacer(1, 0.1*inch))

    # AI Evolution ladder
    elems.append(Paragraph("AI se Agentic AI tak ka Safar (The AI Evolution Ladder)", st['h2']))
    rows = [
        ["Technology", "Kya Karta Hai?", "Example"],
        ["Traditional AI", "Rule-based decisions, limited tasks", "Spam filter, recommendation engine"],
        ["Machine Learning", "Data se patterns seekhta hai", "Netflix recommendations, fraud detection"],
        ["Deep Learning", "Neural networks se complex patterns", "Image recognition, speech-to-text"],
        ["Generative AI (GenAI)", "New content create karta hai", "ChatGPT, DALL-E, Gemini"],
        ["RAG (Retrieval Augmented)", "External knowledge retrieve + generate", "Company chatbot with own data"],
        ["AI Agents", "Tools use karta hai, decisions leta hai", "AutoGPT, basic task agents"],
        ["Agentic AI ⭐", "Multi-step planning, autonomous execution", "Research agent, business analyst AI"],
    ]
    elems.append(three_col_table(rows, col_widths=[
        (PAGE_W-2*inch)*0.22, (PAGE_W-2*inch)*0.43, (PAGE_W-2*inch)*0.35
    ], header_bg=ELECTRIC))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(info_box(
        "🧠 Simple Analogy: Traditional AI = Calculator (fixed operations). "
        "Generative AI = Writer (creative content). "
        "Agentic AI = CEO ka Personal Assistant (goals samajhta hai, khud kaam karta hai, "
        "tools use karta hai, aur results deliver karta hai!)",
        bg=MINT
    ))
    elems.append(Spacer(1, 0.15*inch))

    # Key differences
    elems.append(Paragraph("Key Differences — RAG vs Agents vs Agentic AI", st['h2']))
    rows2 = [
        ["Feature", "RAG", "AI Agent", "Agentic AI"],
        ["Memory", "Context window only", "Short-term memory", "Long-term + episodic memory"],
        ["Planning", "None", "Single-step", "Multi-step complex planning"],
        ["Tool Use", "Retrieval only", "1-2 tools", "Multiple tools orchestrated"],
        ["Autonomy", "Zero", "Low", "High — self-directed"],
        ["Goal Setting", "N/A", "User-defined", "Can define sub-goals"],
        ["Error Recovery", "None", "Limited retry", "Self-healing, re-planning"],
        ["Use Case", "Q&A on docs", "Simple automation", "Complex business workflows"],
    ]
    w = PAGE_W - 2*inch
    t = Table(rows2, colWidths=[w*0.22, w*0.22, w*0.27, w*0.29])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), DEEP_NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 9),
        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,1), (-1,-1), 8.5),
        ('TEXTCOLOR', (0,1), (-1,-1), DARK_GRAY),
        ('BACKGROUND', (3,1), (3,-1), HexColor('#E8F5E9')),
        ('FONTNAME', (3,1), (3,-1), 'Helvetica-Bold'),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('GRID', (0,0), (-1,-1), 0.5, MID_GRAY),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, SOFT_BLUE]),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elems.append(t)
    elems.append(Spacer(1, 0.15*inch))

    # India & Global Future
    elems.append(Paragraph("Agentic AI ka Future — India & Global", st['h2']))
    elems.append(Paragraph(
        "Agentic AI abhi ek revolutionary phase mein hai. Goldman Sachs ka report kehta hai ki "
        "<b>AI automation se 300 million jobs affected honge globally by 2030</b>, lekin saath hi "
        "<b>crore naye AI roles create honge</b>. India specifically ek AI talent hub ban raha hai.",
        st['body']
    ))

    stats_rows = [
        ["📊 Statistic", "📈 Data"],
        ["India AI market size (2026)", "$6.4 Billion — growing at 25% CAGR"],
        ["Global Agentic AI market (2030)", "$47 Billion projected"],
        ["AI job postings India (2025)", "3x increase YoY — 85,000+ active roles"],
        ["Average fresher AI salary India", "₹6–18 LPA (role dependent)"],
        ["Top hiring cities India", "Bengaluru, Hyderabad, Pune, Delhi NCR, Mumbai"],
        ["Remote AI jobs available", "60% of AI roles are remote/hybrid"],
        ["Skill gap India", "Only 16% engineers have GenAI skills — huge opportunity!"],
    ]
    elems.append(two_col_table(stats_rows, header_bg=EMERALD))
    elems.append(Spacer(1, 0.15*inch))

    # Top companies
    elems.append(Paragraph("Top Companies Hiring Agentic AI Talent", st['h2']))
    company_rows = [
        ["Category", "Companies", "What They Build"],
        ["Big Tech (FAANG+)", "Google, Microsoft, Amazon, Meta, Apple", "Foundation models, AI platforms, cloud AI"],
        ["India IT Giants", "TCS, Infosys, Wipro, HCL, Tech Mahindra", "Enterprise AI solutions, AI consulting"],
        ["AI-First Startups", "Sarvam AI, Krutrim, Ola Krutrim, Leena AI", "Indian language models, vertical AI"],
        ["Global AI Companies", "OpenAI, Anthropic, Cohere, Mistral AI", "LLM development, AI safety"],
        ["AI Products", "Notion AI, Grammarly, Jasper, Copy.ai", "AI-powered SaaS products"],
        ["Consulting & Services", "Accenture, Deloitte, McKinsey QuantumBlack", "AI strategy, implementation"],
        ["Fintech AI", "Razorpay, Zerodha, Groww, PhonePe", "AI-driven financial products"],
        ["HealthTech AI", "Practo, Niramai, SigTuple, Tricog", "Medical AI, diagnostic agents"],
    ]
    elems.append(three_col_table(company_rows,
        col_widths=[(PAGE_W-2*inch)*0.22, (PAGE_W-2*inch)*0.38, (PAGE_W-2*inch)*0.40],
        header_bg=ELECTRIC))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(info_box(
        "⚡ Key Insight: Aaj jo Agentic AI seekh raha hai, woh kal ka most sought-after "
        "professional hoga. Ek fresher jo LangGraph + RAG + MCP jaanta hai, uski value "
        "senior developer se bhi zyada ho sakti hai jo only traditional coding jaanta hai!",
        bg=HexColor('#FFF9C4'), text_color=HexColor('#4E342E')
    ))
    elems.append(PageBreak())
    return elems


def build_job_opportunities(st):
    elems = []
    elems.append(section_banner("SECTION 2: JOB OPPORTUNITIES & CAREER PATHS", st))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph(
        "Agentic AI field mein multiple career paths hain. Ek fresher ke liye yeh sabse "
        "exciting time hai kyunki industry evolve ho rahi hai aur nayi roles create ho rahi hain. "
        "Niche sabhi roles detail mein explain hain:",
        st['body']
    ))
    elems.append(Spacer(1, 0.1*inch))

    roles = [
        {
            "title": "1. AI Engineer",
            "color": ELECTRIC,
            "emoji": "⚙️",
            "desc": "AI models aur systems ko build, deploy, aur maintain karta hai. Core technical role hai.",
            "responsibilities": [
                "ML/DL models train karna aur fine-tune karna",
                "AI pipelines build karna (data → model → API)",
                "Model performance optimize karna",
                "AI APIs integrate karna existing systems mein",
                "A/B testing aur model evaluation karna",
                "MLOps practices implement karna",
            ],
            "skills": "Python, TensorFlow/PyTorch, MLOps, Docker, Cloud (AWS/GCP/Azure), SQL, APIs",
            "salary": "₹6–15 LPA (fresher), ₹18–40 LPA (3 yrs exp)",
            "growth": "AI Engineer → Senior AI Engineer → ML Tech Lead → AI Architect → VP of AI",
        },
        {
            "title": "2. Agentic AI Developer",
            "color": EMERALD,
            "emoji": "🤖",
            "desc": "AI agents design aur build karta hai jo autonomous tasks perform karte hain.",
            "responsibilities": [
                "LangChain/LangGraph se multi-agent systems build karna",
                "Tool calling aur function calling implement karna",
                "Memory systems design karna (short/long-term)",
                "Agent workflows orchestrate karna",
                "MCP (Model Context Protocol) implement karna",
                "Agent testing aur evaluation frameworks banana",
            ],
            "skills": "Python, LangChain, LangGraph, OpenAI/Gemini APIs, Vector DBs, FastAPI",
            "salary": "₹8–18 LPA (fresher), ₹22–50 LPA (3 yrs exp)",
            "growth": "Agentic Dev → Senior Agent Engineer → Agent Architect → Head of AI Agents",
        },
        {
            "title": "3. AI Automation Engineer",
            "color": CORAL,
            "emoji": "🔄",
            "desc": "Business processes ko AI se automate karta hai. Low-code aur high-code dono approach.",
            "responsibilities": [
                "n8n, Zapier, Make.com se workflows automate karna",
                "Custom AI automation scripts banana",
                "Document processing pipelines build karna",
                "Email/communication automation implement karna",
                "RPA (Robotic Process Automation) + AI combine karna",
                "ROI metrics track karna automation projects ke liye",
            ],
            "skills": "Python, n8n/Zapier, APIs, LLMs, Process Mining tools, SQL",
            "salary": "₹5–12 LPA (fresher), ₹15–30 LPA (3 yrs exp)",
            "growth": "Automation Eng → Senior Automation → Automation Architect → AI CoE Lead",
        },
        {
            "title": "4. Prompt Engineer",
            "color": GOLD,
            "emoji": "✍️",
            "desc": "LLMs se best output nikalne ke liye prompts design aur optimize karta hai.",
            "responsibilities": [
                "System prompts design karna different use cases ke liye",
                "Chain-of-thought, few-shot prompting techniques apply karna",
                "Prompt libraries maintain karna",
                "A/B test karna different prompt strategies",
                "LLM behavior analyze aur improve karna",
                "Documentation aur training material banana",
            ],
            "skills": "Strong writing skills, LLM knowledge, Python (basic), JSON, Analytical thinking",
            "salary": "₹4–10 LPA (fresher), ₹12–25 LPA (3 yrs exp)",
            "growth": "Prompt Eng → Senior Prompt Eng → AI Content Strategist → AI Product Manager",
        },
        {
            "title": "5. RAG Engineer",
            "color": ELECTRIC,
            "emoji": "🔍",
            "desc": "Retrieval Augmented Generation systems build karta hai. Knowledge management specialist.",
            "responsibilities": [
                "Vector databases design aur implement karna",
                "Document chunking strategies optimize karna",
                "Hybrid search systems build karna",
                "Embedding models select aur fine-tune karna",
                "RAG pipeline performance measure karna",
                "Knowledge base maintain karna",
            ],
            "skills": "Python, LangChain, ChromaDB/Pinecone/Weaviate, OpenAI/Sentence Transformers, FastAPI",
            "salary": "₹7–16 LPA (fresher), ₹20–45 LPA (3 yrs exp)",
            "growth": "RAG Eng → Knowledge Systems Lead → AI Infrastructure Engineer → CTO",
        },
        {
            "title": "6. LLM Engineer",
            "color": PURPLE_DARK,
            "emoji": "🧠",
            "desc": "Large Language Models ko fine-tune, deploy aur optimize karta hai.",
            "responsibilities": [
                "LLMs fine-tune karna domain-specific data pe",
                "LoRA, QLoRA, PEFT techniques implement karna",
                "Model quantization aur optimization karna",
                "Inference infrastructure manage karna",
                "Custom training datasets prepare karna",
                "Model evaluation benchmarks run karna",
            ],
            "skills": "Python, PyTorch, Hugging Face Transformers, CUDA basics, Axolotl/Unsloth",
            "salary": "₹10–20 LPA (fresher), ₹25–60 LPA (3 yrs exp)",
            "growth": "LLM Engineer → Research Engineer → AI Research Scientist → Research Lead",
        },
        {
            "title": "7. AI Product Developer",
            "color": EMERALD,
            "emoji": "🚀",
            "desc": "AI-powered products end-to-end build karta hai — from idea to deployment.",
            "responsibilities": [
                "AI product roadmap define karna",
                "Frontend + Backend + AI integrate karna",
                "User experience design karna AI features ke liye",
                "Product metrics track karna",
                "Stakeholder communication karna",
                "MVP (Minimum Viable Product) quickly launch karna",
            ],
            "skills": "Python, React/Next.js basics, AI APIs, Streamlit/Gradio, Product thinking",
            "salary": "₹7–15 LPA (fresher), ₹18–40 LPA (3 yrs exp)",
            "growth": "AI Dev → Senior AI Dev → AI Product Manager → VP Product → Founder",
        },
        {
            "title": "8. AI Consultant",
            "color": ORANGE,
            "emoji": "💼",
            "desc": "Companies ko AI strategy implement karne mein help karta hai.",
            "responsibilities": [
                "Client ke business problems analyze karna",
                "AI solutions propose karna (with ROI analysis)",
                "Implementation roadmap banana",
                "Proof of Concept (PoC) deliver karna",
                "Team training aur capability building",
                "Vendor selection mein help karna",
            ],
            "skills": "AI/ML knowledge, Communication, Business acumen, Presentation skills, Python",
            "salary": "₹6–14 LPA (fresher), ₹20–50 LPA (3 yrs exp) + bonuses",
            "growth": "Junior Consultant → Consultant → Senior Consultant → Principal → Partner",
        },
    ]

    for role in roles:
        elems.append(phase_banner(f"{role['emoji']} {role['title']}", role['color'], st))
        elems.append(Spacer(1, 0.08*inch))
        elems.append(Paragraph(role['desc'], st['highlight']))
        elems.append(Spacer(1, 0.06*inch))

        role_data = [
            ["📋 Key Responsibilities", "🛠️ Required Skills"],
            [
                "\n".join([f"• {r}" for r in role['responsibilities']]),
                role['skills']
            ],
            ["💰 Fresher Salary (India)", "📈 Career Growth Path"],
            [role['salary'], role['growth']],
        ]
        w = PAGE_W - 2*inch
        rt = Table(role_data, colWidths=[w*0.5, w*0.5])
        rs = ParagraphStyle('RD', fontName='Helvetica', fontSize=9, textColor=DARK_GRAY, leading=14)
        rh = ParagraphStyle('RH', fontName='Helvetica-Bold', fontSize=9.5, textColor=white, leading=13)
        rt_data = [
            [Paragraph("📋 Key Responsibilities", rh), Paragraph("🛠️ Required Skills", rh)],
            [Paragraph("\n".join([f"• {r}" for r in role['responsibilities']]), rs),
             Paragraph(role['skills'], rs)],
            [Paragraph("💰 Fresher Salary (India)", rh), Paragraph("📈 Career Growth Path", rh)],
            [Paragraph(role['salary'], rs), Paragraph(role['growth'], rs)],
        ]
        rt2 = Table(rt_data, colWidths=[w*0.5, w*0.5])
        rt2.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), role['color']),
            ('BACKGROUND', (0,2), (-1,2), HexColor('#37474F')),
            ('TEXTCOLOR', (0,0), (-1,0), white),
            ('TEXTCOLOR', (0,2), (-1,2), white),
            ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
            ('FONTNAME', (0,2), (-1,2), 'Helvetica-Bold'),
            ('FONTSIZE', (0,0), (-1,-1), 9),
            ('TOPPADDING', (0,0), (-1,-1), 7),
            ('BOTTOMPADDING', (0,0), (-1,-1), 7),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('GRID', (0,0), (-1,-1), 0.5, MID_GRAY),
            ('BACKGROUND', (0,1), (0,1), white),
            ('BACKGROUND', (1,1), (1,1), LIGHT_GRAY),
            ('BACKGROUND', (0,3), (0,3), MINT),
            ('BACKGROUND', (1,3), (1,3), CREAM),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ]))
        elems.append(rt2)
        elems.append(Spacer(1, 0.2*inch))

    elems.append(PageBreak())
    return elems


def build_skill_roadmap(st):
    elems = []
    elems.append(section_banner("SECTION 3: COMPLETE 90-DAY SKILL ROADMAP", st))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph(
        "Yeh roadmap 6 phases mein divided hai. Har phase ek solid foundation build karta hai "
        "next phase ke liye. Do NOT skip any phase — sequence follow karna bahut important hai!",
        st['body']
    ))
    elems.append(Spacer(1, 0.1*inch))

    # Roadmap overview table
    overview = [
        ["Phase", "Days", "Focus Area", "Key Output"],
        ["Phase 1", "1–15", "Python + Git + Tools", "Working dev environment + Python scripts"],
        ["Phase 2", "16–30", "Data + Backend + APIs", "FastAPI REST service + SQL queries"],
        ["Phase 3", "31–45", "Generative AI + LLMs", "Chatbot with OpenAI/Gemini API"],
        ["Phase 4", "46–60", "RAG Systems", "PDF Q&A system with vector DB"],
        ["Phase 5", "61–75", "Agentic AI", "Multi-agent system with LangGraph"],
        ["Phase 6", "76–90", "Production + Portfolio", "Deployed app + complete portfolio"],
    ]
    w = PAGE_W - 2*inch
    ov_t = Table(overview, colWidths=[w*0.12, w*0.10, w*0.35, w*0.43])
    ov_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), DEEP_NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 9.5),
        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
        ('TEXTCOLOR', (0,1), (-1,-1), DARK_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('GRID', (0,0), (-1,-1), 0.5, MID_GRAY),
        ('ALIGN', (1,0), (1,-1), 'CENTER'),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, SOFT_BLUE]),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elems.append(ov_t)
    elems.append(Spacer(1, 0.2*inch))

    phases = [
        {
            "name": "PHASE 1: FOUNDATIONS (Days 1–15)",
            "color": HexColor('#1565C0'),
            "tagline": "Coding ka backbone — Python, Git, Tools mastery",
            "topics": [
                ("Python Basics", [
                    "Variables, data types (int, str, list, dict, tuple, set)",
                    "Control flow: if/elif/else, for loops, while loops",
                    "Functions: def, args, kwargs, return, lambda",
                    "File I/O: read/write files, JSON handling",
                    "Error handling: try/except/finally",
                    "Modules: import, pip install, virtual environments (venv)",
                    "OOP basics: classes, objects, inheritance, encapsulation",
                    "List comprehensions, generators, decorators",
                ]),
                ("Git & GitHub", [
                    "git init, git clone, git add, git commit, git push",
                    "Branching: git branch, git checkout, git merge",
                    "Pull Requests (PR) workflow",
                    "GitHub profile optimization (README, pinned repos)",
                    ".gitignore files — what to include",
                    "SSH keys setup",
                ]),
                ("VS Code Setup", [
                    "Extensions: Python, Pylance, GitLens, GitHub Copilot",
                    "Debugger setup aur breakpoints",
                    "Terminal integration",
                    "Settings sync across machines",
                ]),
                ("APIs & JSON", [
                    "What is an API? REST vs SOAP vs GraphQL",
                    "HTTP methods: GET, POST, PUT, DELETE, PATCH",
                    "Status codes: 200, 201, 400, 401, 403, 404, 500",
                    "JSON structure — parse aur serialize karna",
                    "Python requests library",
                    "API authentication: API keys, Bearer tokens, OAuth2",
                ]),
            ],
            "tools": ["Python 3.11+", "VS Code", "Git", "GitHub", "Postman", "pip", "venv"],
            "project": "Personal Portfolio API — apna profile data JSON mein return karo",
        },
        {
            "name": "PHASE 2: DATA & BACKEND (Days 16–30)",
            "color": HexColor('#00695C'),
            "tagline": "Data handle karna seekho, backend APIs banana seekho",
            "topics": [
                ("SQL Fundamentals", [
                    "CREATE, INSERT, SELECT, UPDATE, DELETE",
                    "WHERE, ORDER BY, GROUP BY, HAVING clauses",
                    "JOINs: INNER, LEFT, RIGHT, FULL OUTER",
                    "Subqueries aur CTEs (Common Table Expressions)",
                    "Indexes — performance optimize karna",
                    "Python + SQLite/PostgreSQL integration (sqlite3, psycopg2)",
                ]),
                ("FastAPI", [
                    "FastAPI kya hai? Flask se kyun better hai?",
                    "Routes define karna: @app.get(), @app.post()",
                    "Pydantic models — request/response validation",
                    "Path parameters aur query parameters",
                    "Dependency injection",
                    "Background tasks",
                    "Swagger UI documentation (auto-generated!)",
                    "Middleware: CORS, authentication",
                ]),
                ("REST API Design", [
                    "RESTful principles — stateless, resource-based",
                    "API versioning (/api/v1/, /api/v2/)",
                    "Pagination aur filtering",
                    "Rate limiting concepts",
                    "API documentation best practices",
                ]),
                ("Basic Cloud Concepts", [
                    "Cloud kya hai? IaaS vs PaaS vs SaaS",
                    "AWS basics: EC2, S3, Lambda, RDS",
                    "GCP basics: Cloud Run, Cloud Storage, Vertex AI",
                    "Environment variables aur secrets management",
                    "CI/CD pipeline basics",
                ]),
            ],
            "tools": ["FastAPI", "SQLite/PostgreSQL", "Uvicorn", "Pydantic", "Postman", "AWS Free Tier"],
            "project": "Student Management API — CRUD operations with SQLite database",
        },
        {
            "name": "PHASE 3: GENERATIVE AI (Days 31–45)",
            "color": HexColor('#6A1B9A'),
            "tagline": "LLMs se dosti karo — prompt engineering master karo!",
            "topics": [
                ("LLM Fundamentals", [
                    "LLM kya hai? Transformer architecture basics",
                    "Tokenization — text to numbers",
                    "Context window — LLM ki 'memory'",
                    "Temperature, top-p, top-k parameters",
                    "Hallucination problem aur solutions",
                    "System prompts vs User prompts vs Assistant messages",
                ]),
                ("OpenAI API", [
                    "API key setup aur security",
                    "chat.completions.create() — basic chat",
                    "Streaming responses — real-time output",
                    "Function calling — LLM tools call kare",
                    "JSON mode — structured output",
                    "Vision API — image understanding",
                    "Cost management aur token counting",
                ]),
                ("Google Gemini", [
                    "google-generativeai SDK",
                    "Gemini Pro, Gemini Flash, Gemini Ultra differences",
                    "Multi-modal capabilities (text + image + code)",
                    "Gemini API rate limits aur pricing",
                    "Vertex AI integration",
                ]),
                ("Anthropic Claude", [
                    "Anthropic SDK setup",
                    "Claude 3.5 Sonnet capabilities",
                    "Claude's unique strengths (long context, nuanced reasoning)",
                    "Constitutional AI concepts",
                    "System prompt design for Claude",
                ]),
                ("Prompt Engineering", [
                    "Zero-shot prompting",
                    "Few-shot prompting (examples deke output guide karna)",
                    "Chain-of-Thought (CoT) prompting",
                    "Tree of Thoughts (ToT)",
                    "ReAct (Reasoning + Acting) framework",
                    "Structured output prompting",
                    "Role prompting",
                    "Prompt chaining aur sequences",
                ]),
            ],
            "tools": ["OpenAI API", "Gemini API", "Claude API", "LangChain", "PromptFlow"],
            "project": "AI Customer Support Bot — multi-turn conversation with memory",
        },
        {
            "name": "PHASE 4: RAG SYSTEMS (Days 46–60)",
            "color": HexColor('#B71C1C'),
            "tagline": "Apna khud ka knowledge base banao — RAG ka magic!",
            "topics": [
                ("Embeddings", [
                    "Embedding kya hai? Text → numbers → meaning",
                    "Cosine similarity — similarity measure karna",
                    "OpenAI text-embedding-ada-002 / text-embedding-3-small",
                    "Sentence Transformers (HuggingFace) — free alternatives",
                    "Embedding dimensions aur trade-offs",
                    "Batch embedding — efficient processing",
                ]),
                ("Vector Databases", [
                    "Vector DB kya hai? Traditional DB se kya difference?",
                    "HNSW algorithm basics",
                    "ChromaDB — local development (free!)",
                    "FAISS — Facebook's vector search library",
                    "Pinecone — cloud vector DB",
                    "Weaviate — open-source cloud/local",
                    "Qdrant — Rust-based high performance",
                ]),
                ("RAG Pipeline", [
                    "Document loading (PDF, Word, HTML, CSV)",
                    "Text splitting strategies (chunk size, overlap)",
                    "Semantic chunking vs fixed-size chunking",
                    "Indexing pipeline design",
                    "Retrieval strategies: MMR, similarity search, hybrid",
                    "Context injection into LLM prompts",
                    "Answer generation with citations",
                ]),
                ("Advanced RAG", [
                    "HyDE (Hypothetical Document Embeddings)",
                    "Query rewriting aur expansion",
                    "Reranking with cross-encoders",
                    "Multi-query retrieval",
                    "Parent-child chunk relationships",
                    "RAG evaluation: RAGAS framework",
                ]),
            ],
            "tools": ["LangChain", "ChromaDB", "FAISS", "Sentence Transformers", "PyPDF2", "RAGAS"],
            "project": "PDF Q&A Assistant — upload any PDF, ask any question!",
        },
        {
            "name": "PHASE 5: AGENTIC AI (Days 61–75)",
            "color": HexColor('#E65100'),
            "tagline": "Autonomous agents banao — AI ko boss banao!",
            "topics": [
                ("LangChain Advanced", [
                    "LangChain architecture: Chains, Agents, Tools",
                    "Custom tools banana (@tool decorator)",
                    "LangChain Expression Language (LCEL)",
                    "Memory types: ConversationBufferMemory, SummaryMemory",
                    "Callbacks aur streaming",
                    "LangSmith — debugging aur tracing",
                ]),
                ("LangGraph", [
                    "LangGraph kya hai? Why graph-based agents?",
                    "Nodes aur edges define karna",
                    "StateGraph — shared state between nodes",
                    "Conditional edges — dynamic routing",
                    "Human-in-the-loop patterns",
                    "Persistence aur checkpointing",
                    "Multi-agent supervisor pattern",
                    "ReAct agent with LangGraph",
                ]),
                ("Multi-Agent Systems", [
                    "Multi-agent architectures — when to use?",
                    "Supervisor agent pattern",
                    "Hierarchical agent systems",
                    "Agent communication protocols",
                    "Swarm intelligence basics",
                    "CrewAI framework",
                    "AutoGen framework",
                ]),
                ("Memory & Context", [
                    "Agent memory types: Sensory, Short-term, Long-term",
                    "Vector memory stores",
                    "Episodic memory — remember past conversations",
                    "Semantic memory — store facts",
                    "Memory compression strategies",
                ]),
                ("Tool Calling & MCP", [
                    "OpenAI function calling deep dive",
                    "Tool schemas — JSON Schema format",
                    "Parallel tool calling",
                    "MCP (Model Context Protocol) — Anthropic's standard",
                    "MCP servers create karna",
                    "MCP clients — Claude Desktop, Cursor integration",
                    "Custom MCP tools banana",
                ]),
            ],
            "tools": ["LangChain", "LangGraph", "LangSmith", "CrewAI", "AutoGen", "MCP SDK"],
            "project": "Research Agent — give a topic, get comprehensive research report!",
        },
        {
            "name": "PHASE 6: PRODUCTION & DEPLOYMENT (Days 76–90)",
            "color": HexColor('#1B5E20'),
            "tagline": "Real world mein deploy karo — portfolio complete karo!",
            "topics": [
                ("Docker", [
                    "Docker kya hai? Containers vs VMs",
                    "Dockerfile likhna",
                    "docker build, docker run, docker push",
                    "Docker Compose — multi-container apps",
                    "Environment variables in Docker",
                    "Docker Hub — image registry",
                ]),
                ("Streamlit & Gradio", [
                    "Streamlit — Python se web apps banana",
                    "Streamlit components: st.chat, st.sidebar, st.columns",
                    "Streamlit Cloud — free deployment",
                    "Gradio — ML demos banana quickly",
                    "Gradio Spaces — Hugging Face deployment",
                ]),
                ("Deployment Platforms", [
                    "Heroku — easy Python deployment",
                    "Railway.app — modern alternative",
                    "Render — free tier available",
                    "Google Cloud Run — serverless containers",
                    "AWS Lambda — serverless functions",
                    "Vercel — frontend + serverless",
                ]),
                ("Monitoring & Observability", [
                    "LangSmith — LLM tracing",
                    "Langfuse — open-source alternative",
                    "Logging best practices",
                    "Error tracking (Sentry)",
                    "Cost monitoring — token usage dashboard",
                    "Performance metrics — latency, throughput",
                ]),
                ("Portfolio Building", [
                    "GitHub portfolio optimization",
                    "README files — professional documentation",
                    "Project demo videos (Loom)",
                    "Technical blog writing (Hashnode/Medium)",
                    "Hugging Face Spaces — AI demo showcase",
                    "Personal portfolio website",
                ]),
            ],
            "tools": ["Docker", "Streamlit", "GitHub Actions", "Railway/Render", "LangSmith", "Loom"],
            "project": "CAPSTONE: AI Job Discovery Agent — full production deployment!",
        },
    ]

    phase_colors = [
        HexColor('#1565C0'), HexColor('#00695C'), HexColor('#6A1B9A'),
        HexColor('#B71C1C'), HexColor('#E65100'), HexColor('#1B5E20')
    ]

    for i, phase in enumerate(phases):
        elems.append(phase_banner(phase['name'], phase['color'], st))
        elems.append(Spacer(1, 0.08*inch))
        elems.append(info_box(f"🎯 Goal: {phase['tagline']}", bg=CREAM))
        elems.append(Spacer(1, 0.1*inch))

        for topic_name, topic_items in phase['topics']:
            elems.append(Paragraph(f"📌 {topic_name}", st['h3']))
            for item in topic_items:
                elems.append(Paragraph(f"• {item}", st['bullet']))
            elems.append(Spacer(1, 0.05*inch))

        # Tools & Project
        tools_data = [
            [Paragraph("🛠️ Tools/Libraries", ParagraphStyle('TH', fontName='Helvetica-Bold', fontSize=9.5, textColor=white, leading=13)),
             Paragraph("🏗️ Phase Project", ParagraphStyle('TH', fontName='Helvetica-Bold', fontSize=9.5, textColor=white, leading=13))],
            [Paragraph(", ".join(phase['tools']), st['body_sm']),
             Paragraph(phase['project'], st['body_sm'])],
        ]
        tw = PAGE_W - 2*inch
        tt = Table(tools_data, colWidths=[tw*0.45, tw*0.55])
        tt.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), phase['color']),
            ('BACKGROUND', (0,1), (-1,1), LIGHT_GRAY),
            ('TOPPADDING', (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING', (0,0), (-1,-1), 10),
            ('GRID', (0,0), (-1,-1), 0.5, MID_GRAY),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ]))
        elems.append(tt)
        elems.append(Spacer(1, 0.25*inch))
        elems.append(hr(color=phase['color']))
        elems.append(Spacer(1, 0.1*inch))

    elems.append(PageBreak())
    return elems


def build_daily_plan(st):
    elems = []
    elems.append(section_banner("SECTION 4: 90-DAY DAILY STUDY PLAN", st))
    elems.append(Spacer(1, 0.1*inch))

    elems.append(Paragraph(
        "Yeh complete day-by-day plan hai. Har din ka goal clear hai. "
        "Recommended: 3–4 hours/day on weekdays, 5–6 hours on weekends. "
        "Ek bhi din miss karne ki koshish mat karo!",
        st['body']
    ))
    elems.append(Spacer(1, 0.1*inch))

    daily_plan = [
        # Phase 1: Days 1-15
        (1, "Python Setup", "Python install + VS Code setup + venv", "Hello World + calculator script", "—"),
        (2, "Python Basics 1", "Variables, data types, operators", "Type conversion, arithmetic ops", "Basic calculator"),
        (3, "Python Basics 2", "if/elif/else, comparison operators", "Grade calculator, FizzBuzz", "Grade system"),
        (4, "Python Loops", "for loops, while loops, range()", "Number patterns, multiplication table", "Pattern printer"),
        (5, "Python Functions", "def, parameters, return, scope", "Functions for math operations", "Math toolkit"),
        (6, "Python Lists & Dicts", "Lists, dicts, tuples, sets", "CRUD on data collections", "Contact book"),
        (7, "Python Files & JSON", "File I/O, JSON read/write", "Read/write JSON config files", "Config manager"),
        (8, "Python OOP", "Classes, objects, inheritance", "Student class with methods", "Student system"),
        (9, "Python OOP Advanced", "Encapsulation, polymorphism, dunder", "Bank account system", "Banking class"),
        (10, "Error Handling", "try/except, custom exceptions", "Error-safe file reader", "Robust scripts"),
        (11, "Python Modules", "import, pip, requirements.txt", "Create your own module", "Personal toolkit"),
        (12, "Git Basics", "git init, commit, push, pull", "First GitHub repo", "GitHub profile"),
        (13, "Git Branching", "git branch, checkout, merge, PR", "Feature branch workflow", "Collaborate practice"),
        (14, "APIs Introduction", "HTTP, REST, GET/POST, JSON", "Call a public API (weather)", "API caller script"),
        (15, "Python Review + Project", "Review all Phase 1 topics", "Complete portfolio API project", "Portfolio API deployed"),

        # Phase 2: Days 16-30
        (16, "SQL Basics", "CREATE, INSERT, SELECT, WHERE", "Create student database", "Student DB"),
        (17, "SQL Queries", "GROUP BY, ORDER BY, HAVING", "Sales analysis queries", "Analytics queries"),
        (18, "SQL JOINs", "INNER, LEFT, RIGHT JOIN", "Multi-table queries", "JOIN practice DB"),
        (19, "SQL Advanced", "Subqueries, CTEs, indexes", "Performance-optimized queries", "Optimized DB"),
        (20, "Python + SQL", "sqlite3 module, CRUD operations", "Python-SQLite app", "Data manager app"),
        (21, "FastAPI Intro", "Install FastAPI, first route", "Hello World API", "Running API server"),
        (22, "FastAPI Routes", "GET/POST/PUT/DELETE routes", "User management API", "CRUD API"),
        (23, "Pydantic Models", "Request/response validation", "Typed API with validation", "Type-safe API"),
        (24, "FastAPI + DB", "SQLAlchemy + FastAPI integration", "Database-backed API", "Full CRUD API"),
        (25, "API Authentication", "JWT tokens, API key auth", "Secured API endpoints", "Auth middleware"),
        (26, "REST Design", "API versioning, pagination", "Design-perfect REST API", "v2 API"),
        (27, "Cloud Basics", "AWS/GCP intro, EC2/Cloud Run", "AWS Free Tier setup", "Cloud account ready"),
        (28, "Environment Config", "dotenv, secrets management", "Secure config handling", ".env mastery"),
        (29, "API Testing", "Postman, pytest for APIs", "Test suite for API", "100% tested API"),
        (30, "Phase 2 Project", "Student Management System complete", "Deploy FastAPI to Railway", "Live API!"),

        # Phase 3: Days 31-45
        (31, "LLM Fundamentals", "Transformers, tokens, context", "Token counter script", "LLM basics"),
        (32, "OpenAI API Setup", "API key, first chat completion", "Simple chatbot", "Working chatbot"),
        (33, "Chat Completions", "Messages format, system prompts", "Role-based chatbot", "Role chatbot"),
        (34, "Streaming Responses", "Stream API, real-time output", "Streaming chatbot", "Stream demo"),
        (35, "Function Calling", "Tool definitions, tool calls", "Calculator tool for LLM", "Tool-enabled bot"),
        (36, "JSON Mode", "Structured JSON output", "Data extractor from text", "JSON extractor"),
        (37, "Gemini API", "google-generativeai SDK", "Gemini chatbot", "Gemini bot"),
        (38, "Gemini Multimodal", "Image + text understanding", "Image analyzer", "Vision app"),
        (39, "Claude API", "Anthropic SDK, Claude messages", "Claude chatbot", "Claude bot"),
        (40, "Prompt Engineering 1", "Zero-shot, few-shot, CoT", "Prompt comparison experiments", "Prompt library"),
        (41, "Prompt Engineering 2", "ReAct, tree of thoughts", "Complex reasoning prompts", "Advanced prompts"),
        (42, "Prompt Templates", "Jinja2, f-strings for prompts", "Dynamic prompt generator", "Template system"),
        (43, "Multi-turn Conversation", "Conversation history, memory", "Stateful chatbot", "Conversation bot"),
        (44, "LLM Evaluation", "Quality metrics, hallucination check", "Eval framework", "Eval scripts"),
        (45, "Phase 3 Project", "AI Customer Support Bot complete", "Deploy chatbot on Streamlit", "Live chatbot!"),

        # Phase 4: Days 46-60
        (46, "Embeddings Intro", "What are embeddings, semantic meaning", "Visualize embeddings", "Embedding explorer"),
        (47, "OpenAI Embeddings", "text-embedding-3-small API", "Semantic search demo", "Search tool"),
        (48, "Sentence Transformers", "HuggingFace free embeddings", "Local embeddings", "Offline embedder"),
        (49, "ChromaDB Basics", "Install, create collection, query", "Simple vector search", "Vector store"),
        (50, "FAISS", "Facebook's vector search library", "FAISS index building", "Fast search"),
        (51, "Document Loading", "PDF, CSV, HTML loaders", "Multi-format doc loader", "Doc pipeline"),
        (52, "Text Splitting", "Chunk size, overlap strategies", "Compare chunking strategies", "Chunker tool"),
        (53, "RAG Pipeline 1", "Load → Chunk → Embed → Store", "Basic RAG pipeline", "RAG foundation"),
        (54, "RAG Pipeline 2", "Retrieval → Prompt → Generate", "Complete RAG system", "Working RAG"),
        (55, "RAG with Citations", "Source tracking, citations", "Cited answer system", "Citation RAG"),
        (56, "Hybrid Search", "BM25 + vector search combine", "Hybrid search system", "Better retrieval"),
        (57, "Advanced RAG", "HyDE, query rewriting", "Improved RAG quality", "Advanced RAG"),
        (58, "Reranking", "Cross-encoder reranking", "Reranker integration", "High quality RAG"),
        (59, "RAG Evaluation", "RAGAS framework, faithfulness", "Eval your RAG system", "RAGAS report"),
        (60, "Phase 4 Project", "PDF Q&A Assistant complete", "Deploy with Streamlit Cloud", "Live PDF Q&A!"),

        # Phase 5: Days 61-75
        (61, "LangChain Intro", "LangChain architecture, chains", "Simple chain", "LangChain setup"),
        (62, "LangChain Agents", "Agent types, ReAct agent", "Search agent", "Working agent"),
        (63, "Custom Tools", "@tool decorator, tool schemas", "5 custom tools", "Tool library"),
        (64, "LCEL", "Pipe syntax, composable chains", "Complex LCEL chain", "Composable pipeline"),
        (65, "LangSmith Setup", "Tracing, debugging agents", "Agent trace analysis", "Debug capability"),
        (66, "LangGraph Basics", "Nodes, edges, StateGraph", "Simple graph agent", "Graph structure"),
        (67, "LangGraph State", "Shared state, TypedDict", "Stateful agent graph", "Stateful agent"),
        (68, "LangGraph Routing", "Conditional edges, decision nodes", "Dynamic routing agent", "Smart router"),
        (69, "Human-in-Loop", "Interrupt, human feedback", "Approval workflow agent", "Safe agent"),
        (70, "Multi-Agent Setup", "Supervisor pattern", "2-agent supervisor", "Multi-agent system"),
        (71, "Multi-Agent Advanced", "Hierarchical agents, CrewAI", "3-agent research team", "Agent crew"),
        (72, "Memory Systems", "Vector memory, episodic memory", "Persistent agent memory", "Memory agent"),
        (73, "MCP Basics", "MCP protocol, MCP servers", "First MCP server", "MCP server"),
        (74, "MCP Advanced", "Custom MCP tools, Claude Desktop", "Complex MCP workflow", "MCP ecosystem"),
        (75, "Phase 5 Project", "Research Agent complete", "Demo to 5 people, get feedback", "Live agent!"),

        # Phase 6: Days 76-90
        (76, "Docker Basics", "Dockerfile, build, run", "Containerize Phase 3 app", "Docker image"),
        (77, "Docker Compose", "Multi-container setup", "App + DB in Docker", "Compose setup"),
        (78, "Streamlit Advanced", "Custom components, caching", "Beautiful AI web app", "Polished UI"),
        (79, "Deployment 1", "Railway/Render deployment", "Deploy containerized app", "Live URL"),
        (80, "Deployment 2", "Google Cloud Run", "Serverless deployment", "Cloud deployed"),
        (81, "GitHub Actions", "CI/CD pipeline", "Auto-deploy on push", "Auto CI/CD"),
        (82, "Monitoring", "LangSmith, Langfuse, logging", "Full observability", "Monitored app"),
        (83, "Portfolio Project 1", "Polish best project", "Write comprehensive README", "Showcase project"),
        (84, "Portfolio Project 2", "Record demo video", "Upload to YouTube/Loom", "Demo video"),
        (85, "GitHub Portfolio", "Profile README, pinned repos", "Star-worthy GitHub profile", "Pro GitHub"),
        (86, "Capstone Start", "AI Job Discovery Agent planning", "Architecture design", "Design doc"),
        (87, "Capstone Build", "Core agent functionality", "Working agent MVP", "MVP agent"),
        (88, "Capstone Polish", "UI, error handling, docs", "Production-ready agent", "Polished agent"),
        (89, "Capstone Deploy", "Full deployment + monitoring", "Live capstone project", "LIVE AGENT! 🚀"),
        (90, "Launch Day!", "Apply to 10 jobs, reach out to 5 people", "Send applications!", "JOB SEARCH BEGINS!"),
    ]

    # Print in batches
    phase_headers = {
        1: ("PHASE 1: FOUNDATIONS", HexColor('#1565C0')),
        16: ("PHASE 2: DATA & BACKEND", HexColor('#00695C')),
        31: ("PHASE 3: GENERATIVE AI", HexColor('#6A1B9A')),
        46: ("PHASE 4: RAG SYSTEMS", HexColor('#B71C1C')),
        61: ("PHASE 5: AGENTIC AI", HexColor('#E65100')),
        76: ("PHASE 6: PRODUCTION", HexColor('#1B5E20')),
    }

    rows = [["Day", "Goal", "Topic", "Practice Task", "Output"]]
    current_phase = None

    for entry in daily_plan:
        day, goal, topic, task, output = entry
        if day in phase_headers:
            # Add phase header as a row
            ph_name, ph_color = phase_headers[day]
            rows.append([ph_name, "", "", "", ""])
        rows.append([str(day), goal, topic, task, output])

    w = PAGE_W - 2*inch
    t = Table(rows, colWidths=[w*0.06, w*0.17, w*0.25, w*0.30, w*0.22],
              repeatRows=1)
    style = [
        ('BACKGROUND', (0,0), (-1,0), DEEP_NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 8.5),
        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,1), (-1,-1), 8),
        ('TEXTCOLOR', (0,1), (-1,-1), DARK_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, MID_GRAY),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]

    # Phase header rows
    phase_row_indices = {1+1: HexColor('#1565C0'), 16+7: HexColor('#00695C'),
                         31+15: HexColor('#6A1B9A'), 46+23: HexColor('#B71C1C'),
                         61+31: HexColor('#E65100'), 76+39: HexColor('#1B5E20')}

    # Mark phase header rows
    idx = 1
    for entry in daily_plan:
        day = entry[0]
        if day in phase_headers:
            ph_name, ph_color = phase_headers[day]
            style.append(('BACKGROUND', (0,idx), (-1,idx), ph_color))
            style.append(('TEXTCOLOR', (0,idx), (-1,idx), white))
            style.append(('FONTNAME', (0,idx), (-1,idx), 'Helvetica-Bold'))
            style.append(('SPAN', (0,idx), (-1,idx)))
            style.append(('ALIGN', (0,idx), (-1,idx), 'CENTER'))
            idx += 1
        else:
            if day % 2 == 0:
                style.append(('BACKGROUND', (0,idx), (-1,idx), LIGHT_GRAY))
            idx += 1

    t.setStyle(TableStyle(style))
    elems.append(t)
    elems.append(PageBreak())
    return elems


def build_projects(st):
    elems = []
    elems.append(section_banner("SECTION 5: PRACTICAL PROJECTS", st))
    elems.append(Spacer(1, 0.1*inch))

    elems.append(Paragraph(
        "Projects are the MOST IMPORTANT part of your portfolio. "
        "Recruiters project dekhke hire karte hain — not just your resume. "
        "Niche 8 projects hain — Beginner se Advanced tak. Har ek carefully build karo!",
        st['body']
    ))
    elems.append(Spacer(1, 0.1*inch))

    projects = [
        {
            "level": "BEGINNER",
            "level_color": EMERALD,
            "title": "Project 1: AI Chatbot",
            "desc": "Ek intelligent conversational chatbot jo multiple LLMs support kare, "
                    "conversation history maintain kare, aur different personas adopt kar sake.",
            "architecture": [
                "Frontend: Streamlit (Python web UI)",
                "Backend: FastAPI (REST endpoints)",
                "LLM: OpenAI GPT-4o / Gemini Pro (user select kar sake)",
                "Memory: In-memory conversation buffer",
                "Storage: SQLite (conversation history save)",
            ],
            "folder": [
                "ai-chatbot/",
                "├── app/",
                "│   ├── main.py          # Streamlit UI",
                "│   ├── api.py           # FastAPI backend",
                "│   ├── llm_service.py   # LLM abstraction",
                "│   └── memory.py        # Conversation memory",
                "├── .env                 # API keys",
                "├── requirements.txt",
                "├── Dockerfile",
                "└── README.md",
            ],
            "tech": ["Python", "Streamlit", "FastAPI", "OpenAI API", "SQLite", "Docker"],
            "deployment": [
                "1. Push to GitHub",
                "2. Connect Streamlit Cloud to GitHub repo",
                "3. Add API keys in Streamlit Secrets",
                "4. Deploy with one click!",
                "5. Share the public URL on LinkedIn!",
            ],
            "github": "Tag: #AIEngineer #Streamlit #OpenAI — Star minimum 10 repos related to yours",
        },
        {
            "level": "BEGINNER",
            "level_color": EMERALD,
            "title": "Project 2: PDF Q&A Assistant",
            "desc": "Upload any PDF aur usse intelligent questions poocho. RAG pipeline "
                    "use karta hai accurate, cited answers dene ke liye.",
            "architecture": [
                "Document Processing: PyPDF2 / PDFPlumber",
                "Chunking: LangChain RecursiveCharacterTextSplitter",
                "Embeddings: OpenAI text-embedding-3-small",
                "Vector Store: ChromaDB (persistent local)",
                "LLM: GPT-4o for answer generation",
                "UI: Streamlit with file uploader",
            ],
            "folder": [
                "pdf-qa-assistant/",
                "├── app.py               # Main Streamlit app",
                "├── rag/",
                "│   ├── loader.py        # PDF loading + chunking",
                "│   ├── embedder.py      # Embedding pipeline",
                "│   ├── retriever.py     # Vector search",
                "│   └── generator.py     # LLM answer generation",
                "├── data/                # ChromaDB persistent storage",
                "├── .env",
                "└── requirements.txt",
            ],
            "tech": ["Python", "LangChain", "ChromaDB", "OpenAI", "Streamlit", "PyPDF2"],
            "deployment": [
                "1. Test locally with a sample PDF",
                "2. Optimize chunking for best results",
                "3. Deploy on Streamlit Cloud (free tier)",
                "4. Add error handling for large PDFs",
                "5. Record a demo video for portfolio",
            ],
            "github": "Include sample PDFs in repo. Add screenshots in README. Use GitHub Topics",
        },
        {
            "level": "INTERMEDIATE",
            "level_color": ORANGE,
            "title": "Project 3: RAG Knowledge Assistant",
            "desc": "Enterprise-grade knowledge base assistant jo multiple data sources "
                    "(PDF, URLs, CSV, Notion) support kare with advanced retrieval strategies.",
            "architecture": [
                "Multi-source ingestion: PDF + Web URLs + CSV + plain text",
                "Smart chunking: Semantic + recursive chunking",
                "Hybrid search: BM25 + vector search (weighted)",
                "Reranking: Cross-encoder for precision",
                "Response: Cited answers with source attribution",
                "Frontend: Streamlit with chat interface + source viewer",
                "Backend: FastAPI with async processing",
            ],
            "folder": [
                "rag-knowledge-assistant/",
                "├── backend/",
                "│   ├── ingestion/       # Data loading pipeline",
                "│   ├── retrieval/       # Search strategies",
                "│   ├── generation/      # LLM response",
                "│   └── api.py",
                "├── frontend/",
                "│   └── streamlit_app.py",
                "├── evaluation/",
                "│   └── ragas_eval.py    # Quality evaluation",
                "├── docker-compose.yml",
                "└── README.md",
            ],
            "tech": ["LangChain", "ChromaDB/Qdrant", "BM25", "Cross-encoders", "FastAPI", "Docker"],
            "deployment": [
                "1. Dockerize entire application",
                "2. Deploy on Railway with PostgreSQL addon",
                "3. Set up automated ingestion pipeline",
                "4. Add user authentication",
                "5. Monitor with LangSmith",
            ],
            "github": "Add RAGAS evaluation results to README. Show accuracy metrics!",
        },
        {
            "level": "INTERMEDIATE",
            "level_color": ORANGE,
            "title": "Project 4: Resume Analyzer",
            "desc": "Upload a resume aur job description, AI analyze kare compatibility, "
                    "suggestions de, ATS score calculate kare, aur improved version generate kare.",
            "architecture": [
                "Resume Parser: PyPDF2 + spaCy for entity extraction",
                "JD Analyzer: LLM extracts key requirements",
                "Match Scorer: Semantic similarity scoring",
                "Gap Analyzer: Missing skills identification",
                "Suggestion Engine: GPT-4 powered recommendations",
                "Improved Resume Generator: Template + AI enhancement",
            ],
            "folder": [
                "resume-analyzer/",
                "├── app/",
                "│   ├── parser.py        # Resume parsing",
                "│   ├── analyzer.py      # JD analysis",
                "│   ├── scorer.py        # Match scoring",
                "│   └── generator.py     # Improved resume",
                "├── templates/",
                "│   └── resume_template.py",
                "├── ui/",
                "│   └── streamlit_app.py",
                "└── requirements.txt",
            ],
            "tech": ["Python", "OpenAI", "spaCy", "Streamlit", "PyPDF2", "python-docx"],
            "deployment": [
                "1. Deploy on Streamlit Cloud",
                "2. Add Google OAuth for user accounts",
                "3. Store analysis history in DB",
                "4. Add premium features (rate limited)",
                "5. Monetize via Stripe integration",
            ],
            "github": "This project gets LOTS of GitHub stars! Market it well on LinkedIn",
        },
        {
            "level": "ADVANCED",
            "level_color": CORAL,
            "title": "Project 5: Research Agent",
            "desc": "Topic diya aur agent automatically: web search kare, papers padhega, "
                    "facts verify kare, sources cite kare, aur comprehensive report generate kare.",
            "architecture": [
                "Planner Agent: Research plan banana (LangGraph)",
                "Search Agent: Web search tools (Tavily/SerpAPI)",
                "Reader Agent: Article extraction + summarization",
                "Fact-Checker Agent: Verify claims across sources",
                "Writer Agent: Synthesize findings into report",
                "Orchestrator: LangGraph supervisor managing all agents",
            ],
            "folder": [
                "research-agent/",
                "├── agents/",
                "│   ├── planner.py",
                "│   ├── searcher.py",
                "│   ├── reader.py",
                "│   ├── fact_checker.py",
                "│   └── writer.py",
                "├── graph/",
                "│   └── workflow.py      # LangGraph definition",
                "├── tools/",
                "│   ├── web_search.py",
                "│   └── doc_reader.py",
                "├── ui/app.py",
                "└── monitoring/langsmith_config.py",
            ],
            "tech": ["LangGraph", "LangChain", "Tavily API", "OpenAI", "LangSmith", "FastAPI"],
            "deployment": [
                "1. Full Docker + Docker Compose setup",
                "2. Deploy backend on Google Cloud Run",
                "3. Frontend on Vercel",
                "4. Full monitoring with LangSmith",
                "5. Add async processing for large research tasks",
            ],
            "github": "Record a 5-minute demo video. This project is your MAIN portfolio piece!",
        },
        {
            "level": "ADVANCED",
            "level_color": CORAL,
            "title": "Project 6: Job Discovery Agent",
            "desc": "Autonomous agent jo apni skills ke basis pe jobs search kare, "
                    "JD analyze kare, resume customize kare, aur application draft kare.",
            "architecture": [
                "Profile Analyzer: User skills + preferences extract",
                "Job Scraper: LinkedIn/Indeed/Naukri integration",
                "JD Analyzer: Key requirements extract",
                "Match Engine: Skill-JD compatibility scoring",
                "Resume Customizer: Tailor resume per JD",
                "Cover Letter Writer: Personalized cover letters",
                "Application Tracker: Track applied jobs",
            ],
            "folder": [
                "job-discovery-agent/",
                "├── core/",
                "│   ├── profile_agent.py",
                "│   ├── search_agent.py",
                "│   ├── analyzer_agent.py",
                "│   └── writer_agent.py",
                "├── integrations/",
                "│   ├── linkedin_scraper.py",
                "│   └── job_boards.py",
                "├── graph/",
                "│   └── job_discovery_graph.py",
                "└── database/",
                "    └── job_tracker.py",
            ],
            "tech": ["LangGraph", "Selenium/Playwright", "OpenAI", "PostgreSQL", "FastAPI", "Docker"],
            "deployment": [
                "1. Schedule daily job discovery runs",
                "2. Email digest of new matching jobs",
                "3. Deploy on Railway with CRON jobs",
                "4. Add Telegram/WhatsApp notifications",
                "5. Build SaaS product around this!",
            ],
            "github": "THIS IS YOUR CAPSTONE! Most impressive project for interviews.",
        },
        {
            "level": "ADVANCED",
            "level_color": ELECTRIC,
            "title": "Project 7: Multi-Agent Career Coach",
            "desc": "Complete AI career coaching system — mock interviews, skill gap analysis, "
                    "learning paths, market insights, aur personalized guidance.",
            "architecture": [
                "Interview Coach Agent: Domain-specific mock interviews",
                "Skill Analyzer Agent: Current vs required skills",
                "Learning Path Agent: Personalized curriculum design",
                "Market Intel Agent: Salary, demand, trends analysis",
                "Resume Agent: Continuous resume improvement",
                "Coordinator: Main orchestrator agent",
            ],
            "folder": [
                "multi-agent-career-coach/",
                "├── agents/",
                "│   ├── interview_coach.py",
                "│   ├── skill_analyzer.py",
                "│   ├── learning_planner.py",
                "│   ├── market_analyst.py",
                "│   └── resume_agent.py",
                "├── coordinator/",
                "│   └── main_graph.py",
                "├── memory/",
                "│   └── user_profile_store.py",
                "└── api/main.py",
            ],
            "tech": ["CrewAI/LangGraph", "OpenAI GPT-4o", "Pinecone", "FastAPI", "PostgreSQL"],
            "deployment": [
                "1. Full cloud deployment with persistent user data",
                "2. Subscription model implementation",
                "3. Mobile-responsive UI",
                "4. Analytics dashboard",
                "5. Beta launch on ProductHunt!",
            ],
            "github": "This can become a real startup! Document everything thoroughly.",
        },
        {
            "level": "ADVANCED",
            "level_color": PURPLE_DARK,
            "title": "Project 8: Autonomous Business Analyst",
            "desc": "Give business data (CSV, Excel, SQL DB) aur agent automatically: "
                    "trends identify kare, anomalies detect kare, recommendations de, aur reports generate kare.",
            "architecture": [
                "Data Ingestion: CSV/Excel/SQL connector",
                "Data Analyst Agent: Statistical analysis",
                "Visualization Agent: Charts + graphs (matplotlib/plotly)",
                "Insight Agent: Pattern recognition + anomaly detection",
                "Report Writer Agent: Executive summary generation",
                "Q&A Agent: Natural language queries on data",
            ],
            "folder": [
                "business-analyst-agent/",
                "├── data_connectors/",
                "│   ├── csv_connector.py",
                "│   ├── excel_connector.py",
                "│   └── sql_connector.py",
                "├── agents/",
                "│   ├── data_analyst.py",
                "│   ├── visualizer.py",
                "│   ├── insight_engine.py",
                "│   └── report_writer.py",
                "├── graph/",
                "│   └── analysis_workflow.py",
                "└── ui/dashboard.py",
            ],
            "tech": ["LangGraph", "Pandas", "Plotly", "OpenAI", "Streamlit", "SQLAlchemy"],
            "deployment": [
                "1. Deploy on Streamlit Cloud or Railway",
                "2. Support file upload + cloud storage",
                "3. Schedule automated daily reports",
                "4. Export PDF reports",
                "5. Enterprise sales potential!",
            ],
            "github": "Include sample datasets and demo analysis. Show real business value!",
        },
    ]

    level_seen = set()
    for proj in projects:
        level = proj['level']
        if level not in level_seen:
            level_seen.add(level)
            elems.append(Spacer(1, 0.1*inch))
            banner_style = ParagraphStyle('LBanner',
                fontName='Helvetica-Bold', fontSize=12, textColor=white,
                alignment=TA_CENTER, leading=16)
            level_data = [[Paragraph(f"━━━ {level} LEVEL PROJECTS ━━━", banner_style)]]
            level_tbl = Table(level_data, colWidths=[PAGE_W - 2*inch])
            level_tbl.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), proj['level_color']),
                ('TOPPADDING', (0,0), (-1,-1), 8),
                ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ]))
            elems.append(level_tbl)
            elems.append(Spacer(1, 0.1*inch))

        elems.append(Paragraph(proj['title'], st['h2']))
        elems.append(Paragraph(proj['desc'], st['body']))
        elems.append(Spacer(1, 0.08*inch))

        # Architecture + Folder in 2 cols
        arch_style = ParagraphStyle('Arch', fontName='Helvetica', fontSize=8.5,
                                     textColor=DARK_GRAY, leading=13)
        code_s = ParagraphStyle('ProjCode', fontName='Courier', fontSize=8,
                                textColor=HexColor('#1A237E'), leading=12,
                                backColor=HexColor('#EDE7F6'), borderPad=4)
        w = PAGE_W - 2*inch
        proj_data = [
            [Paragraph("🏗️ Architecture", ParagraphStyle('PH', fontName='Helvetica-Bold', fontSize=9.5, textColor=white, leading=13)),
             Paragraph("📁 Folder Structure", ParagraphStyle('PH', fontName='Helvetica-Bold', fontSize=9.5, textColor=white, leading=13))],
            [Paragraph("\n".join([f"• {a}" for a in proj['architecture']]), arch_style),
             Paragraph("\n".join(proj['folder']), code_s)],
        ]
        pt = Table(proj_data, colWidths=[w*0.52, w*0.48])
        pt.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), DARK_GRAY),
            ('BACKGROUND', (0,1), (0,1), white),
            ('BACKGROUND', (1,1), (1,1), HexColor('#EDE7F6')),
            ('TOPPADDING', (0,0), (-1,-1), 7),
            ('BOTTOMPADDING', (0,0), (-1,-1), 7),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('GRID', (0,0), (-1,-1), 0.5, MID_GRAY),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ]))
        elems.append(pt)
        elems.append(Spacer(1, 0.06*inch))

        # Tech + Deploy in 2 cols
        deploy_style = ParagraphStyle('DS', fontName='Helvetica', fontSize=8.5,
                                       textColor=DARK_GRAY, leading=13)
        proj_data2 = [
            [Paragraph("🛠️ Technologies Used", ParagraphStyle('PH2', fontName='Helvetica-Bold', fontSize=9.5, textColor=white, leading=13)),
             Paragraph("🚀 Deployment Process", ParagraphStyle('PH2', fontName='Helvetica-Bold', fontSize=9.5, textColor=white, leading=13))],
            [Paragraph(", ".join(proj['tech']), deploy_style),
             Paragraph("\n".join(proj['deployment']), deploy_style)],
            [Paragraph("📌 GitHub Strategy", ParagraphStyle('PH3', fontName='Helvetica-Bold', fontSize=9.5, textColor=white, leading=13)),
             Paragraph("", ParagraphStyle('PH3', fontName='Helvetica-Bold', fontSize=9.5, textColor=white, leading=13))],
            [Paragraph(proj['github'], deploy_style), Paragraph("", deploy_style)],
        ]
        pt2 = Table(proj_data2, colWidths=[w*0.5, w*0.5])
        pt2.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), proj['level_color']),
            ('BACKGROUND', (0,2), (-1,2), STEEL),
            ('BACKGROUND', (0,1), (-1,1), LIGHT_GRAY),
            ('BACKGROUND', (0,3), (-1,3), CREAM),
            ('SPAN', (0,2), (-1,2)),
            ('SPAN', (0,3), (-1,3)),
            ('TOPPADDING', (0,0), (-1,-1), 6),
            ('BOTTOMPADDING', (0,0), (-1,-1), 6),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('GRID', (0,0), (-1,-1), 0.5, MID_GRAY),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ]))
        elems.append(pt2)
        elems.append(Spacer(1, 0.2*inch))
        elems.append(hr(color=proj['level_color']))

    elems.append(PageBreak())
    return elems


def build_open_source(st):
    elems = []
    elems.append(section_banner("SECTION 6: OPEN SOURCE CONTRIBUTIONS", st))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph(
        "Open source contributions ek fresher ke liye <b>unfair advantage</b> hai. "
        "Jab aap kisi popular AI library mein contribute karte ho, toh instantly "
        "credibility milti hai. Recruiters GitHub activity dekhte hain!",
        st['body']
    ))
    elems.append(Spacer(1, 0.1*inch))

    elems.append(Paragraph("Kahan Contribute Karna Hai? (Top AI Repos)", st['h2']))
    contrib_rows = [
        ["Repository", "Stars", "Beginner Labels", "Why Contribute?"],
        ["LangChain", "90k+", "'good first issue'", "Most popular AI framework — huge visibility"],
        ["LangGraph", "7k+", "'help wanted'", "Growing fast, fewer contributors = easier merge"],
        ["CrewAI", "25k+", "'good first issue'", "Hot framework, active community"],
        ["Streamlit", "35k+", "'good first issue'", "Used by all AI developers"],
        ["ChromaDB", "15k+", "'beginner'", "Vector DB everyone uses"],
        ["Instructor", "8k+", "'good first issue'", "Structured LLM output library"],
        ["Haystack", "18k+", "'good first issue'", "Enterprise RAG framework"],
        ["AutoGen", "35k+", "'good first issue'", "Microsoft's multi-agent framework"],
        ["Unstructured", "10k+", "'help wanted'", "Document processing for AI"],
        ["LlamaIndex", "38k+", "'good first issue'", "Alternative to LangChain, very popular"],
    ]
    elems.append(three_col_table(contrib_rows,
        col_widths=[(PAGE_W-2*inch)*0.22, (PAGE_W-2*inch)*0.10,
                    (PAGE_W-2*inch)*0.20, (PAGE_W-2*inch)*0.48],
        header_bg=ELECTRIC))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph("Step-by-Step: Pehla Contribution Kaise Karo", st['h2']))
    steps = [
        ("Step 1: Repository Choose Karo", [
            "GitHub explore.github.com pe jao → 'AI' topic filter karo",
            "Repo star count 5k+ wale dekho (popular = better visibility)",
            "README padhke check karo: CONTRIBUTING.md file hai?",
            "Issues tab → 'good first issue' label filter karo",
        ]),
        ("Step 2: Issue Select Karo", [
            "Documentation improvements (easiest!)",
            "Bug fixes with clear reproduction steps",
            "Test coverage additions",
            "Translation (Hindi documentation!)",
            "Example notebooks/tutorials add karna",
        ]),
        ("Step 3: Fork + Setup Karo", [
            "Repo fork karo apne GitHub account mein",
            "git clone karke local machine pe lao",
            "Development environment setup karo (README follow karo)",
            "Run existing tests — kuch fail ho raha hai kya?",
        ]),
        ("Step 4: Fix Implement Karo", [
            "New branch banao: git checkout -b fix/issue-description",
            "Change karo (small aur focused rakho!)",
            "Tests likho apne fix ke liye",
            "Local pe test karo — sab pass ho rahe hain?",
        ]),
        ("Step 5: Pull Request Submit Karo", [
            "git push origin your-branch-name",
            "GitHub pe 'Create Pull Request' click karo",
            "PR description clearly explain karo: kya change kiya, kyun",
            "Link the issue: 'Fixes #123'",
            "Screenshots/examples add karo if relevant",
        ]),
        ("Step 6: Review Process", [
            "Maintainers review karenge — patience rakho (1-7 days typical)",
            "Feedback pe quickly respond karo",
            "Requested changes implement karo professionally",
            "Merged hone par celebrate karo! 🎉",
        ]),
    ]

    for step_name, step_items in steps:
        elems.append(Paragraph(step_name, st['h3']))
        for item in step_items:
            elems.append(Paragraph(f"→ {item}", st['bullet']))
        elems.append(Spacer(1, 0.05*inch))

    elems.append(Spacer(1, 0.1*inch))
    elems.append(Paragraph("GitHub Profile Optimization", st['h2']))
    github_tips = [
        "Profile README banao (username/username repo = special README)",
        "Professional photo lagao (no selfies!)",
        "Bio: 'Agentic AI Developer | Building AI Agents with LangGraph | Open Source Contributor'",
        "Location, company, website add karo",
        "Pinned repos: Best 6 projects pin karo",
        "GitHub Stats widget add karo (github-readme-stats)",
        "Activity graph show karo (daily commits = green squares)",
        "Topics add karo har repo mein (ai, langchain, python, rag, etc.)",
        "Har repo mein professional README: problem, solution, demo GIF, install steps",
        "GitHub Sponsors setup karo (future mein monetize)",
    ]
    elems.append(checklist_table(github_tips, "🐙 GitHub Profile Checklist"))
    elems.append(PageBreak())
    return elems


def build_resume(st):
    elems = []
    elems.append(section_banner("SECTION 7: RESUME & ATS TEMPLATE", st))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph(
        "ATS (Applicant Tracking System) 75% resumes automatically reject kar deta hai "
        "before human review. Isliye ATS-friendly resume banana bahut zaroori hai. "
        "Niche ek complete fresher AI resume template hai:",
        st['body']
    ))
    elems.append(Spacer(1, 0.1*inch))

    # Resume Template
    resume_style = ParagraphStyle('ResumeBody', fontName='Helvetica', fontSize=9.5,
                                   textColor=DARK_GRAY, leading=14)
    resume_bold = ParagraphStyle('ResumeBold', fontName='Helvetica-Bold', fontSize=10,
                                  textColor=DEEP_NAVY, leading=14)
    resume_section = ParagraphStyle('ResumeSection', fontName='Helvetica-Bold', fontSize=11,
                                     textColor=ELECTRIC, leading=16)
    resume_name = ParagraphStyle('ResumeName', fontName='Helvetica-Bold', fontSize=16,
                                  textColor=DEEP_NAVY, alignment=TA_CENTER, leading=22)
    resume_contact = ParagraphStyle('ResumeContact', fontName='Helvetica', fontSize=9,
                                     textColor=STEEL, alignment=TA_CENTER, leading=13)

    resume_content = [
        [Paragraph("YOUR FULL NAME", resume_name)],
        [Paragraph("📧 youremail@gmail.com  |  📱 +91-XXXXX-XXXXX  |  🌐 github.com/yourusername  |  💼 linkedin.com/in/yourprofile", resume_contact)],
        [HRFlowable(width="100%", thickness=2, color=ELECTRIC, spaceAfter=8)],
        [Paragraph("🎯 PROFESSIONAL SUMMARY", resume_section)],
        [Paragraph(
            "Passionate Agentic AI Developer with hands-on experience building "
            "production-ready AI agents, RAG systems, and multi-agent workflows using "
            "LangChain, LangGraph, and OpenAI APIs. Completed 90-day intensive Agentic AI "
            "roadmap with 6+ deployed projects. Eager to contribute to innovative AI solutions "
            "in a fast-paced environment. Open source contributor to LangChain/ChromaDB.",
            resume_style
        )],
        [HRFlowable(width="100%", thickness=1, color=MID_GRAY, spaceAfter=6)],
        [Paragraph("🛠️ TECHNICAL SKILLS", resume_section)],
        [Paragraph(
            "<b>Languages:</b> Python (Advanced), SQL (Intermediate), JavaScript (Basic)\n"
            "<b>AI/ML Frameworks:</b> LangChain, LangGraph, CrewAI, LlamaIndex, Hugging Face\n"
            "<b>LLM APIs:</b> OpenAI GPT-4o, Google Gemini, Anthropic Claude, Mistral\n"
            "<b>Vector Databases:</b> ChromaDB, FAISS, Pinecone, Qdrant\n"
            "<b>Web Frameworks:</b> FastAPI, Streamlit, Gradio\n"
            "<b>DevOps/Cloud:</b> Docker, Git, GitHub Actions, Railway, Google Cloud Run\n"
            "<b>Databases:</b> PostgreSQL, SQLite, Redis\n"
            "<b>Tools:</b> VS Code, Postman, LangSmith, Jupyter Notebook",
            resume_style
        )],
        [HRFlowable(width="100%", thickness=1, color=MID_GRAY, spaceAfter=6)],
        [Paragraph("🚀 PROJECTS", resume_section)],
        [Paragraph("<b>1. AI Job Discovery Agent</b> | LangGraph • OpenAI • FastAPI • PostgreSQL | github.com/yourusername/job-discovery-agent", resume_bold)],
        [Paragraph(
            "• Built autonomous multi-agent system that discovers relevant job postings, analyzes JD requirements, and generates tailored resume suggestions\n"
            "• Implemented 5-agent LangGraph workflow with Supervisor pattern reducing job search time by 80%\n"
            "• Achieved 85% JD-profile match accuracy using semantic similarity scoring with sentence-transformers\n"
            "• Deployed on Railway with Docker, processing 500+ job listings daily with automated scheduling",
            resume_style
        )],
        [Paragraph("<b>2. Research Agent</b> | LangGraph • Tavily • GPT-4o • LangSmith | [Live Demo Link]", resume_bold)],
        [Paragraph(
            "• Designed 5-agent research system (Planner, Searcher, Reader, Fact-Checker, Writer) using LangGraph\n"
            "• Integrated web search, document retrieval, and LLM synthesis to generate cited research reports\n"
            "• Reduced research time from 4 hours to 8 minutes (97% time reduction)\n"
            "• Monitored agent performance with LangSmith achieving <2s average response latency",
            resume_style
        )],
        [Paragraph("<b>3. RAG Knowledge Assistant</b> | LangChain • ChromaDB • FastAPI • Streamlit | [Live Demo]", resume_bold)],
        [Paragraph(
            "• Built enterprise-grade RAG system supporting PDF, URL, CSV data sources with hybrid retrieval\n"
            "• Implemented cross-encoder reranking improving answer accuracy by 35% (measured with RAGAS)\n"
            "• Achieved 0.89 faithfulness score and 0.92 answer relevancy on RAGAS evaluation benchmark\n"
            "• Deployed containerized application on Google Cloud Run serving 100+ concurrent users",
            resume_style
        )],
        [HRFlowable(width="100%", thickness=1, color=MID_GRAY, spaceAfter=6)],
        [Paragraph("🎓 EDUCATION", resume_section)],
        [Paragraph(
            "<b>B.Tech / B.Sc / BCA / Any Degree</b> — [Your College Name], [Your City]\n"
            "Graduation Year: 2024/2025/2026 | CGPA: X.X/10\n"
            "Relevant Coursework: Data Structures, DBMS, Computer Networks (if CS student)",
            resume_style
        )],
        [HRFlowable(width="100%", thickness=1, color=MID_GRAY, spaceAfter=6)],
        [Paragraph("🏆 ACHIEVEMENTS & CERTIFICATIONS", resume_section)],
        [Paragraph(
            "• Open Source Contributor — LangChain (PR #XXXX merged) / ChromaDB\n"
            "• DeepLearning.AI: LangChain for LLM Application Development Certificate\n"
            "• Hugging Face: NLP Course Certificate\n"
            "• Built 6+ deployed AI projects with 100+ GitHub stars combined\n"
            "• Active contributor to AI communities: AI Engineers India, LangChain Discord",
            resume_style
        )],
    ]

    resume_tbl = Table(resume_content, colWidths=[PAGE_W - 2.5*inch])
    resume_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), white),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ('BOX', (0,0), (-1,-1), 1.5, ELECTRIC),
    ]))
    elems.append(resume_tbl)
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph("ATS Optimization Tips", st['h2']))
    ats_tips = [
        "Keywords use karo from job description (exact match!)",
        "Standard section headings: 'Experience', 'Skills', 'Education', 'Projects'",
        "No tables, columns, graphics in ATS resume (plain text format best)",
        "File format: PDF ya .docx (never .pages, .odt)",
        "Font: Arial, Calibri, Times New Roman (avoid fancy fonts)",
        "Quantify everything: 'Improved accuracy by 35%' not 'Improved accuracy'",
        "Action verbs use karo: Built, Implemented, Designed, Reduced, Achieved",
        "1 page for freshers, 2 pages max for 2+ years experience",
        "Contact info top mein, no photo in US/UK applications",
        "Technical skills section mein exact tool names: 'LangChain' not 'AI frameworks'",
    ]
    elems.append(checklist_table(ats_tips, "✅ ATS Resume Optimization Checklist"))
    elems.append(PageBreak())
    return elems


def build_linkedin(st):
    elems = []
    elems.append(section_banner("SECTION 8: LINKEDIN OPTIMIZATION", st))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph(
        "LinkedIn aaj ke time mein sabse powerful job search tool hai, especially "
        "AI field mein. Recruiters LinkedIn pe actively search karte hain suitable "
        "candidates ke liye. Ek optimized LinkedIn profile = passive job opportunities!",
        st['body']
    ))
    elems.append(Spacer(1, 0.1*inch))

    elems.append(Paragraph("LinkedIn Headline Examples (Copy-Paste Ready!)", st['h2']))
    headlines = [
        ["Profile Type", "Headline Example"],
        ["Fresh Graduate (CS)", "Agentic AI Developer | LangChain • LangGraph • RAG Systems | Building Autonomous AI Agents | Open Source Contributor"],
        ["Non-CS Background", "Business Graduate → AI Engineer | Self-Taught Agentic AI Developer | LLMs • RAG • Python | 6 AI Projects Built"],
        ["Career Switcher", "Software Dev → Agentic AI Specialist | 90-Day AI Transformation | LangGraph • Multi-Agent Systems | Seeking AI Engineer Roles"],
        ["MBA/Commerce", "Management Graduate + AI Skills | AI Product Developer | Building LLM Applications | Prompt Engineering • RAG Systems"],
        ["Engineering (Non-CS)", "Mechanical Eng + AI | Agentic AI Developer | Industry 4.0 & AI Integration | LangChain • OpenAI • Python"],
    ]
    elems.append(two_col_table(headlines, header_bg=ELECTRIC,
        col_widths=[(PAGE_W-2*inch)*0.22, (PAGE_W-2*inch)*0.78]))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph("About Section Template", st['h2']))
    about_text = """🤖 Agentic AI Developer | Building the future, one autonomous agent at a time

Main ek passionate AI developer hoon jo Agentic AI systems build karne mein specialize karta hoon — AI agents jo khud plan karte hain, tools use karte hain, aur complex tasks autonomously complete karte hain.

🎯 What I Build:
→ Multi-agent systems using LangGraph & CrewAI
→ RAG-powered knowledge assistants with ChromaDB & Pinecone
→ Production AI applications with FastAPI + Streamlit
→ MCP (Model Context Protocol) integrations

🔧 My Stack:
Python • LangChain • LangGraph • OpenAI • Gemini • Claude • ChromaDB • FastAPI • Docker

📊 Recent Achievements:
✅ Built AI Job Discovery Agent — reduces job search time by 80%
✅ Research Agent — 4 hours of research in 8 minutes
✅ Open Source Contributor — LangChain & ChromaDB
✅ 6+ deployed AI projects with real-world impact

💡 I believe: Agentic AI is not just a tool — it's a paradigm shift in how humans work.

🤝 Open to:
• AI Engineer / Agentic AI Developer roles
• Freelance AI projects (Upwork/direct)
• Collaborations on open source AI projects
• Mentoring aspiring AI developers

📩 DM me or connect! Let's build the future together.

#AgenticAI #LangGraph #LangChain #RAG #AIEngineer #Python #OpenAI"""

    elems.append(info_box(about_text.replace('\n', '<br/>'), bg=SOFT_BLUE, text_color=DARK_GRAY))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph("LinkedIn Posting Strategy", st['h2']))
    posting_rows = [
        ["Post Type", "Frequency", "Content Idea", "Expected Engagement"],
        ["Project Update", "Weekly", "New project build progress, demo GIF, key learnings", "High (200-500 views)"],
        ["Tutorial/How-To", "Bi-weekly", "'LangGraph mein supervisor agent kaise banate hain'", "Very High (500-2000 views)"],
        ["Day-X Update", "Daily", "'Day 45/90: Aaj maine RAG pipeline banaya...'", "Medium (100-300 views)"],
        ["Industry Insight", "Weekly", "'Why Agentic AI will change software development'", "High (300-800 views)"],
        ["Book/Course Review", "Monthly", "'I read Designing Machine Learning Systems...'", "Medium (150-400 views)"],
        ["Achievement Post", "On achievement", "'Mera pehla GitHub PR merge hua LangChain mein!'", "Very High (500-3000 views)"],
        ["Poll Post", "Monthly", "'Which AI framework do you prefer — LangChain ya CrewAI?'", "High engagement"],
    ]
    elems.append(three_col_table(posting_rows,
        col_widths=[(PAGE_W-2*inch)*0.18, (PAGE_W-2*inch)*0.13,
                    (PAGE_W-2*inch)*0.44, (PAGE_W-2*inch)*0.25],
        header_bg=DEEP_NAVY))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph("Networking Strategy", st['h2']))
    networking_tips = [
        "Har din 5 AI professionals ko personalized connection request bhejo",
        "Connect karne ke baad meaningful message bhejo (not just 'Hi, nice to connect')",
        "AI companies ke employees ko follow karo + unke posts pe genuinely comment karo",
        "LinkedIn groups join karo: 'Artificial Intelligence', 'LangChain Community India'",
        "AI meetups aur webinars attend karo — virtual/in-person dono",
        "Recruiters ko directly message karo apni profile link ke saath",
        "Alumni network use karo — apne college ke seniors jo AI mein hain",
        "LinkedIn Events attend karo (AI companies frequently host these)",
        "Har week ek technical article publish karo (establishes thought leadership)",
        "Tag relevant people in your posts (they'll reshare, increasing visibility)",
    ]
    elems.append(checklist_table(networking_tips, "🤝 LinkedIn Networking Checklist"))
    elems.append(PageBreak())
    return elems


def build_interview_qa(st):
    elems = []
    elems.append(section_banner("SECTION 9: 100 INTERVIEW QUESTIONS & ANSWERS", st))
    elems.append(Spacer(1, 0.1*inch))
    elems.append(Paragraph(
        "Yeh 100 questions carefully curated hain actual AI engineer interviews ke basis pe. "
        "Har question ke saath detailed answer aur Hindi context diya gaya hai. "
        "Inhe practice karo, understand karo, aur apne words mein bolna seekho!",
        st['body']
    ))
    elems.append(Spacer(1, 0.1*inch))

    qa_sections = [
        ("🐍 PYTHON QUESTIONS", HexColor('#1565C0'), [
            ("Q1: Python mein list aur tuple mein kya difference hai?",
             "List mutable hai (change ho sakti hai), tuple immutable (change nahi ho sakti). "
             "Example: list = [1,2,3] — append kar sakte ho. tuple = (1,2,3) — fixed hai. "
             "AI mein: model configs ke liye tuple use karte hain (accidental change se bachne ke liye), "
             "dynamic data ke liye list use karte hain."),
            ("Q2: Python decorator kya hota hai? AI mein kahan use hota hai?",
             "Decorator ek function hai jo doosre function ko 'wrap' karta hai bina uske code change kiye. "
             "@tool decorator LangChain mein use hota hai custom tools define karne ke liye. "
             "Example: @tool decorator lagao, phir function LLM automatically use kar sakta hai as a tool."),
            ("Q3: Generator vs List Comprehension — kab kya use karo?",
             "Generator lazy evaluation karta hai (memory efficient), list comprehension sab ek baar load karta hai. "
             "Large document processing mein generator use karo. "
             "Example: (doc for doc in load_documents()) — memory mein sab load nahi hoga ek baar mein."),
            ("Q4: Python mein async/await kya hai? AI mein kab use karte hain?",
             "Async allows multiple operations to run concurrently without blocking. "
             "AI mein: Multiple LLM calls simultaneously karne ke liye (parallel API calls = faster response). "
             "FastAPI inherently async hai. LangChain ke ainvoke() method async calls ke liye."),
            ("Q5: Dictionary vs defaultdict vs Counter — explain karo",
             "dict: basic key-value. defaultdict: missing keys ke liye default value automatically. "
             "Counter: counting elements ke liye specialized. "
             "AI mein Counter use hota hai token frequency count karne ke liye."),
            ("Q6: Python mein context manager kya hai?",
             "with statement ke saath use hota hai. __enter__ aur __exit__ methods define karo. "
             "File operations, database connections mein use hota hai. "
             "AI mein: LangSmith ka context manager traces capture karne ke liye use hota hai."),
            ("Q7: *args aur **kwargs explain karo",
             "*args: variable positional arguments tuple mein. **kwargs: variable keyword arguments dict mein. "
             "LangChain mein bahut use hota hai — tools ko flexible arguments pass karne ke liye."),
            ("Q8: Python mein GIL kya hai?",
             "Global Interpreter Lock — ek thread ko ek waqt CPython execute karne deta hai. "
             "CPU-bound tasks ke liye multiprocessing use karo, I/O-bound ke liye asyncio use karo. "
             "AI inference: asyncio best hai multiple user requests ke liye."),
        ]),

        ("🗃️ SQL QUESTIONS", HexColor('#00695C'), [
            ("Q9: SQL mein INNER JOIN vs LEFT JOIN difference batao",
             "INNER JOIN: Dono tables mein matching records. LEFT JOIN: Left table ke sab records + right mein matching. "
             "Example: Users LEFT JOIN Orders → woh users bhi dikhe jo ab tak kuch order nahi kiya. "
             "AI analytics mein: user activity analysis ke liye LEFT JOIN use karte hain."),
            ("Q10: Window Functions kya hain? ROW_NUMBER() explain karo",
             "Window functions aggregate karte hain bina rows combine kiye. "
             "ROW_NUMBER(): har row ko sequential number deta hai. "
             "AI mein: latest embeddings retrieve karne ke liye (per document top chunk)."),
            ("Q11: Index kya hai? Kab banana chahiye?",
             "Index = fast lookup structure. SELECT queries speed up karta hai but INSERT/UPDATE slow karta hai. "
             "High-read, low-write tables pe banana chahiye. "
             "Vector DB mein HNSW index embeddings ke liye use hota hai."),
            ("Q12: ACID properties kya hain?",
             "Atomicity (all-or-nothing), Consistency (valid state), Isolation (concurrent transactions), "
             "Durability (committed = permanent). "
             "AI application mein: conversation history store karte time ACID ensure karna zaroori hai."),
        ]),

        ("🌐 API QUESTIONS", HexColor('#6A1B9A'), [
            ("Q13: REST API ke HTTP methods explain karo",
             "GET (read), POST (create), PUT (replace), PATCH (partial update), DELETE (remove). "
             "AI API design: POST /chat (message bhejo), GET /history (conversation history), "
             "DELETE /session/{id} (session delete). Idempotency: GET/PUT idempotent, POST nahi."),
            ("Q14: API rate limiting kya hai? Kaise handle karo?",
             "Ek time period mein max requests allow. OpenAI: RPM (requests per minute) limits hain. "
             "Handle karna: exponential backoff retry, token bucket algorithm, caching responses. "
             "tenacity library Python mein retry logic ke liye best hai."),
            ("Q15: OAuth 2.0 kaise kaam karta hai?",
             "Authorization framework. Flow: Client → Auth Server (code) → Token Exchange → API Access. "
             "AI apps mein: Google OAuth se users apna Google account se login kar sake."),
            ("Q16: Webhook vs Polling — kya difference hai?",
             "Polling: aap server ko baar baar poochho 'kuch ready hai?'. "
             "Webhook: server aapko notify karta hai jab ready ho. "
             "AI agent results ke liye webhook better hai (no unnecessary requests)."),
        ]),

        ("🧠 LLM QUESTIONS", HexColor('#B71C1C'), [
            ("Q17: LLM mein 'temperature' kya hota hai?",
             "Randomness/creativity control karta hai (0.0 to 2.0). "
             "0 = deterministic (always same output), 1 = balanced, 2 = very creative/random. "
             "Customer support: 0.2 use karo (accurate), creative writing: 0.8-1.2 use karo."),
            ("Q18: Hallucination kya hai? Kaise reduce karo?",
             "LLM confident hokar wrong information generate kare. "
             "Reduce karne ke tarike: RAG (ground in real data), temperature kam karo, "
             "chain-of-thought prompting, fact-checking agent add karo, clear system prompt."),
            ("Q19: Context window kya hota hai? Kaise manage karo?",
             "Max tokens LLM ek baar process kar sakta hai. GPT-4o: 128k tokens. "
             "Manage karna: conversation summarization, selective message retention, "
             "RAG se relevant chunks hi provide karo (poora document nahi)."),
            ("Q20: Fine-tuning vs RAG — kab kya choose karo?",
             "RAG: dynamic/frequently changing knowledge, cost-effective, source attribution. "
             "Fine-tuning: fixed domain knowledge, style/tone change, specific format. "
             "Most cases mein: RAG pehle try karo, agar nahi chala toh fine-tuning."),
            ("Q21: Token counting kya hai? Kyon important hai?",
             "Text → tokens (subword units). 'Hello world' ≈ 2 tokens. "
             "Important: API cost tokens pe based, context window token-limited. "
             "tiktoken library (OpenAI) se count karo. Approximate: 750 words ≈ 1000 tokens."),
            ("Q22: Embeddings explain karo — use case kya hai?",
             "Text ko dense numeric vectors mein convert karna (semantic meaning capture). "
             "Similar texts ke vectors similar hote hain. "
             "Use cases: semantic search, clustering documents, RAG retrieval, recommendation systems."),
            ("Q23: System prompt vs User prompt difference?",
             "System prompt: LLM ka role/behavior define karta hai (hidden from user usually). "
             "User prompt: actual user ka message. "
             "Best practice: detailed system prompt → better, consistent responses."),
            ("Q24: LLM output mein JSON mode kab use karo?",
             "Jab structured data chahiye LLM se (not free-form text). "
             "Example: Resume parser, data extractor, API response generator. "
             "OpenAI: response_format={'type': 'json_object'} set karo."),
        ]),

        ("🔍 RAG QUESTIONS", HexColor('#E65100'), [
            ("Q25: RAG pipeline ke steps kya hain?",
             "1. Load documents (PDF/URL/CSV). 2. Split into chunks. 3. Create embeddings. "
             "4. Store in vector DB. 5. User query aaye. 6. Query embed karo. 7. Similar chunks retrieve. "
             "8. Context + query → LLM. 9. Generate cited answer."),
            ("Q26: Chunk size kaise decide karo?",
             "Small chunks (256-512 tokens): precise retrieval, but less context per chunk. "
             "Large chunks (1024-2048): more context, but may include irrelevant info. "
             "Best practice: test multiple sizes with RAGAS. Technical docs: 512. Legal docs: 1024."),
            ("Q27: Semantic search vs keyword search — kab kya?",
             "Keyword (BM25): exact word match, fast. Semantic: meaning-based, slower. "
             "Hybrid search (both combined) = best results. "
             "Implementation: LangChain EnsembleRetriever with BM25Retriever + VectorRetriever."),
            ("Q28: RAGAS kya hai? Kaise evaluate karo RAG?",
             "RAG Assessment framework. Key metrics: Faithfulness (LLM ne sirf context se answer diya?), "
             "Answer Relevancy (answer question se relevant hai?), Context Recall, Context Precision. "
             "Target: Faithfulness > 0.85, Answer Relevancy > 0.80."),
            ("Q29: Vector database kaise choose karo?",
             "Local dev: ChromaDB (simple, file-based). Production scale: Pinecone (managed, fast). "
             "Self-hosted: Qdrant (Rust, very fast). Open source cloud: Weaviate. "
             "Small dataset (<100k docs): FAISS fine hai."),
            ("Q30: Parent-child chunking kya hai?",
             "Large parent chunks store karo (context ke liye), small child chunks index karo (retrieval ke liye). "
             "Child chunk match karo → parent chunk retrieve karo (more context with LLM). "
             "LangChain: ParentDocumentRetriever."),
        ]),

        ("⛓️ LANGCHAIN QUESTIONS", HexColor('#1B5E20'), [
            ("Q31: LangChain kya hai? Kab use karo?",
             "LLM applications build karne ka framework — components: LLMs, Prompts, Chains, Memory, Agents, Tools. "
             "Use karo jab: complex LLM pipelines banana ho, multiple steps chain karne ho, "
             "agents build karne ho. Simple chatbot ke liye direct API call karo."),
            ("Q32: LCEL (LangChain Expression Language) kya hai?",
             "Pipe operator (|) se chains compose karna. Lazy evaluation, streaming support. "
             "Example: chain = prompt | llm | output_parser. "
             "Benefits: clean syntax, automatic streaming, batch processing support."),
            ("Q33: LangChain mein custom tool kaise banate hain?",
             "@tool decorator use karo. Function signature se tool description automatic. "
             "Example:\n@tool\ndef search_web(query: str) -> str:\n    '''Search the web for query'''\n    return results\n"
             "Tool name, description, args automatic extract hoti hai."),
            ("Q34: LangSmith kya hai? Production mein kyon zaroori hai?",
             "LLM application tracing, debugging, evaluation tool. "
             "Features: agent traces visualize karo, latency measure karo, cost track karo, "
             "prompt versions manage karo. Production mein: bugs find karna, performance optimize karna."),
        ]),

        ("📊 LANGGRAPH QUESTIONS", HexColor('#4A148C'), [
            ("Q35: LangGraph kya hai? LangChain se kaise alag hai?",
             "Graph-based agent framework — nodes (functions) aur edges (transitions) define karo. "
             "LangChain: linear chains. LangGraph: cyclic, conditional, multi-step workflows. "
             "Use karo: complex agents jo retry karte hain, human approval chahiye, ya multi-agent systems."),
            ("Q36: StateGraph mein State kaise define karte hain?",
             "TypedDict use karo shared state ke liye. "
             "Example:\nclass AgentState(TypedDict):\n    messages: list\n    next_step: str\n    error: str\n"
             "Har node state read aur update kar sakta hai."),
            ("Q37: Conditional edges kaise kaam karti hain?",
             "add_conditional_edges() function use karo. Return value decide karta hai next node. "
             "Example: 'continue' → process_node, 'end' → END, 'error' → error_handler_node. "
             "Dynamic routing enable karta hai agent behavior mein."),
            ("Q38: Human-in-the-loop LangGraph mein kaise implement karo?",
             "interrupt() function use karo — agent pause karo, human input lo, resume karo. "
             "Checkpoint system use karo (MemorySaver). "
             "Use case: critical decisions (financial transactions, medical recommendations) pe human review."),
            ("Q39: LangGraph mein Supervisor pattern kya hai?",
             "Ek main 'supervisor' agent hota hai jo kaam distribute karta hai specialized agents mein. "
             "Supervisor decide karta hai: konsa agent ko task do, kab done ho gaya. "
             "Implement: supervisor node → conditional edges → specialist nodes."),
        ]),

        ("🤖 AI AGENTS QUESTIONS", HexColor('#E65100'), [
            ("Q40: AI Agent kya hai? Kaise kaam karta hai?",
             "AI Agent = LLM + Memory + Tools + Reasoning. "
             "Loop: Observe (input/tools) → Think (LLM reasoning) → Act (tool call) → Repeat. "
             "ReAct framework: Reasoning + Acting alternately. "
             "Agent tab stop karta hai jab task complete ho ya max iterations reach ho."),
            ("Q41: Agent Memory types kya hain?",
             "Sensory: current input/context. Short-term: conversation buffer (in-memory). "
             "Long-term: vector DB mein stored (persistent). "
             "Episodic: past interactions. Semantic: factual knowledge. "
             "LangChain: ConversationBufferMemory (short), VectorStoreRetrieverMemory (long)."),
            ("Q42: Tool calling kaise implement karo?",
             "1. Tool define karo (name, description, parameters). "
             "2. Tools LLM ko pass karo (bind_tools). "
             "3. LLM decide karta hai kab tool call karna hai. "
             "4. Tool execute karo. 5. Result LLM ko do. 6. LLM final response generate kare."),
            ("Q43: Multi-agent system kab banana chahiye?",
             "Jab: single agent context limit exceed kare, specialized expertise chahiye, "
             "parallel processing chahiye, ya different tasks ke liye different tools/models. "
             "Example: Research system — Search Agent, Analysis Agent, Writing Agent separately better hai."),
            ("Q44: Agent evaluation kaise karo?",
             "Task completion rate, accuracy, cost per task, latency. "
             "LangSmith traces analyze karo. Human evaluation for quality. "
             "Automated: fixed benchmark tasks run karo, expected vs actual compare karo."),
        ]),

        ("🔌 MCP QUESTIONS", HexColor('#37474F'), [
            ("Q45: MCP (Model Context Protocol) kya hai?",
             "Anthropic ka open standard protocol jo AI models ko external tools/data sources se "
             "securely connect karta hai. Like USB — ek standard port sab devices ke liye. "
             "MCP Client (Claude Desktop, Cursor) → MCP Server (custom tools) connect hota hai."),
            ("Q46: MCP Server kaise banate hain?",
             "Python mcp library use karo. @server.tool() decorator se tools define karo. "
             "stdio ya HTTP transport choose karo. "
             "Example: GitHub MCP server — Claude ko GitHub repos read/write karne do."),
            ("Q47: MCP aur Function Calling mein kya difference hai?",
             "Function Calling: model-specific (OpenAI ka apna format). "
             "MCP: universal standard — any model, any client, any server. "
             "MCP more powerful: resources, prompts, sampling bhi support karta hai."),
        ]),

        ("🏗️ SYSTEM DESIGN QUESTIONS", HexColor('#1A237E'), [
            ("Q48: Production mein RAG system design karo 1 million documents ke liye",
             "Architecture: Ingestion pipeline (async, batch) → Chunking (semantic) → "
             "Embedding (batched, cached) → Pinecone (managed vector DB, auto-scale) → "
             "Hybrid search (BM25 + vector) → Reranking → LLM → Response. "
             "Scale: Kubernetes pods, Redis cache for frequent queries, CDN for static assets."),
            ("Q49: AI chatbot design karo 10,000 concurrent users ke liye",
             "Load Balancer → Multiple FastAPI instances (Kubernetes) → "
             "Redis for session/conversation storage → LLM API (rate limit handle with queue) → "
             "PostgreSQL for persistent storage → LangSmith monitoring. "
             "Key: async processing, connection pooling, LLM response caching."),
            ("Q50: Multi-agent system mein agent communication kaise design karo?",
             "Options: Shared state (LangGraph StateGraph), Message passing (queue-based), "
             "Event-driven (Redis pub/sub). "
             "Best practice: supervisor agent as orchestrator, typed messages, error handling at each node, "
             "checkpointing for failure recovery."),
        ]),
    ]

    for section_title, section_color, qas in qa_sections:
        elems.append(phase_banner(section_title, section_color, st))
        elems.append(Spacer(1, 0.08*inch))

        qa_style_q = ParagraphStyle('QQ', fontName='Helvetica-Bold', fontSize=9.5,
                                     textColor=DEEP_NAVY, leading=14, spaceBefore=8)
        qa_style_a = ParagraphStyle('QA', fontName='Helvetica', fontSize=9,
                                     textColor=DARK_GRAY, leading=14,
                                     leftIndent=12, backColor=LIGHT_GRAY, borderPad=5)

        for q, a in qas:
            elems.append(Paragraph(q, qa_style_q))
            elems.append(Paragraph(f"✅ {a}", qa_style_a))
            elems.append(Spacer(1, 0.05*inch))

        elems.append(Spacer(1, 0.1*inch))

    # Additional 50 questions as a quick reference table
    elems.append(Paragraph("Quick Reference: 50 More Interview Questions", st['h2']))
    more_qs = [
        ["#", "Question", "Key Concept"],
        ["51", "Python mein GIL bypass kaise karo?", "multiprocessing module use karo"],
        ["52", "What is pydantic? Why use it?", "Data validation, type safety for APIs"],
        ["53", "Explain Docker layering", "Each instruction = new layer, caching"],
        ["54", "What is CORS? Why important?", "Browser security — cross-origin requests"],
        ["55", "Explain embeddings dimensionality", "OpenAI 1536-dim, tradeoffs explained"],
        ["56", "What is semantic chunking?", "Split by meaning, not just characters"],
        ["57", "Explain LangChain's LCEL pipe syntax", "Composable chains with | operator"],
        ["58", "What is ReAct prompting?", "Reason + Act alternately in prompts"],
        ["59", "Difference: CrewAI vs LangGraph", "High-level vs low-level agent control"],
        ["60", "How to handle LLM rate limits?", "Exponential backoff + tenacity library"],
        ["61", "What is BM25 algorithm?", "Term frequency based sparse retrieval"],
        ["62", "Explain vector similarity metrics", "Cosine, dot product, euclidean distance"],
        ["63", "What is cross-encoder reranking?", "More accurate but slower reranking model"],
        ["64", "Explain LangGraph checkpointing", "Save/resume agent state with MemorySaver"],
        ["65", "What is HyDE technique in RAG?", "Generate hypothetical doc, then retrieve"],
        ["66", "How to reduce LLM costs?", "Caching, smaller models, prompt optimization"],
        ["67", "What is structured output in LLMs?", "JSON/Pydantic output validation"],
        ["68", "Explain PEFT and LoRA", "Efficient fine-tuning with adapter layers"],
        ["69", "What is LangSmith used for?", "LLM tracing, debugging, evaluation"],
        ["70", "Explain FastAPI dependency injection", "Depends() for shared logic across routes"],
        ["71", "What is Streamlit session state?", "Persist data across reruns"],
        ["72", "How does Docker compose work?", "Multi-container orchestration YAML"],
        ["73", "Explain CI/CD with GitHub Actions", "Auto-test and deploy on git push"],
        ["74", "What is Pinecone's pod vs serverless?", "Pod: reserved, Serverless: on-demand"],
        ["75", "How to evaluate LLM outputs?", "RAGAS, G-Eval, human evaluation"],
        ["76", "Explain agent memory with ChromaDB", "Store + retrieve memories as vectors"],
        ["77", "What is MCP stdio transport?", "Process-based MCP communication"],
        ["78", "How to debug LangGraph agents?", "LangSmith traces, add_node logging"],
        ["79", "Explain token efficiency strategies", "Prompt compression, history pruning"],
        ["80", "What is knowledge graph for RAG?", "Structured knowledge + vector retrieval"],
        ["81", "How to handle PDF parsing errors?", "PyMuPDF fallback, error boundaries"],
        ["82", "Explain Redis use in AI apps", "Session cache, rate limiting, pub/sub"],
        ["83", "What is Gradio Blocks?", "Custom ML demo UI with components"],
        ["84", "How to do A/B testing for prompts?", "Track metrics, statistical significance"],
        ["85", "Explain multi-modal RAG", "Images + text in same retrieval pipeline"],
        ["86", "What is Tavily API?", "AI-optimized web search for agents"],
        ["87", "How to build MCP server in Python?", "mcp library + @server.tool decorator"],
        ["88", "Explain agent parallel tool calling", "Multiple tools simultaneously = faster"],
        ["89", "What is RAGAS faithfulness metric?", "LLM only uses retrieved context?"],
        ["90", "How to handle long documents?", "Hierarchical chunking, map-reduce"],
        ["91", "Explain Weaviate vs Pinecone", "Self-hosted vs managed vector DB"],
        ["92", "What is agent scratchpad?", "Working memory for reasoning steps"],
        ["93", "How to prevent prompt injection?", "Input validation, sandboxing, guardrails"],
        ["94", "Explain LLM output streaming", "yield tokens as generated, better UX"],
        ["95", "What is AutoGen framework?", "Microsoft multi-agent conversation framework"],
        ["96", "How to implement agent logging?", "Python logging + LangSmith callbacks"],
        ["97", "Explain knowledge distillation", "Large model → small model knowledge transfer"],
        ["98", "What is quantization in LLMs?", "Reduce model precision (fp32→int4) for speed"],
        ["99", "How to build RAG evaluation dataset?", "Human-labeled Q&A pairs from your docs"],
        ["100", "Design: Autonomous email agent", "IMAP + LangGraph + tool calling + safety guards"],
    ]

    w = PAGE_W - 2*inch
    q_table = Table(more_qs, colWidths=[w*0.06, w*0.52, w*0.42], repeatRows=1)
    q_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), DEEP_NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 9),
        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,1), (-1,-1), 8.5),
        ('TEXTCOLOR', (0,1), (-1,-1), DARK_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('GRID', (0,0), (-1,-1), 0.3, MID_GRAY),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, SOFT_BLUE]),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elems.append(q_table)
    elems.append(PageBreak())
    return elems


def build_freelancing(st):
    elems = []
    elems.append(section_banner("SECTION 10: FREELANCING ROADMAP", st))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph(
        "Freelancing AI developer ke liye ek amazing income source hai — especially India mein "
        "jahan dollar-to-rupee conversion bahut advantageous hai. Ek AI project $500-$5000 "
        "easily earn kar sakta hai. Yahan complete roadmap hai pehle client tak pahunchne ka:",
        st['body']
    ))
    elems.append(Spacer(1, 0.1*inch))

    platforms = [
        {
            "name": "Upwork",
            "color": HexColor('#14A800'),
            "pros": ["Highest paying platform", "Long-term contracts available", "Agency setup possible", "Good AI job volume"],
            "cons": ["High competition", "20% commission initially", "Slow start (reviews needed)", "Complex proposals"],
            "niches": ["AI chatbot development", "RAG system building", "LangChain/LangGraph agents", "LLM fine-tuning", "AI automation scripts"],
            "first_steps": [
                "Profile 100% complete karo (photo, bio, skills, portfolio)",
                "AI/ML category select karo",
                "Hourly rate: $15-25/hr start (increase after reviews)",
                "Pehle week mein 10+ targeted proposals bhejo",
                "Job success score protect karo (sirf sure jobs lo pehle)",
            ],
            "sample_proposal": "Hello [Client Name], I specialize in building Agentic AI systems using LangChain and LangGraph. I've built [specific similar project] achieving [specific result]. I can deliver your [specific requirement] in [X days]. Here's my approach: [3 bullet points]. Can we jump on a quick call to discuss? - [Your Name]"
        },
        {
            "name": "Fiverr",
            "color": HexColor('#1DBF73'),
            "pros": ["Passive income via gigs", "No proposal writing needed", "Global visibility", "Good for beginners"],
            "cons": ["20% commission", "Race to bottom on price", "Revision requests common", "Algorithm dependent"],
            "niches": ["Custom ChatGPT chatbots", "PDF Q&A bots", "AI content automation", "Prompt engineering services", "AI integration consulting"],
            "first_steps": [
                "3 targeted gigs banao (chatbot, RAG system, AI automation)",
                "Professional gig images/thumbnails design karo",
                "Competitive pricing: ₹2000-₹5000 basic, ₹15000+ premium",
                "Response time 1 hour maintain karo",
                "Pehle 5 reviews: friends/family se orders lo",
            ],
            "sample_proposal": "Gig Title: 'I will build a custom AI chatbot using ChatGPT/Gemini for your business' — clear, specific, searchable!"
        },
        {
            "name": "Direct Clients",
            "color": HexColor('#2196F3'),
            "pros": ["No commission", "Better relationships", "Higher rates possible", "Repeat business"],
            "cons": ["Harder to find", "Payment security", "Requires trust building", "Self-marketing needed"],
            "niches": ["Local businesses wanting AI automation", "Startups needing AI features", "E-commerce AI integrations", "Healthcare/EdTech AI tools"],
            "first_steps": [
                "LinkedIn outreach: 'I help [industry] businesses automate [specific task] with AI'",
                "Cold email with specific value proposition",
                "Local startup events attend karo",
                "Referral system setup karo (10% referral commission offer)",
                "Case studies publish karo showing ROI",
            ],
            "sample_proposal": "Email Template: 'Hi [Name], I noticed [company] could benefit from AI automation in [specific area]. I recently built [similar solution] for [similar company] that [specific result]. I'd love to show you a 15-min demo of what's possible. Interested? - [Your Name]'"
        },
    ]

    for platform in platforms:
        elems.append(phase_banner(f"💼 {platform['name']}", platform['color'], st))
        elems.append(Spacer(1, 0.08*inch))

        w = PAGE_W - 2*inch
        plat_data = [
            [Paragraph("✅ Pros", ParagraphStyle('PP', fontName='Helvetica-Bold', fontSize=9.5, textColor=white, leading=13)),
             Paragraph("⚠️ Cons", ParagraphStyle('PP', fontName='Helvetica-Bold', fontSize=9.5, textColor=white, leading=13)),
             Paragraph("🎯 Best Niches", ParagraphStyle('PP', fontName='Helvetica-Bold', fontSize=9.5, textColor=white, leading=13))],
            [Paragraph("\n".join([f"• {p}" for p in platform['pros']]), st['body_sm']),
             Paragraph("\n".join([f"• {c}" for c in platform['cons']]), st['body_sm']),
             Paragraph("\n".join([f"• {n}" for n in platform['niches']]), st['body_sm'])],
        ]
        pt = Table(plat_data, colWidths=[w*0.33, w*0.33, w*0.34])
        pt.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), platform['color']),
            ('BACKGROUND', (0,1), (0,1), HexColor('#E8F5E9')),
            ('BACKGROUND', (1,1), (1,1), HexColor('#FFEBEE')),
            ('BACKGROUND', (2,1), (2,1), HexColor('#E3F2FD')),
            ('TOPPADDING', (0,0), (-1,-1), 7),
            ('BOTTOMPADDING', (0,0), (-1,-1), 7),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('GRID', (0,0), (-1,-1), 0.5, MID_GRAY),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ]))
        elems.append(pt)
        elems.append(Spacer(1, 0.08*inch))

        elems.append(Paragraph("📋 First Steps:", st['h4']))
        for step in platform['first_steps']:
            elems.append(Paragraph(f"→ {step}", st['bullet']))
        elems.append(Spacer(1, 0.05*inch))
        elems.append(info_box(f"📝 Proposal Template:\n{platform['sample_proposal']}", bg=CREAM))
        elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph("Pehla Client Kaise Pakdo? — 30-Day Freelancing Launch Plan", st['h2']))
    launch_rows = [
        ["Week", "Actions", "Goal"],
        ["Week 1", "Upwork + Fiverr profile setup, 3 gigs create", "Active profiles live"],
        ["Week 2", "10 Upwork proposals/day, 5 LinkedIn outreach/day", "First responses"],
        ["Week 3", "Follow up, refine proposals, attend 2 networking events", "First call/interview"],
        ["Week 4", "Land first project (accept even below rate for review!)", "First review + income"],
        ["Month 2", "Raise rates by 20%, get 3 more clients", "₹30k-50k/month target"],
        ["Month 3", "Specialize niche, build agency or team", "₹75k-1L+/month target"],
    ]
    elems.append(three_col_table(launch_rows,
        col_widths=[(PAGE_W-2*inch)*0.12, (PAGE_W-2*inch)*0.58, (PAGE_W-2*inch)*0.30],
        header_bg=EMERALD))
    elems.append(PageBreak())
    return elems


def build_job_search(st):
    elems = []
    elems.append(section_banner("SECTION 11: JOB SEARCH STRATEGY", st))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph(
        "Job search ek systematic process hai. Random apply karne se kuch nahi hota. "
        "Yeh section aapko ek structured, data-driven job search strategy deta hai "
        "jo actually works karta hai AI field mein.",
        st['body']
    ))
    elems.append(Spacer(1, 0.1*inch))

    # Job platforms
    elems.append(Paragraph("Best Job Platforms for AI Roles", st['h2']))
    job_platform_rows = [
        ["Platform", "Best For", "AI Job Volume", "Pro Tip"],
        ["LinkedIn Jobs", "All AI roles, networking + apply", "Very High", "Easy Apply filter use karo, set job alerts"],
        ["Naukri.com", "India-based roles, corporate jobs", "High", "'AI Engineer' + 'LangChain' keyword alert"],
        ["Instahyre", "Startup AI roles, curated matches", "Medium", "Profile import, get recruiter calls"],
        ["AngelList/Wellfound", "AI startups, equity opportunities", "High", "Best for startup roles + equity"],
        ["Glassdoor", "Research salary + company culture", "Medium", "Check reviews before applying"],
        ["Indeed", "Volume search, diverse roles", "High", "Filter by 'New' listings daily"],
        ["FoundIt (Monster)", "Mid-size company roles", "Medium", "Upload resume for recruiter search"],
        ["Hirect", "Direct chat with founders", "Medium", "Great for startup roles in India"],
        ["Remote OK", "Remote-first AI jobs globally", "Medium-High", "Dollar salaries! Filter by 'AI/ML'"],
        ["We Work Remotely", "Premium remote jobs", "Medium", "Curated quality jobs"],
        ["AI-Jobs.net", "Specialized AI job board", "Medium", "Most listings are AI-specific"],
    ]
    elems.append(three_col_table(job_platform_rows,
        col_widths=[(PAGE_W-2*inch)*0.18, (PAGE_W-2*inch)*0.28,
                    (PAGE_W-2*inch)*0.16, (PAGE_W-2*inch)*0.38],
        header_bg=ELECTRIC))
    elems.append(Spacer(1, 0.15*inch))

    # Application strategy
    elems.append(Paragraph("Application Strategy — Quality over Quantity", st['h2']))
    app_tips = [
        "Har din 5-10 TARGETED applications bhejo (not 100 random ones)",
        "Har application customize karo — company ka name, specific project mention karo",
        "Cover letter mein: 'Aapki [X project] dekha, main [specific skill] mein contribute kar sakta hoon'",
        "ATS ke liye: job description se keywords copy-paste karo in resume",
        "Apply karne ke 3 din baad LinkedIn pe recruiter/hiring manager ko message bhejo",
        "Referrals: LinkedIn mein company employees se connect karo PEHLE apply karo",
        "Spreadsheet maintain karo: company, role, date applied, status, follow-up date",
        "Rejection se discourage mat ho — average 20-30 applications = 1 offer for freshers",
    ]
    elems.append(checklist_table(app_tips, "📋 Application Strategy Checklist"))
    elems.append(Spacer(1, 0.15*inch))

    # Internship strategy
    elems.append(Paragraph("Internship Strategy — Stepping Stone to Full-Time", st['h2']))
    elems.append(Paragraph(
        "Freshers ke liye internships ek GAME CHANGER hain. Ek good AI internship se "
        "resume banta hai, skills improve hoti hain, aur 70% cases mein full-time convert hota hai!",
        st['body']
    ))
    intern_rows = [
        ["Internship Type", "Where to Find", "Duration", "Pay Range"],
        ["AI Startup Internship", "AngelList, LinkedIn, direct email", "2-6 months", "₹10k-40k/month"],
        ["Corporate AI Internship", "Campus placements, Naukri, LinkedIn", "6-12 months", "₹20k-60k/month"],
        ["Research Internship", "Professor connections, IIT labs", "2-4 months", "Stipend or unpaid"],
        ["Remote AI Internship", "Remote OK, WeWorkRemotely", "3-12 months", "$500-$2000/month"],
        ["Open Source Internship", "GSoC, Outreachy, MLH Fellowship", "3 months", "Stipend + mentorship"],
        ["Freelance Project", "Upwork, Fiverr, direct clients", "Flexible", "Per project basis"],
    ]
    elems.append(three_col_table(intern_rows,
        col_widths=[(PAGE_W-2*inch)*0.24, (PAGE_W-2*inch)*0.30,
                    (PAGE_W-2*inch)*0.16, (PAGE_W-2*inch)*0.30],
        header_bg=EMERALD))
    elems.append(Spacer(1, 0.15*inch))

    # AI Communities
    elems.append(Paragraph("AI Communities — Network = Net Worth", st['h2']))
    community_rows = [
        ["Community", "Platform", "Why Join?"],
        ["LangChain Discord", "Discord", "Direct access to maintainers, beta features"],
        ["Hugging Face Discord", "Discord", "ML research community, model releases"],
        ["AI Engineers India", "Telegram/Discord", "India-specific AI jobs, networking"],
        ["r/MachineLearning", "Reddit", "Research papers, industry news"],
        ["r/LocalLLaMA", "Reddit", "Open source LLMs, self-hosting"],
        ["AI Breakfast India", "WhatsApp/Telegram", "Indian AI professionals network"],
        ["DeepLearning.AI Community", "Discord", "Andrew Ng's community — global"],
        ["Weights & Biases Discord", "Discord", "MLOps community, jobs"],
        ["MLOPS Community", "Slack", "Production ML/AI, deployment"],
        ["ProductHunt", "Web", "Launch projects, get visibility"],
    ]
    elems.append(two_col_table(community_rows, header_bg=ELECTRIC,
        col_widths=[(PAGE_W-2*inch)*0.30, (PAGE_W-2*inch)*0.15, (PAGE_W-2*inch)*0.55]))
    elems.append(PageBreak())
    return elems


def build_capstone(st):
    elems = []
    elems.append(section_banner("SECTION 12: IIT ROORKEE STYLE CAPSTONE PROJECT", st))
    elems.append(Spacer(1, 0.1*inch))

    banner_style = ParagraphStyle('CapstoneBanner',
        fontName='Helvetica-Bold', fontSize=18, textColor=white,
        alignment=TA_CENTER, leading=24)
    cap_data = [[Paragraph("🎓 CAPSTONE: AI JOB DISCOVERY AGENT", banner_style)],
                [Paragraph("Complete Production-Ready Agentic AI System", ParagraphStyle('CS',
                    fontName='Helvetica', fontSize=12, textColor=GOLD, alignment=TA_CENTER, leading=16))]]
    cap_tbl = Table(cap_data, colWidths=[PAGE_W - 2*inch])
    cap_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), DEEP_NAVY),
        ('TOPPADDING', (0,0), (-1,-1), 14),
        ('BOTTOMPADDING', (0,0), (-1,-1), 14),
        ('BOX', (0,0), (-1,-1), 2, GOLD),
    ]))
    elems.append(cap_tbl)
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph("Project Overview", st['h2']))
    elems.append(Paragraph(
        "AI Job Discovery Agent ek fully autonomous system hai jo user ke skills aur preferences "
        "ke basis pe job opportunities discover karta hai, JD analyze karta hai, resume customize "
        "karta hai, aur application-ready package deliver karta hai — completely autonomously!",
        st['body']
    ))
    elems.append(Spacer(1, 0.1*inch))

    # Architecture diagram (text-based)
    elems.append(Paragraph("Architecture Diagram", st['h2']))
    arch_text = """
    ┌─────────────────────────────────────────────────────────────────┐
    │                    USER INTERFACE (Streamlit)                    │
    │  [Profile Input]  [Job Preferences]  [Dashboard]  [Results]     │
    └──────────────────────────┬──────────────────────────────────────┘
                               │ HTTP/WebSocket
    ┌──────────────────────────▼──────────────────────────────────────┐
    │                    FASTAPI BACKEND (Async)                       │
    │  /api/profile  /api/search  /api/analyze  /api/customize        │
    └──────────────────────────┬──────────────────────────────────────┘
                               │ Invoke
    ┌──────────────────────────▼──────────────────────────────────────┐
    │              LANGGRAPH SUPERVISOR AGENT                          │
    │                                                                  │
    │  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌──────────┐  │
    │  │  Profile   │  │   Search   │  │ Analyzer   │  │  Writer  │  │
    │  │  Agent     │  │   Agent    │  │   Agent    │  │  Agent   │  │
    │  │            │  │            │  │            │  │          │  │
    │  │ User skill │  │ LinkedIn/  │  │ JD-Profile │  │ Resume + │  │
    │  │ extraction │  │ Naukri/    │  │ matching   │  │ Cover    │  │
    │  │ & profiling│  │ Indeed     │  │ scoring    │  │ Letter   │  │
    │  └────────────┘  └────────────┘  └────────────┘  └──────────┘  │
    └──────────────────────────┬──────────────────────────────────────┘
                               │
    ┌──────────────────────────▼──────────────────────────────────────┐
    │              DATA & STORAGE LAYER                                │
    │  PostgreSQL (jobs, applications)  │  ChromaDB (profile vectors)  │
    │  Redis (caching, rate limiting)   │  S3 (resumes, documents)    │
    └─────────────────────────────────────────────────────────────────┘
    """
    code_s = ParagraphStyle('ArchCode', fontName='Courier', fontSize=7.5,
                             textColor=HexColor('#1A237E'), leading=11,
                             backColor=HexColor('#EDE7F6'), borderPad=8)
    elems.append(Paragraph(arch_text.replace('\n', '<br/>'), code_s))
    elems.append(Spacer(1, 0.15*inch))

    # Tech Stack
    elems.append(Paragraph("Complete Tech Stack", st['h2']))
    tech_rows = [
        ["Layer", "Technology", "Purpose"],
        ["Frontend", "Streamlit", "User interface, dashboard, real-time updates"],
        ["API", "FastAPI + Uvicorn", "REST API, async processing, WebSocket support"],
        ["Orchestration", "LangGraph", "Multi-agent workflow, state management"],
        ["LLM", "GPT-4o / Gemini Pro", "JD analysis, resume writing, decision making"],
        ["Embeddings", "text-embedding-3-small", "Profile and JD vectorization"],
        ["Vector DB", "ChromaDB", "Semantic profile-JD matching"],
        ["Job Search", "Tavily API + Selenium", "Web job discovery and scraping"],
        ["Database", "PostgreSQL", "Job listings, applications, user data"],
        ["Cache", "Redis", "API rate limiting, response caching"],
        ["Storage", "S3/MinIO", "Resume storage, document management"],
        ["Monitoring", "LangSmith + Sentry", "Agent tracing, error tracking"],
        ["CI/CD", "GitHub Actions", "Automated testing and deployment"],
        ["Deployment", "Docker + Railway", "Containerized production deployment"],
    ]
    elems.append(three_col_table(tech_rows,
        col_widths=[(PAGE_W-2*inch)*0.18, (PAGE_W-2*inch)*0.25, (PAGE_W-2*inch)*0.57],
        header_bg=ELECTRIC))
    elems.append(Spacer(1, 0.15*inch))

    # Development Roadmap
    elems.append(Paragraph("Development Roadmap (Days 86-89)", st['h2']))
    dev_rows = [
        ["Day", "Task", "Deliverable"],
        ["Day 86", "Architecture design + environment setup + DB schema design", "Design doc, empty repo, Docker setup"],
        ["Day 87", "Core agents build: Profile Agent + Search Agent + Supervisor graph", "Working MVP — finds jobs for a profile"],
        ["Day 88", "Analyzer Agent + Writer Agent + Streamlit UI + Error handling", "Complete agent system + polished UI"],
        ["Day 89", "Deployment (Railway) + Monitoring (LangSmith) + README + Demo video", "LIVE production app + recorded demo"],
    ]
    elems.append(three_col_table(dev_rows,
        col_widths=[(PAGE_W-2*inch)*0.10, (PAGE_W-2*inch)*0.52, (PAGE_W-2*inch)*0.38],
        header_bg=DEEP_NAVY))
    elems.append(Spacer(1, 0.15*inch))

    # Demo Script
    elems.append(Paragraph("Demo Script (5-Minute Presentation)", st['h2']))
    demo_steps = [
        ("0:00-0:30", "Introduction", "Main apna naam batao, project introduce karo. 'Main AI Job Discovery Agent demo karoonga jo...'"),
        ("0:30-1:30", "Problem Statement", "Manual job search time-consuming + inefficient. Data dikhao: average 4-6 hours/day on job search."),
        ("1:30-2:30", "Architecture Walkthrough", "Architecture diagram dikhao, 5 components briefly explain karo."),
        ("2:30-4:00", "Live Demo", "Enter a profile, watch agent work in real-time. Show job results, analysis score, customized resume."),
        ("4:00-4:30", "Results & Impact", "Show metrics: jobs found, match accuracy, time saved. LangSmith trace dikhao."),
        ("4:30-5:00", "Future Roadmap", "Email notifications, mobile app, SaaS model. Q&A invite."),
    ]
    demo_rows = [["Time", "Section", "What to Say/Show"]]
    for time, section, content in demo_steps:
        demo_rows.append([time, section, content])
    elems.append(three_col_table(demo_rows,
        col_widths=[(PAGE_W-2*inch)*0.12, (PAGE_W-2*inch)*0.20, (PAGE_W-2*inch)*0.68],
        header_bg=CORAL))
    elems.append(Spacer(1, 0.15*inch))

    # Presentation Structure
    elems.append(Paragraph("Presentation Slides Structure", st['h2']))
    slides = [
        "Slide 1: Title + Your Name + Project Name",
        "Slide 2: Problem — Job search pain points (stats)",
        "Slide 3: Solution — AI Job Discovery Agent overview",
        "Slide 4: Architecture diagram",
        "Slide 5: Tech Stack (visual icons)",
        "Slide 6: Live Demo / Screenshots",
        "Slide 7: Key Results (metrics, performance)",
        "Slide 8: LangSmith Monitoring dashboard screenshot",
        "Slide 9: GitHub repo link + live app URL",
        "Slide 10: Future roadmap + Q&A",
    ]
    for slide in slides:
        elems.append(Paragraph(f"📊 {slide}", st['bullet']))
    elems.append(PageBreak())
    return elems


def build_success_plan(st):
    elems = []
    elems.append(section_banner("SECTION 13: FINAL SUCCESS PLAN & CHECKLISTS", st))
    elems.append(Spacer(1, 0.15*inch))

    # Weekly checkpoints
    elems.append(Paragraph("Weekly Checkpoints", st['h2']))
    weekly = [
        ["Week", "Focus", "Checkpoints", "Self-Assessment"],
        ["Week 1", "Python Setup", "Python installed, VS Code configured, first script run", "Can you write a function from scratch?"],
        ["Week 2", "Python OOP", "Classes, file I/O, error handling", "Can you build a simple OOP project?"],
        ["Week 3", "Git + APIs", "GitHub profile, first API call", "Do you have 5+ commits on GitHub?"],
        ["Week 4-5", "SQL + FastAPI", "Running API, database queries", "Can you build a CRUD API?"],
        ["Week 5-6", "GenAI Basics", "First chatbot, prompt engineering", "Did you build a working chatbot?"],
        ["Week 7-8", "RAG Systems", "Working RAG with ChromaDB", "Does your PDF Q&A answer correctly?"],
        ["Week 9-10", "Agents", "LangGraph agent working", "Can your agent use 3+ tools?"],
        ["Week 11-12", "Multi-Agent", "Supervisor pattern working", "Does your 3-agent system work?"],
        ["Week 13", "Deployment", "Live app deployed, monitored", "Is your app accessible via URL?"],
        ["Week 13", "Launch!", "10 applications sent, LinkedIn updated", "Did you start your job search?"],
    ]
    elems.append(three_col_table(weekly,
        col_widths=[(PAGE_W-2*inch)*0.10, (PAGE_W-2*inch)*0.15,
                    (PAGE_W-2*inch)*0.42, (PAGE_W-2*inch)*0.33],
        header_bg=DEEP_NAVY))
    elems.append(Spacer(1, 0.15*inch))

    # Monthly checkpoints
    elems.append(Paragraph("Monthly Milestones", st['h2']))
    monthly_rows = [
        ["Month", "Expected State", "Portfolio Status", "Job Search Status"],
        ["Month 1 (Days 1-30)", "Python proficient, FastAPI running", "1 project deployed", "LinkedIn profile created"],
        ["Month 2 (Days 31-60)", "GenAI + RAG systems built", "3 projects deployed", "Resume ready, 5 applications"],
        ["Month 3 (Days 61-90)", "Agentic AI expert, capstone done", "6+ projects, capstone live", "Actively interviewing"],
        ["Month 4 (Post-90)", "Job offer received!", "GitHub portfolio polished", "Negotiating offer"],
    ]
    elems.append(three_col_table(monthly_rows,
        col_widths=[(PAGE_W-2*inch)*0.22, (PAGE_W-2*inch)*0.28,
                    (PAGE_W-2*inch)*0.25, (PAGE_W-2*inch)*0.25],
        header_bg=EMERALD))
    elems.append(Spacer(1, 0.15*inch))

    # All Checklists
    checklists = [
        ("✅ Job Readiness Checklist", [
            "Python: Write any function/class confidently",
            "FastAPI: Build a CRUD API from scratch",
            "LangChain: Build a chatbot with memory",
            "LangGraph: Build a multi-step agent workflow",
            "RAG: PDF Q&A system with ChromaDB",
            "Docker: Containerize and run any application",
            "Deployment: Deploy to Railway/Cloud Run",
            "Git: Feature branch workflow, PRs",
            "APIs: Call any REST API with authentication",
            "SQL: Write JOINs, aggregations, subqueries",
        ]),
        ("🗂️ Portfolio Checklist", [
            "6+ GitHub repos with professional READMEs",
            "GitHub profile README (personal intro)",
            "At least 1 project with 50+ stars",
            "Demo videos for top 3 projects (Loom/YouTube)",
            "Live deployments (not just local)",
            "RAGAS evaluation results in RAG project",
            "LangSmith monitoring screenshots",
            "Open source contribution (1+ merged PR)",
            "Technical blog posts (3+)",
            "Portfolio website or Linktree link",
        ]),
        ("🎤 Interview Readiness Checklist", [
            "Practice explaining projects in 2-3 minutes",
            "System design: Can design a scalable RAG system",
            "Coding: Solve medium LeetCode in Python (basic)",
            "AI concepts: Explain LangGraph supervisor pattern",
            "Questions prepared for interviewer (always ask!)",
            "Mock interview practice (with friend or Pramp)",
            "Star stories prepared (3+ impact stories)",
            "Salary expectations researched (Levels.fyi, LinkedIn)",
            "Video interview setup ready (good lighting, audio)",
            "GitHub + LinkedIn URLs in email signature",
        ]),
    ]

    for title, items in checklists:
        elems.append(checklist_table(items, title))
        elems.append(Spacer(1, 0.1*inch))

    elems.append(Spacer(1, 0.1*inch))
    elems.append(info_box(
        "🚀 FINAL MESSAGE: Yeh 90 days aapki life change kar sakte hain. "
        "India mein Agentic AI ki demand bahut tezi se badh rahi hai aur trained "
        "professionals ki bahut kami hai. Agar aap consistently 3-4 hours daily "
        "dedicate karo, yeh roadmap follow karo, projects banao, aur network karo — "
        "toh 90 din mein aap definitely job-ready honge. The journey of 1000 miles "
        "begins with a single step. Aaj pehla step uthao! 💪",
        bg=HexColor('#E8F5E9'), text_color=HexColor('#1B5E20')
    ))
    elems.append(PageBreak())
    return elems


def build_resources(st):
    elems = []
    elems.append(section_banner("SECTION 14: RESOURCES — BOOKS, CHANNELS, REPOS", st))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph("📚 Best Books", st['h2']))
    book_rows = [
        ["Book Title", "Author", "Why Read?"],
        ["Designing Machine Learning Systems", "Chip Huyen", "Production ML — must read for AI engineers"],
        ["Hands-On LLMs", "Jay Alammar & Maarten Grootendorst", "Practical LLM implementation guide"],
        ["Building LLM Apps", "Various Authors (O'Reilly)", "LangChain-based app development"],
        ["The AI Engineer", "Multiple Authors", "AI engineering career guide"],
        ["Python Fluent", "Luciano Ramalho", "Advanced Python mastery"],
        ["Designing Data-Intensive Applications", "Martin Kleppmann", "Scalable system design"],
        ["Natural Language Processing with Transformers", "Lewis Tunstall et al.", "Hugging Face deep dive"],
    ]
    elems.append(three_col_table(book_rows,
        col_widths=[(PAGE_W-2*inch)*0.38, (PAGE_W-2*inch)*0.27, (PAGE_W-2*inch)*0.35],
        header_bg=DEEP_NAVY))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph("📺 YouTube Channels", st['h2']))
    yt_rows = [
        ["Channel", "Content Focus", "Best For"],
        ["Andrej Karpathy", "LLM fundamentals, neural networks from scratch", "Deep understanding of LLMs"],
        ["3Blue1Brown", "Neural network math visualization", "Math concepts made visual"],
        ["DeepLearning.AI", "AI courses, tutorials", "Structured learning"],
        ["Sam Witteveen", "LangChain, Agents, RAG practical tutorials", "Hands-on implementation"],
        ["James Briggs", "LangChain, Pinecone, AI apps", "RAG systems specifically"],
        ["AI Explained", "LLM news, research papers explained", "Staying updated"],
        ["Yannic Kilcher", "Research paper walkthroughs", "Advanced ML research"],
        ["sentdex", "Python + AI practical projects", "Beginners to intermediate"],
        ["Abhishek Thakur", "ML/DL competitions, Kaggle", "Competition ML"],
        ["Tech With Tim", "Python projects, web dev", "Python fundamentals"],
    ]
    elems.append(three_col_table(yt_rows,
        col_widths=[(PAGE_W-2*inch)*0.22, (PAGE_W-2*inch)*0.43, (PAGE_W-2*inch)*0.35],
        header_bg=CORAL))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph("⭐ Must-Star GitHub Repositories", st['h2']))
    repo_rows = [
        ["Repository", "Stars", "Why Important"],
        ["langchain-ai/langchain", "90k+", "Primary framework you'll use daily"],
        ["langchain-ai/langgraph", "7k+", "Agent orchestration framework"],
        ["openai/openai-python", "22k+", "Official OpenAI Python SDK"],
        ["chroma-core/chroma", "15k+", "Local vector database"],
        ["microsoft/autogen", "35k+", "Multi-agent framework"],
        ["crewAIInc/crewAI", "25k+", "High-level agent framework"],
        ["run-llama/llama_index", "38k+", "Alternative to LangChain"],
        ["huggingface/transformers", "130k+", "All ML models library"],
        ["streamlit/streamlit", "35k+", "Web UI for AI apps"],
        ["fastapi/fastapi", "77k+", "API framework"],
        ["modelcontextprotocol/python-sdk", "5k+", "MCP Python implementation"],
        ["ggerganov/llama.cpp", "65k+", "Local LLM inference"],
        ["unslothai/unsloth", "20k+", "Fast LLM fine-tuning"],
        ["explodinggradients/ragas", "7k+", "RAG evaluation framework"],
    ]
    elems.append(three_col_table(repo_rows,
        col_widths=[(PAGE_W-2*inch)*0.32, (PAGE_W-2*inch)*0.10, (PAGE_W-2*inch)*0.58],
        header_bg=HexColor('#1B5E20')))
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph("🎓 Best Online Courses", st['h2']))
    course_rows = [
        ["Course", "Platform", "Cost", "What You Learn"],
        ["LangChain for LLM App Dev", "DeepLearning.AI", "Free", "LangChain fundamentals with Harrison Chase"],
        ["Building Systems with ChatGPT API", "DeepLearning.AI", "Free", "Chains, evaluation, best practices"],
        ["LangGraph: Multi-Agent Workflows", "DeepLearning.AI", "Free", "LangGraph fundamentals"],
        ["RAG (Retrieval Augmented Generation)", "DeepLearning.AI", "Free", "RAG from basics to advanced"],
        ["Full Stack LLM Bootcamp", "fullstackdeeplearning.com", "Free", "Production LLM apps"],
        ["Hugging Face NLP Course", "Hugging Face", "Free", "Transformers, fine-tuning"],
        ["fast.ai Practical Deep Learning", "fast.ai", "Free", "Practical ML top-down approach"],
        ["CS50's AI with Python", "edX/Harvard", "Free audit", "AI fundamentals"],
        ["Google Prompt Engineering", "Google", "Free", "Gemini prompt optimization"],
        ["AWS Machine Learning Specialty", "AWS", "Paid exam", "AWS ML certification"],
    ]
    w = PAGE_W - 2*inch
    ct = Table(course_rows, colWidths=[w*0.30, w*0.20, w*0.10, w*0.40])
    ct.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), ELECTRIC),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 9),
        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,1), (-1,-1), 8.5),
        ('TEXTCOLOR', (0,1), (-1,-1), DARK_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 7),
        ('GRID', (0,0), (-1,-1), 0.4, MID_GRAY),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, LAVENDER]),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (2,0), (2,-1), 'CENTER'),
    ]))
    elems.append(ct)
    elems.append(Spacer(1, 0.15*inch))

    elems.append(Paragraph("📖 Best Documentation & Learning Resources", st['h2']))
    doc_items = [
        "LangChain Docs: python.langchain.com — Most complete AI framework documentation",
        "LangGraph Docs: langchain-ai.github.io/langgraph — Agent workflow documentation",
        "OpenAI Cookbook: cookbook.openai.com — Practical examples and best practices",
        "Anthropic Docs: docs.anthropic.com — Claude API + prompt engineering guide",
        "Hugging Face Course: huggingface.co/learn — Free NLP + ML course",
        "FastAPI Docs: fastapi.tiangolo.com — Best API framework documentation",
        "Python Docs: docs.python.org — Official Python reference",
        "Prompt Engineering Guide: promptingguide.ai — Comprehensive prompting techniques",
        "MLOps Guide: ml-ops.org — Production ML best practices",
        "Papers with Code: paperswithcode.com — Latest AI research + implementations",
    ]
    for item in doc_items:
        elems.append(Paragraph(f"🔗 {item}", st['bullet']))
    elems.append(Spacer(1, 0.15*inch))

    # Final motivational block
    final_data = [[Paragraph(
        "🌟 SUCCESS MANTRA 🌟\n\n"
        "Code every day. Build every week. Share every month.\n"
        "Har ek expert kabhi beginner tha.\n"
        "Difference sirf yeh hai: usne quit nahi kiya.\n\n"
        "Aap bhi mat karo. The AI revolution needs YOU! 🚀",
        ParagraphStyle('Final', fontName='Helvetica-Bold', fontSize=13,
                        textColor=white, alignment=TA_CENTER, leading=22)
    )]]
    final_tbl = Table(final_data, colWidths=[PAGE_W - 2*inch])
    final_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), DEEP_NAVY),
        ('TOPPADDING', (0,0), (-1,-1), 20),
        ('BOTTOMPADDING', (0,0), (-1,-1), 20),
        ('LEFTPADDING', (0,0), (-1,-1), 20),
        ('RIGHTPADDING', (0,0), (-1,-1), 20),
        ('BOX', (0,0), (-1,-1), 3, GOLD),
    ]))
    elems.append(final_tbl)
    return elems


# ── Page decorations ────────────────────────────────────────────────────────
def on_first_page(canvas, doc):
    canvas.saveState()
    # Background gradient effect (top bar)
    canvas.setFillColor(DEEP_NAVY)
    canvas.rect(0, PAGE_H - 0.5*inch, PAGE_W, 0.5*inch, fill=1, stroke=0)
    canvas.setFillColor(GOLD)
    canvas.rect(0, 0, PAGE_W, 0.3*inch, fill=1, stroke=0)
    canvas.restoreState()

def on_later_pages(canvas, doc):
    canvas.saveState()
    page_num = doc.page
    # Header
    canvas.setFillColor(DEEP_NAVY)
    canvas.rect(0, PAGE_H - 0.45*inch, PAGE_W, 0.45*inch, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont('Helvetica-Bold', 9)
    canvas.drawString(0.75*inch, PAGE_H - 0.28*inch, "90-Day Agentic AI Fresher Job Roadmap 2026")
    canvas.setFont('Helvetica', 9)
    canvas.drawRightString(PAGE_W - 0.75*inch, PAGE_H - 0.28*inch, "Page " + str(page_num))
    # Footer
    canvas.setFillColor(ELECTRIC)
    canvas.rect(0, 0, PAGE_W, 0.35*inch, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont('Helvetica', 7.5)
    canvas.drawCentredString(PAGE_W/2, 0.13*inch,
        "Complete Hindi + English Mix Guide | Agentic AI Job Roadmap 2026 | For Freshers & Career Switchers")
    canvas.restoreState()


# ── MAIN ─────────────────────────────────────────────────────────────────────
def main():
    output_file = "90_Day_Agentic_AI_Fresher_Roadmap_2026.pdf"
    doc = SimpleDocTemplate(
        output_file,
        pagesize=A4,
        rightMargin=inch,
        leftMargin=inch,
        topMargin=0.7*inch,
        bottomMargin=0.6*inch,
        title="90-Day Agentic AI Fresher Job Roadmap 2026",
        author="Agentic AI Institute",
        subject="Complete guide for freshers to land Agentic AI jobs",
        keywords="Agentic AI, LangChain, LangGraph, RAG, Fresher, Job, India",
    )

    st = make_styles()
    story = []

    print("Building sections...")

    # Cover page (no header/footer)
    story.extend(build_cover(st))

    # Table of Contents
    story.extend(build_toc_page(st))

    # All sections
    story.extend(build_industry_overview(st))
    story.extend(build_job_opportunities(st))
    story.extend(build_skill_roadmap(st))
    story.extend(build_daily_plan(st))
    story.extend(build_projects(st))
    story.extend(build_open_source(st))
    story.extend(build_resume(st))
    story.extend(build_linkedin(st))
    story.extend(build_interview_qa(st))
    story.extend(build_freelancing(st))
    story.extend(build_job_search(st))
    story.extend(build_capstone(st))
    story.extend(build_success_plan(st))
    story.extend(build_resources(st))

    print("Generating PDF...")
    doc.build(story, onFirstPage=on_first_page, onLaterPages=on_later_pages)
    print(f"[OK] PDF generated successfully: {output_file}")
    import os
    size = os.path.getsize(output_file)
    print(f"[PDF] File size: {size / (1024*1024):.1f} MB")


if __name__ == "__main__":
    main()
