#!/usr/bin/env python3
"""
Generate SEO Audit PowerPoint Presentation v2
Based on New_SEO_Audit_4.md with Construct Digital branding
Following template structure from TEMPLATE_SPEC.md
"""

import math
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.chart import XL_CHART_TYPE
from pptx.chart.data import CategoryChartData

# Brand Configuration
BRAND = {
    "blue": "#1E5AA8",
    "red": "#CC0000", 
    "green": "#00852B",
    "yellow": "#FAC80A",
    "purple": "#901F76",
    "black": "#000000",
    "white": "#FFFFFF",
    "muted": "#434343",
    "light_gray": "#F2F2F2",
}

SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip("#")
    return RGBColor(int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16))

def add_text(slide, text, left, top, width, height, font_size=14, bold=False, color="black", align="LEFT"):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.name = "Arial"
    p.font.color.rgb = hex_to_rgb(BRAND.get(color, color))
    p.alignment = {"LEFT": PP_ALIGN.LEFT, "CENTER": PP_ALIGN.CENTER, "RIGHT": PP_ALIGN.RIGHT}.get(align, PP_ALIGN.LEFT)
    return box

def add_shape(slide, shape_type, left, top, width, height, fill_color):
    shape = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = hex_to_rgb(BRAND.get(fill_color, fill_color))
    shape.line.fill.background()
    return shape

def add_header_bar(slide, title, priority=None):
    add_shape(slide, MSO_SHAPE.RECTANGLE, 0, 0, 13.333, 1.3, "blue")
    add_shape(slide, MSO_SHAPE.RECTANGLE, 0, 1.3, 13.333, 0.06, "yellow")
    add_text(slide, title, 0.6, 0.35, 10, 0.8, 28, True, "white")
    if priority:
        colors = {"H": "red", "M": "yellow", "L": "green", "C": "purple"}
        text_colors = {"H": "white", "M": "black", "L": "white", "C": "white"}
        badge = add_shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, 11.8, 0.4, 0.8, 0.5, colors.get(priority, "blue"))
        add_text(slide, priority, 11.8, 0.45, 0.8, 0.4, 16, True, text_colors.get(priority, "white"), "CENTER")

def add_footer(slide, label=None):
    add_shape(slide, MSO_SHAPE.RECTANGLE, 0.5, 6.95, 12.333, 0.02, "light_gray")
    if label:
        add_text(slide, label, 0.5, 7.0, 4, 0.3, 9, False, "muted")

# Slide Creation Functions
def create_cover(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["blue"])
    add_text(slide, "CONSTRUCT DIGITAL", 0.8, 1.5, 8, 0.5, 14, True, "yellow")
    add_shape(slide, MSO_SHAPE.RECTANGLE, 0, 2.3, 8, 0.08, "yellow")
    add_shape(slide, MSO_SHAPE.RECTANGLE, 0, 2.5, 6, 0.08, "yellow")
    add_text(slide, "SEO Audit", 0.8, 2.8, 11, 1.5, 52, True, "white")
    add_text(slide, "Construct Digital", 0.8, 4.8, 10, 0.8, 24, False, "white")
    add_text(slide, "January 2025 - October 2025", 0.8, 6.3, 10, 0.5, 12, False, "white")
    return slide

def create_overview(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "SEO Audit Overview")
    
    add_text(slide, "Purpose of audit:", 0.6, 1.6, 12, 0.4, 14, True, "black")
    add_text(slide, "• Assess SEO health and performance\n• Track issues and identify opportunities\n• Refine strategies and set priorities", 0.6, 2.0, 12, 1.0, 12, False, "muted")
    add_text(slide, "Period: January 2025 - October 2025", 0.6, 3.1, 12, 0.4, 12, False, "muted")
    add_text(slide, "Tools: SEMRush, Ahrefs, Google Search Console, PageSpeed Insights, Google Analytics", 0.6, 3.5, 12, 0.4, 12, False, "muted")
    
    # Three boxes
    boxes = [("TECHNICAL SEO", "blue", "Development level tasks"), 
             ("CONTENT SEO", "green", "Content on webpage"),
             ("DOMAIN AUTHORITY", "purple", "Off-page activities")]
    for i, (title, color, desc) in enumerate(boxes):
        x = 0.6 + i * 4.1
        add_shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, 4.2, 3.8, 1.8, color)
        add_text(slide, title, x + 0.2, 4.4, 3.4, 0.5, 12, True, "white", "CENTER")
        add_text(slide, desc, x + 0.2, 5.0, 3.4, 0.8, 10, False, "white", "CENTER")
    
    add_text(slide, "Priority: Low | Medium | High | Critical", 0.6, 6.3, 12, 0.4, 10, False, "muted")
    add_footer(slide, "OVERVIEW")
    return slide

def create_planning_phase(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "We are at the Planning Phase")
    
    phases = ["Discovery", "Planning", "Implementation", "Monitoring"]
    colors = ["muted", "blue", "muted", "muted"]
    for i, (phase, color) in enumerate(zip(phases, colors)):
        x = 1.5 + i * 2.8
        add_shape(slide, MSO_SHAPE.OVAL, x, 3.2, 2, 2, color)
        tc = "white" if color != "muted" else "black"
        add_text(slide, phase, x, 3.9, 2, 0.5, 14, i == 1, tc, "CENTER")
        if i < 3:
            add_shape(slide, MSO_SHAPE.RIGHT_ARROW, x + 2.1, 4.0, 0.6, 0.4, "light_gray")
    
    add_text(slide, "Current Phase", 4.3, 5.5, 2, 0.4, 12, True, "blue", "CENTER")
    add_footer(slide, "PLANNING")
    return slide

def create_index(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "Index")
    
    items = [
        ("1", "Path to Digital Visibility", "Technical Gaps that Limiting Growth", "blue"),
        ("2", "Where Construct Digital Stands Today?", "Understanding Your Domain Authority", "green"),
        ("3", "Content Visibility Gaps & Insights", "Steps to Improve your SEO", "purple"),
    ]
    for i, (num, title, subtitle, color) in enumerate(items):
        y = 1.8 + i * 1.5
        add_shape(slide, MSO_SHAPE.OVAL, 0.8, y, 0.6, 0.6, color)
        add_text(slide, num, 0.8, y + 0.12, 0.6, 0.4, 18, True, "white", "CENTER")
        add_text(slide, title, 1.6, y + 0.05, 10, 0.4, 18, True, "black")
        add_text(slide, subtitle, 1.6, y + 0.45, 10, 0.4, 12, False, "muted")
    
    add_footer(slide, "INDEX")
    return slide

def create_section_divider(prs, num, title, subtitle, color):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND[color])
    
    add_text(slide, f"{num:02d}", 0.8, 1.5, 3, 2, 100, True, "white")
    add_shape(slide, MSO_SHAPE.RECTANGLE, 0.8, 3.8, 2, 0.08, "yellow")
    tc = "white" if color != "yellow" else "black"
    add_text(slide, title, 0.8, 4.0, 11, 1.5, 40, True, tc)
    if subtitle:
        add_text(slide, subtitle, 0.8, 5.5, 10, 0.8, 18, False, tc)
    return slide

def create_executive_summary(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "Path to Digital Visibility")
    
    # Exact content from markdown
    boxes = [
        {"title": "GENERAL OVERVIEW [H]", "color": "blue",
         "content": "Construct Digital's website struggles to attract visitors who don't already know the brand. The heavy reliance on branded search terms means the site captures existing awareness rather than generating new demand. Without content targeting non-branded queries, significant revenue potential remains uncaptured from prospects actively searching for digital marketing solutions."},
        {"title": "CONTENT SEO [H]", "color": "red",
         "content": "Construct Digital's content library fails to address the informational queries that drive early-stage buyer discovery. With only 105 organic keywords ranking—compared to competitors with 500-1,100+ keywords—the site remains invisible for high-value search terms. This content gap hands market share to competitors who have invested in comprehensive resource libraries."},
        {"title": "TECHNICAL SEO [M]", "color": "green",
         "content": "The site's technical foundation requires attention, with a 70% health score indicating crawl efficiency barriers. Redirect chains affecting 379 pages, broken links across 21 URLs, and 415 pages flagged with issues create obstacles for search engines attempting to discover and index content. These technical debts dilute ranking potential."},
        {"title": "DOMAIN AUTHORITY [L]", "color": "purple",
         "content": "Construct Digital's authority score of 22 positions the brand as an emerging player in a competitive landscape where rivals average 33-36. This authority gap means head-to-head keyword battles typically favor competitors, requiring superior content and technical execution to compensate for limited domain trust."},
    ]
    
    box_width = 2.9
    for i, box in enumerate(boxes):
        x = 0.5 + i * 3.1
        add_shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, 1.8, box_width, 5.2, "light_gray")
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 1.8, box_width, 0.5, box["color"])
        add_text(slide, box["title"], x + 0.1, 1.88, box_width - 0.2, 0.4, 10, True, "white", "CENTER")
        add_text(slide, box["content"], x + 0.15, 2.5, box_width - 0.3, 4.3, 8, False, "black")
    
    add_footer(slide, "EXECUTIVE SUMMARY")
    return slide

def create_traffic_analysis(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "Traffic Foundation Reveals Hidden Dependency", "H")
    
    add_text(slide, "Construct Digital's traffic shows over-reliance on direct visits (69%), while organic search contributes only 22%—leaving the site vulnerable to brand awareness fluctuations.", 0.6, 1.5, 12, 0.8, 12, False, "muted")
    
    # Traffic metrics
    metrics = [("69%", "Direct"), ("22%", "Organic"), ("5%", "Referral"), ("2%", "Social"), ("2%", "Other")]
    colors = ["blue", "green", "red", "purple", "yellow"]
    for i, ((val, label), color) in enumerate(zip(metrics, colors)):
        x = 0.8 + i * 2.4
        add_shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, 2.5, 2.1, 1.8, color)
        tc = "white" if color != "yellow" else "black"
        add_text(slide, val, x, 2.7, 2.1, 0.8, 32, True, tc, "CENTER")
        add_text(slide, label, x, 3.7, 2.1, 0.5, 12, False, tc, "CENTER")
    
    # Top countries
    add_text(slide, "Top Countries by Sessions", 0.6, 4.6, 6, 0.4, 14, True, "black")
    countries = [("Singapore", "39.1%"), ("United States", "10.2%"), ("India", "10.1%"), ("Philippines", "7.6%"), ("Malaysia", "3.7%")]
    for i, (country, pct) in enumerate(countries):
        y = 5.1 + i * 0.35
        add_text(slide, country, 0.6, y, 2.5, 0.3, 10, False, "black")
        add_shape(slide, MSO_SHAPE.RECTANGLE, 3.2, y + 0.05, float(pct.rstrip('%')) / 15, 0.2, "blue")
        add_text(slide, pct, 6, y, 1, 0.3, 10, False, "muted")
    
    # Position distribution
    add_text(slide, "Keyword Position Distribution", 7, 4.6, 6, 0.4, 14, True, "black")
    positions = [("Pos 1-3", "11.4%"), ("Pos 4-10", "8.6%"), ("Pos 11-20", "0.9%"), ("Pos 21-50", "6.7%"), ("Pos 51+", "72.4%")]
    bar_colors = ["green", "green", "yellow", "yellow", "red"]
    for i, ((pos, pct), bc) in enumerate(zip(positions, bar_colors)):
        y = 5.1 + i * 0.35
        add_text(slide, pos, 7, y, 1.5, 0.3, 10, False, "black")
        add_shape(slide, MSO_SHAPE.RECTANGLE, 8.8, y + 0.05, float(pct.rstrip('%')) / 25, 0.2, bc)
        add_text(slide, pct, 12, y, 1, 0.3, 10, False, "muted")
    
    add_footer(slide, "ORGANIC TRAFFIC ANALYSIS")
    return slide

def create_gsc_analysis(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "Visibility Without Action", "H")
    
    add_text(slide, "Despite 1.4M+ impressions, only 0.24% converts to clicks—revealing disconnect between search presence and user intent.", 0.6, 1.5, 12, 0.6, 12, False, "muted")
    
    metrics = [("1.44M", "Impressions"), ("3,488", "Clicks"), ("0.24%", "CTR"), ("52", "Avg Position")]
    colors = ["blue", "green", "red", "purple"]
    for i, ((val, label), color) in enumerate(zip(metrics, colors)):
        x = 0.8 + i * 3.1
        add_shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, 2.3, 2.8, 2, color)
        tc = "white"
        add_text(slide, val, x, 2.5, 2.8, 1, 36, True, tc, "CENTER")
        add_text(slide, label, x, 3.6, 2.8, 0.5, 12, False, tc, "CENTER")
    
    # Top queries table
    add_text(slide, "Top Performing Queries", 0.6, 4.6, 6, 0.4, 14, True, "black")
    queries = [
        ("construct digital", "1,016", "41.67%", "1.2"),
        ("construct pte ltd", "112", "30.27%", "1.1"),
        ("digital agency singapore", "14", "0.13%", "22.9"),
        ("web design singapore", "10", "0.04%", "27.6"),
    ]
    add_shape(slide, MSO_SHAPE.RECTANGLE, 0.6, 5.0, 12, 0.35, "blue")
    add_text(slide, "Query                          Clicks     CTR        Position", 0.7, 5.05, 11, 0.3, 10, True, "white")
    for i, (query, clicks, ctr, pos) in enumerate(queries):
        y = 5.4 + i * 0.35
        bg = "light_gray" if i % 2 == 0 else "white"
        add_shape(slide, MSO_SHAPE.RECTANGLE, 0.6, y, 12, 0.35, bg)
        add_text(slide, f"{query:<30} {clicks:<10} {ctr:<10} {pos}", 0.7, y + 0.05, 11, 0.3, 10, False, "black")
    
    add_footer(slide, "GOOGLE SEARCH ANALYSIS")
    return slide

def create_competitive(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "Playing Catch-Up in Authority Race", "H")
    
    add_text(slide, "Construct Digital operates with lowest authority (22), generating only 242 monthly visitors vs 15,000+ for leaders.", 0.6, 1.5, 12, 0.6, 12, False, "muted")
    
    headers = ["Metrics", "Construct", "OOM", "First Page", "Brew", "MediaOne"]
    rows = [
        ["Authority Score", "22", "36", "35", "36", "33"],
        ["Monthly Traffic", "242", "15,391", "6,386", "2,029", "1,774"],
        ["Total Keywords", "105", "1,191", "503", "289", "898"],
        ["Backlinks", "2,466", "104,625", "13,636", "7,142", "108,366"],
        ["Ref Domains", "601", "1,892", "1,721", "1,420", "5,392"],
    ]
    
    col_widths = [2, 1.8, 1.8, 1.8, 1.8, 1.8]
    x_start = 0.6
    # Header row
    x = x_start
    for j, (header, w) in enumerate(zip(headers, col_widths)):
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 2.3, w, 0.45, "blue")
        add_text(slide, header, x + 0.1, 2.35, w - 0.2, 0.4, 11, True, "white", "CENTER")
        x += w
    
    # Data rows
    for i, row in enumerate(rows):
        y = 2.8 + i * 0.5
        x = x_start
        bg = "light_gray" if i % 2 == 0 else "white"
        for j, (cell, w) in enumerate(zip(row, col_widths)):
            fill = "#E8F0FE" if j == 1 else bg
            add_shape(slide, MSO_SHAPE.RECTANGLE, x, y, w, 0.5, fill)
            add_text(slide, cell, x + 0.1, y + 0.1, w - 0.2, 0.3, 10, j == 0, "black", "LEFT" if j == 0 else "CENTER")
            x += w
    
    # Gap analysis
    add_text(slide, "Key Gaps: 63x less traffic than leader | 11-14 points authority gap | 5-11x fewer keywords", 0.6, 5.5, 12, 0.5, 11, False, "red")
    
    add_footer(slide, "COMPETITIVE BENCHMARKING")
    return slide

def create_engagement(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "Quality Visitors Stay Connected", "M")
    
    add_text(slide, "Organic search visitors show 66.9% engagement rate—significantly outperforming direct traffic (16.1%).", 0.6, 1.5, 12, 0.6, 12, False, "muted")
    
    headers = ["Channel", "Sessions", "Engagement Rate", "Avg Duration"]
    rows = [
        ["Organic Search", "5,238", "66.87%", "3m 46s"],
        ["Referral", "1,124", "68.59%", "5m 12s"],
        ["Organic Social", "545", "70.28%", "1m 41s"],
        ["Direct", "16,630", "16.15%", "38s"],
        ["Email", "38", "68.42%", "2m 35s"],
    ]
    
    col_widths = [3, 2, 3, 2.5]
    x_start = 1.2
    # Header
    x = x_start
    for header, w in zip(headers, col_widths):
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 2.3, w, 0.45, "blue")
        add_text(slide, header, x + 0.1, 2.35, w - 0.2, 0.4, 11, True, "white", "CENTER")
        x += w
    
    # Rows
    for i, row in enumerate(rows):
        y = 2.8 + i * 0.5
        x = x_start
        bg = "light_gray" if i % 2 == 0 else "white"
        for j, (cell, w) in enumerate(zip(row, col_widths)):
            add_shape(slide, MSO_SHAPE.RECTANGLE, x, y, w, 0.5, bg)
            add_text(slide, cell, x + 0.1, y + 0.1, w - 0.2, 0.3, 10, j == 0, "black", "LEFT" if j == 0 else "CENTER")
            x += w
    
    # Period comparison
    add_text(slide, "Period Comparison", 0.6, 5.4, 6, 0.4, 14, True, "black")
    add_text(slide, "Jan-May 2025: 67.88% engagement | Jun-Oct 2025: 65.90% engagement (-1.98%)", 0.6, 5.8, 12, 0.4, 11, False, "muted")
    add_text(slide, "Avg Engagement Time: Previous 3m 56s → Current 3m 47s", 0.6, 6.2, 12, 0.4, 11, False, "muted")
    
    add_footer(slide, "USER ENGAGEMENT")
    return slide

def create_site_health(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "Technical Foundation Needs Repair", "M")
    
    add_text(slide, "With a 70% site health score—22 points below the top 10% benchmark of 92%—Construct Digital's technical foundation creates unnecessary barriers for search engine crawlers attempting to discover and index content.", 0.6, 1.5, 12, 0.5, 10, False, "muted")
    
    # Large health score
    add_shape(slide, MSO_SHAPE.OVAL, 0.6, 2.2, 2.5, 2.5, "yellow")
    add_text(slide, "70%", 0.6, 2.9, 2.5, 0.8, 36, True, "black", "CENTER")
    add_text(slide, "Site Health", 0.6, 3.7, 2.5, 0.4, 11, False, "black", "CENTER")
    
    # Issues Table with Issue Name | Count format
    add_text(slide, "Site Health Overview", 3.5, 2.1, 4.5, 0.35, 12, True, "black")
    
    headers = ["Issue Name", "Count"]
    rows = [
        ["Pages Crawled", "841"],
        ["Healthy Pages", "1"],
        ["Broken Pages", "21"],
        ["Pages with Issues", "415"],
        ["Redirects", "379"],
        ["Blocked", "25"],
    ]
    col_widths = [3.5, 1.2]
    x_start = 3.5
    x = x_start
    for header, w in zip(headers, col_widths):
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 2.5, w, 0.35, "blue")
        add_text(slide, header, x + 0.1, 2.53, w - 0.2, 0.3, 10, True, "white", "CENTER")
        x += w
    for i, row in enumerate(rows):
        y = 2.9 + i * 0.38
        x = x_start
        bg = "light_gray" if i % 2 == 0 else "white"
        for j, (cell, w) in enumerate(zip(row, col_widths)):
            add_shape(slide, MSO_SHAPE.RECTANGLE, x, y, w, 0.38, bg)
            add_text(slide, cell, x + 0.1, y + 0.07, w - 0.2, 0.26, 9, False, "black", "LEFT" if j == 0 else "CENTER")
            x += w
    
    # Critical Issues Table
    add_text(slide, "Critical Issues", 8.5, 2.1, 4, 0.35, 12, True, "red")
    critical_headers = ["Issue", "Count"]
    critical_rows = [
        ["Redirect Chains", "379"],
        ["Missing Headers", "155"],
        ["Security Issues", "100"],
        ["JS Rendered Changes", "116"],
    ]
    col_widths_c = [2.7, 1.0]
    x_start_c = 8.5
    x = x_start_c
    for header, w in zip(critical_headers, col_widths_c):
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 2.5, w, 0.35, "red")
        add_text(slide, header, x + 0.1, 2.53, w - 0.2, 0.3, 10, True, "white", "CENTER")
        x += w
    for i, row in enumerate(critical_rows):
        y = 2.9 + i * 0.38
        x = x_start_c
        bg = "light_gray" if i % 2 == 0 else "white"
        for j, (cell, w) in enumerate(zip(row, col_widths_c)):
            add_shape(slide, MSO_SHAPE.RECTANGLE, x, y, w, 0.38, bg)
            add_text(slide, cell, x + 0.1, y + 0.07, w - 0.2, 0.26, 9, False, "black", "LEFT" if j == 0 else "CENTER")
            x += w
    
    # Observation
    add_text(slide, "OBSERVATION:", 0.6, 5.3, 2, 0.3, 10, True, "red")
    add_text(slide, "The combination of 379 redirect chains, 21 broken pages, and 415 pages with issues means Google wastes crawl budget on problematic URLs instead of prioritizing valuable content for ranking.", 0.6, 5.6, 12, 0.5, 9, False, "black")
    
    add_text(slide, "⚠️ Only 0.1% of pages healthy | 45% are redirects | 49% have issues", 0.6, 6.3, 12, 0.4, 10, False, "red")
    
    add_footer(slide, "SITE HEALTH")
    return slide

def create_summary_slide(prs, title, highlight, boxes, label):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, title)
    
    # Highlight
    add_shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, 0.6, 1.5, 12.1, 0.7, "blue")
    add_text(slide, f"💡 {highlight}", 0.8, 1.6, 11.7, 0.5, 11, True, "white")
    
    # Boxes
    colors = ["blue", "red", "green", "purple"]
    num_boxes = len(boxes)
    box_width = (12.1 - (num_boxes - 1) * 0.25) / num_boxes
    
    for i, box in enumerate(boxes):
        x = 0.6 + i * (box_width + 0.25)
        color = colors[i % len(colors)]
        
        add_shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, 2.4, box_width, 4.4, "light_gray")
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 2.4, box_width, 0.45, color)
        add_text(slide, box["title"], x + 0.1, 2.47, box_width - 0.2, 0.35, 10, True, "white", "CENTER")
        
        # Issues
        add_text(slide, "⚠️ Issues", x + 0.15, 3.0, box_width - 0.3, 0.25, 9, True, "red")
        y = 3.25
        for issue in box.get("issues", [])[:3]:
            add_text(slide, f"• {issue}", x + 0.15, y, box_width - 0.3, 0.45, 8, False, "black")
            y += 0.45
        
        # Actions
        add_text(slide, "✅ Actions", x + 0.15, 4.7, box_width - 0.3, 0.25, 9, True, "green")
        y = 4.95
        for action in box.get("actions", [])[:3]:
            add_text(slide, f"• {action}", x + 0.15, y, box_width - 0.3, 0.45, 8, False, "black")
            y += 0.45
    
    add_footer(slide, label)
    return slide

def create_two_column_slide(prs, title, left_title, left_items, right_title, right_items, label, priority=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, title, priority)
    
    # Left column
    add_shape(slide, MSO_SHAPE.RECTANGLE, 0.6, 1.6, 5.8, 0.45, "red")
    add_text(slide, left_title, 0.7, 1.67, 5.6, 0.35, 12, True, "white")
    y = 2.2
    for item in left_items:
        add_text(slide, f"• {item}", 0.6, y, 5.8, 0.5, 10, False, "black")
        y += 0.5
    
    # Right column
    add_shape(slide, MSO_SHAPE.RECTANGLE, 6.9, 1.6, 5.8, 0.45, "green")
    add_text(slide, right_title, 7.0, 1.67, 5.6, 0.35, 12, True, "white")
    y = 2.2
    for item in right_items:
        add_text(slide, f"• {item}", 6.9, y, 5.8, 0.5, 10, False, "black")
        y += 0.5
    
    add_footer(slide, label)
    return slide

def create_kpi_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "KPI & Benchmark")
    
    add_text(slide, "Expected Results from SEO Hygiene Exercise", 0.6, 1.5, 12, 0.4, 14, True, "black")
    
    headers = ["Metric", "Current", "Target", "Benchmark"]
    rows = [
        ["Organic Traffic CTR", "0.24%", "+1% (1.24%)", "3-5% industry avg"],
        ["Ranking Position", "52", "10-50% improve", "Position 1-10"],
        ["Organic Sessions", "5,238", "+15% improve", "—"],
        ["Site Health Score", "70%", "85%+", "92% (Top 10%)"],
        ["Mobile Performance", "39", "50+", "90+ best practice"],
    ]
    
    col_widths = [3.5, 2.5, 2.5, 3.5]
    x_start = 0.6
    
    # Header
    x = x_start
    for header, w in zip(headers, col_widths):
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 2.0, w, 0.5, "blue")
        add_text(slide, header, x + 0.1, 2.08, w - 0.2, 0.4, 12, True, "white", "CENTER")
        x += w
    
    # Rows
    for i, row in enumerate(rows):
        y = 2.55 + i * 0.55
        x = x_start
        bg = "light_gray" if i % 2 == 0 else "white"
        for j, (cell, w) in enumerate(zip(row, col_widths)):
            add_shape(slide, MSO_SHAPE.RECTANGLE, x, y, w, 0.55, bg)
            add_text(slide, cell, x + 0.1, y + 0.12, w - 0.2, 0.35, 11, j == 0, "black", "LEFT" if j == 0 else "CENTER")
            x += w
    
    # Disclaimer
    add_text(slide, "⚠️ Disclaimer: Expected results based on estimated data. Actual results may vary.", 0.6, 5.8, 12, 0.5, 10, False, "muted")
    add_text(slide, "Recommended Focus: Technical SEO Hygiene (Site Health 70% below threshold, Mobile score 39)", 0.6, 6.3, 12, 0.4, 10, True, "blue")
    
    add_footer(slide, "KPI & BENCHMARK")
    return slide

def create_closing(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["blue"])
    
    add_shape(slide, MSO_SHAPE.RECTANGLE, 3.5, 3.2, 6, 0.06, "yellow")
    add_shape(slide, MSO_SHAPE.RECTANGLE, 4.5, 3.35, 4, 0.06, "yellow")
    add_text(slide, "Thank You.", 0, 3.6, 13.333, 1.5, 60, True, "white", "CENTER")
    add_text(slide, "CONSTRUCT DIGITAL | IMPACT Framework for B2B Marketing", 0, 5.3, 13.333, 0.6, 16, False, "white", "CENTER")
    return slide

def generate_presentation():
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT
    
    # Slide 1: Cover
    create_cover(prs)
    
    # Slide 2: Overview
    create_overview(prs)
    
    # Slide 3: Planning Phase
    create_planning_phase(prs)
    
    # Slide 4: Index
    create_index(prs)
    
    # Slide 5: Executive Summary
    create_executive_summary(prs)
    
    # Slide 6: Section Divider
    create_section_divider(prs, 1, "Where Construct Digital Stands Today?", "Organic Traffic • User Engagement • Site Health", "blue")
    
    # Slide 7: Organic Traffic Analysis
    create_traffic_analysis(prs)
    
    # Slide 8: GSC Analysis
    create_gsc_analysis(prs)
    
    # Slide 9: Competitive Benchmarking
    create_competitive(prs)
    
    # Slide 10: User Engagement
    create_engagement(prs)
    
    # Slide 11: Site Health
    create_site_health(prs)
    
    # Slide 12: Summary Where You Stand
    create_summary_slide(prs, "Summary: Where Construct Digital Stands Today", 
        "Captures visitors who already know the brand but remains invisible to prospects actively searching for digital marketing services.",
        [
            {"title": "TRAFFIC ACQUISITION", 
             "issues": ["69% from brand-aware visitors", "Most keywords rank page 5+", "Organic only 22% of traffic"],
             "actions": ["Build non-branded content", "Optimize page 2-3 keywords", "Create service landing pages"]},
            {"title": "MARKET POSITION",
             "issues": ["63x less traffic than leader", "Authority trails by 11 points", "60% traffic outside target"],
             "actions": ["Launch content hub strategy", "Implement local SEO", "Develop thought leadership"]},
            {"title": "SITE HEALTH",
             "issues": ["379 redirect chains", "21 broken pages", "Only 1/841 pages healthy"],
             "actions": ["Consolidate to direct 301s", "Fix broken pages", "Address 415 flagged issues"]}
        ], "SUMMARY")
    
    # Slide 13: Section Divider - Content
    create_section_divider(prs, 2, "Content Visibility Gaps & Insights", "Meta Tags • Headings • Keyword Gaps", "red")
    
    # Slide 14: Meta Tags & Headings - TABLE FORMAT
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "On-Page Elements Limit Visibility", "H")
    
    add_text(slide, "Critical on-page optimization gaps—including 8 canonicalized pages, 155 pages missing security headers, and 42 over-length meta descriptions—prevent search engines from properly understanding and ranking content.", 0.6, 1.5, 12, 0.6, 11, False, "muted")
    
    # Left Table - Higher Priority
    add_text(slide, "Higher Priority Issues", 0.6, 2.2, 5.8, 0.35, 12, True, "black")
    left_headers = ["Issue Name", "Count"]
    left_rows = [
        ["Canonicals: Canonicalised", "8"],
        ["Pages Without Internal Outlinks", "1"],
        ["Canonicals: Missing", "1"],
        ["Content: Low Content Pages", "8"],
        ["Page Titles: Over 60 Characters", "21"],
        ["H1: Missing", "2"],
        ["Images: Over 100 KB", "11"],
    ]
    col_widths_l = [4.5, 1.2]
    x_start = 0.6
    x = x_start
    for header, w in zip(left_headers, col_widths_l):
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 2.55, w, 0.35, "red")
        add_text(slide, header, x + 0.1, 2.58, w - 0.2, 0.3, 10, True, "white", "CENTER")
        x += w
    for i, row in enumerate(left_rows):
        y = 2.95 + i * 0.4
        x = x_start
        bg = "light_gray" if i % 2 == 0 else "white"
        for j, (cell, w) in enumerate(zip(row, col_widths_l)):
            add_shape(slide, MSO_SHAPE.RECTANGLE, x, y, w, 0.4, bg)
            add_text(slide, cell, x + 0.1, y + 0.08, w - 0.2, 0.28, 9, False, "black", "LEFT" if j == 0 else "CENTER")
            x += w
    
    # Right Table - Lower Priority
    add_text(slide, "Lower Priority Issues", 6.9, 2.2, 5.8, 0.35, 12, True, "black")
    right_headers = ["Issue Name", "Count"]
    right_rows = [
        ["Meta Description: Over 155 Characters", "42"],
        ["Meta Description: Over 985 Pixels", "38"],
        ["H2: Duplicate", "15"],
        ["H2: Multiple", "84"],
        ["H2: Missing", "13"],
        ["Images: Missing Alt Attribute", "6"],
        ["Images: Missing Size Attributes", "68"],
    ]
    col_widths_r = [4.5, 1.2]
    x_start_r = 6.9
    x = x_start_r
    for header, w in zip(right_headers, col_widths_r):
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 2.55, w, 0.35, "green")
        add_text(slide, header, x + 0.1, 2.58, w - 0.2, 0.3, 10, True, "white", "CENTER")
        x += w
    for i, row in enumerate(right_rows):
        y = 2.95 + i * 0.4
        x = x_start_r
        bg = "light_gray" if i % 2 == 0 else "white"
        for j, (cell, w) in enumerate(zip(row, col_widths_r)):
            add_shape(slide, MSO_SHAPE.RECTANGLE, x, y, w, 0.4, bg)
            add_text(slide, cell, x + 0.1, y + 0.08, w - 0.2, 0.28, 9, False, "black", "LEFT" if j == 0 else "CENTER")
            x += w
    
    add_footer(slide, "META TAGS & HEADINGS")
    
    # Slide 15: Keyword Gap
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "1,472 Keywords Handed to Competitors", "H")
    add_text(slide, "Construct Digital has no ranking presence for 1,472 keywords where competitors capture significant traffic.", 0.6, 1.5, 12, 0.5, 12, False, "muted")
    
    headers = ["Keyword", "Volume", "OOM", "First Page", "Construct"]
    rows = [
        ["xiaohongshu", "40,500", "#8", "—", "Not ranking"],
        ["xhs", "27,100", "—", "—", "Not ranking"],
        ["marketing agency", "9,900", "#2", "—", "Not ranking"],
        ["google analytics", "12,100", "—", "—", "Not ranking"],
        ["content marketing", "3,600", "—", "—", "Not ranking"],
        ["digital marketing", "2,900", "—", "#32", "Not ranking"],
    ]
    col_widths = [3, 1.5, 1.5, 1.5, 2.5]
    x_start = 1.5
    x = x_start
    for header, w in zip(headers, col_widths):
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 2.2, w, 0.4, "blue")
        add_text(slide, header, x + 0.1, 2.25, w - 0.2, 0.35, 10, True, "white", "CENTER")
        x += w
    for i, row in enumerate(rows):
        y = 2.65 + i * 0.45
        x = x_start
        bg = "light_gray" if i % 2 == 0 else "white"
        for j, (cell, w) in enumerate(zip(row, col_widths)):
            add_shape(slide, MSO_SHAPE.RECTANGLE, x, y, w, 0.45, bg)
            c = "red" if cell == "Not ranking" else "black"
            add_text(slide, cell, x + 0.1, y + 0.08, w - 0.2, 0.3, 9, j == 0, c, "LEFT" if j == 0 else "CENTER")
            x += w
    add_text(slide, "Total Keyword Gap: 1,472 keywords | Combined monthly volume: 150,000+", 0.6, 5.6, 12, 0.4, 11, False, "red")
    add_footer(slide, "KEYWORD GAP ANALYSIS")
    
    # Slide 16: Content Summary
    create_summary_slide(prs, "Summary: Content Visibility Gaps",
        "Limited content library means prospects searching for digital marketing guidance find competitors instead.",
        [
            {"title": "ON-PAGE OPTIMIZATION",
             "issues": ["2 pages lack H1 headings", "42 meta descriptions exceed limits", "8 pages have canonical conflicts"],
             "actions": ["Implement H1 on service pages", "Rewrite meta within 155 chars", "Resolve canonical conflicts"]},
            {"title": "KEYWORD COVERAGE",
             "issues": ["1,472 keywords with zero presence", "High-intent queries go to rivals", "Educational content gap exists"],
             "actions": ["Create 10-15 guides for gaps", "Optimize for commercial keywords", "Build topic clusters"]}
        ], "SUMMARY")
    
    # Slide 17: Section Divider - Technical
    create_section_divider(prs, 3, "Technical Gaps Limiting Growth", "Crawlability • Schema • PageSpeed", "green")
    
    # Slide 18: Crawlability - with INDEX STATUS TABLE
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "Crawl Efficiency Demands Attention", "H")
    add_text(slide, "With 379 pages trapped in redirect chains and 25 blocked from crawling entirely, significant content may never be discovered by Google—limiting the site's ability to rank for target keywords.", 0.6, 1.5, 12, 0.5, 10, False, "muted")
    
    # Visual metrics boxes
    metrics = [("1", "Healthy", "green"), ("415", "Issues", "purple"), ("379", "Redirects", "yellow"), ("21", "Broken", "red"), ("25", "Blocked", "muted")]
    for i, (val, label, color) in enumerate(metrics):
        x = 0.6 + i * 2.5
        add_shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, 2.2, 2.2, 1.6, color)
        tc = "white" if color not in ["yellow"] else "black"
        add_text(slide, val, x, 2.35, 2.2, 0.8, 32, True, tc, "CENTER")
        add_text(slide, label, x, 3.2, 2.2, 0.4, 11, False, tc, "CENTER")
    
    # Index Status Table
    add_text(slide, "INDEX STATUS:", 0.6, 4.0, 3, 0.35, 12, True, "black")
    headers = ["Status", "Pages", "Notes"]
    rows = [
        ["Healthy", "1", "Critical concern"],
        ["Have Issues", "415", "+255 from previous"],
        ["Redirects", "379", "+316 from previous"],
        ["Broken", "21", "+15 from previous"],
        ["Blocked", "25", "+16 from previous"],
        ["Total Crawled", "841", "+602 from previous"],
    ]
    col_widths = [2.5, 1.5, 3.5]
    x_start = 0.6
    x = x_start
    for header, w in zip(headers, col_widths):
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 4.4, w, 0.32, "blue")
        add_text(slide, header, x + 0.1, 4.43, w - 0.2, 0.26, 9, True, "white", "CENTER")
        x += w
    for i, row in enumerate(rows):
        y = 4.75 + i * 0.32
        x = x_start
        bg = "light_gray" if i % 2 == 0 else "white"
        for j, (cell, w) in enumerate(zip(row, col_widths)):
            add_shape(slide, MSO_SHAPE.RECTANGLE, x, y, w, 0.32, bg)
            add_text(slide, cell, x + 0.1, y + 0.05, w - 0.2, 0.22, 8, j == 0, "black", "LEFT" if j == 0 else "CENTER")
            x += w
    
    # Key Concerns
    add_text(slide, "KEY CONCERNS:", 8.2, 4.0, 4, 0.35, 12, True, "red")
    add_text(slide, "• 45% of crawled pages are redirects—wasting crawl budget", 8.2, 4.4, 4.5, 0.4, 9, False, "black")
    add_text(slide, "• Only 0.1% of pages are fully healthy", 8.2, 4.8, 4.5, 0.4, 9, False, "black")
    add_text(slide, "• 49% of pages have issues affecting indexability", 8.2, 5.2, 4.5, 0.4, 9, False, "black")
    
    add_footer(slide, "CRAWLABILITY ANALYSIS")
    
    # Slide 19: Technical Issues - TABLE FORMAT with EXACT CONTENT
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "Accumulated Technical Debt", "H")
    
    add_text(slide, "A backlog of technical issues—including missing security headers affecting 155 pages, 100 unsafe cross-origin links, and 84 pages with multiple H2 tags—creates a fragmented foundation that undermines ranking potential.", 0.6, 1.5, 12, 0.5, 10, False, "muted")
    
    # Left Table - Higher Priority (Security)
    add_text(slide, "Higher Priority Issues", 0.6, 2.1, 5.8, 0.35, 12, True, "black")
    left_headers = ["Issue Name", "Count"]
    left_rows = [
        ["Security: Missing Content-Security-Policy Header", "155"],
        ["Security: Unsafe Cross-Origin Links", "100"],
        ["Security: Missing Secure Referrer-Policy", "105"],
        ["Security: Protocol-Relative Resource Links", "49"],
        ["URL: Uppercase", "50"],
        ["Links: Pages With High External Outlinks", "50"],
        ["Links: Internal Nofollow Outlinks", "32"],
    ]
    col_widths_l = [4.5, 1.2]
    x_start = 0.6
    x = x_start
    for header, w in zip(left_headers, col_widths_l):
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 2.5, w, 0.35, "red")
        add_text(slide, header, x + 0.1, 2.53, w - 0.2, 0.3, 10, True, "white", "CENTER")
        x += w
    for i, row in enumerate(left_rows):
        y = 2.9 + i * 0.4
        x = x_start
        bg = "light_gray" if i % 2 == 0 else "white"
        for j, (cell, w) in enumerate(zip(row, col_widths_l)):
            add_shape(slide, MSO_SHAPE.RECTANGLE, x, y, w, 0.4, bg)
            add_text(slide, cell, x + 0.1, y + 0.08, w - 0.2, 0.28, 9, False, "black", "LEFT" if j == 0 else "CENTER")
            x += w
    
    # Right Table - Medium Priority
    add_text(slide, "Medium Priority Issues", 6.9, 2.1, 5.8, 0.35, 12, True, "black")
    right_headers = ["Issue Name", "Count"]
    right_rows = [
        ["H2: Multiple", "84"],
        ["Images: Missing Size Attributes", "68"],
        ["Links: Internal Outlinks No Anchor Text", "104"],
        ["Meta Description: Over 155 Characters", "42"],
        ["Meta Description: Over 985 Pixels", "38"],
        ["H2: Duplicate", "15"],
        ["H2: Missing", "13"],
    ]
    col_widths_r = [4.5, 1.2]
    x_start_r = 6.9
    x = x_start_r
    for header, w in zip(right_headers, col_widths_r):
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 2.5, w, 0.35, "green")
        add_text(slide, header, x + 0.1, 2.53, w - 0.2, 0.3, 10, True, "white", "CENTER")
        x += w
    for i, row in enumerate(right_rows):
        y = 2.9 + i * 0.4
        x = x_start_r
        bg = "light_gray" if i % 2 == 0 else "white"
        for j, (cell, w) in enumerate(zip(row, col_widths_r)):
            add_shape(slide, MSO_SHAPE.RECTANGLE, x, y, w, 0.4, bg)
            add_text(slide, cell, x + 0.1, y + 0.08, w - 0.2, 0.28, 9, False, "black", "LEFT" if j == 0 else "CENTER")
            x += w
    
    add_text(slide, "Prioritizing high-impact fixes first—canonicals, internal linking structure, and security headers—would yield the fastest improvements in crawl efficiency and trust signals.", 0.6, 5.9, 12, 0.5, 9, False, "muted")
    
    add_footer(slide, "TECHNICAL ISSUES OVERVIEW")
    
    # Slide 20: Schema
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "Structured Data Foundation Established", "L")
    add_text(slide, "Valid Organization and Review schema implemented—competitive advantage most agencies lack.", 0.6, 1.5, 12, 0.5, 12, False, "muted")
    
    add_shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, 0.6, 2.2, 5.5, 4, "light_gray")
    add_text(slide, "Current Schema Status", 0.8, 2.4, 5, 0.4, 14, True, "black")
    add_text(slide, "✅ Organization Schema: Valid\n✅ Review Snippets: Valid", 0.8, 3.0, 5, 1, 12, False, "green")
    
    add_shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, 6.5, 2.2, 6.2, 4, "light_gray")
    add_text(slide, "Expansion Opportunities", 6.7, 2.4, 5.8, 0.4, 14, True, "black")
    add_text(slide, "📝 Article schema for blog posts\n🔧 Service schema for service pages\n❓ FAQ schema for common questions\n🔗 BreadcrumbList for navigation", 6.7, 3.0, 5.8, 2, 12, False, "black")
    add_footer(slide, "SCHEMA MARKUP")
    
    # Slide 21: PageSpeed
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "Mobile Experience Needs Optimization", "H")
    add_text(slide, "Desktop 63 (acceptable), Mobile 39 (poor)—19.9s LCP causes 20-second content delay.", 0.6, 1.5, 12, 0.5, 12, False, "muted")
    
    # Score gauges
    add_shape(slide, MSO_SHAPE.OVAL, 1.5, 2.3, 2.5, 2.5, "yellow")
    add_text(slide, "63", 1.5, 3.1, 2.5, 0.8, 40, True, "black", "CENTER")
    add_text(slide, "Desktop", 1.5, 4.0, 2.5, 0.5, 14, False, "black", "CENTER")
    
    add_shape(slide, MSO_SHAPE.OVAL, 5, 2.3, 2.5, 2.5, "red")
    add_text(slide, "39", 5, 3.1, 2.5, 0.8, 40, True, "white", "CENTER")
    add_text(slide, "Mobile", 5, 4.0, 2.5, 0.5, 14, False, "black", "CENTER")
    
    # Metrics table
    headers = ["Metric", "Desktop", "Mobile", "Status"]
    rows = [
        ["LCP", "2.1s ✅", "19.9s ❌", "Critical"],
        ["FCP", "1.9s ⚠️", "10.7s ❌", "Poor"],
        ["CLS", "0.03 ✅", "0 ✅", "Good"],
    ]
    col_widths = [2.5, 2, 2, 1.5]
    x_start = 8
    x = x_start
    for header, w in zip(headers, col_widths):
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 2.3, w, 0.4, "blue")
        add_text(slide, header, x + 0.1, 2.35, w - 0.2, 0.3, 10, True, "white", "CENTER")
        x += w
    for i, row in enumerate(rows):
        y = 2.75 + i * 0.45
        x = x_start
        bg = "light_gray" if i % 2 == 0 else "white"
        for j, (cell, w) in enumerate(zip(row, col_widths)):
            add_shape(slide, MSO_SHAPE.RECTANGLE, x, y, w, 0.45, bg)
            add_text(slide, cell, x + 0.1, y + 0.08, w - 0.2, 0.3, 9, j == 0, "black", "CENTER")
            x += w
    
    add_text(slide, "Priority Fixes: Efficient cache (526KB savings) | Reduce render-blocking (1,500ms savings)", 0.6, 5.2, 12, 0.4, 11, False, "blue")
    add_footer(slide, "PAGESPEED INSIGHTS")
    
    # Slide 22: Technical Summary
    create_summary_slide(prs, "Summary: Technical SEO",
        "Technical infrastructure carries accumulated debt—redirect chains consuming budget, mobile scores affecting rankings.",
        [
            {"title": "CRAWL & INDEXING",
             "issues": ["379 redirects waste budget", "21 dead ends from broken pages", "Only 1/841 pages healthy"],
             "actions": ["Consolidate to direct 301s", "Fix/redirect broken pages", "Achieve 85%+ health"]},
            {"title": "STRUCTURED DATA",
             "issues": ["Only 2 schema types implemented", "Service pages miss features", "Blog lacks Article schema"],
             "actions": ["Implement Article schema", "Deploy Service schema", "Add FAQ schema"]},
            {"title": "PAGE PERFORMANCE",
             "issues": ["19.9s mobile LCP", "10.7s FCP", "690ms Total Blocking Time"],
             "actions": ["Compress and lazy-load images", "Implement efficient caching", "Eliminate render-blocking"]}
        ], "SUMMARY")
    
    # Slide 23: Section Divider - Domain Authority
    create_section_divider(prs, 4, "Understanding Domain Authority", "Authority Metrics • Link Profile • Competitive Gap", "purple")
    
    # Slide 24: Domain Authority
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "Authority Gap Limits Competitive Reach", "L")
    add_text(slide, "Authority 22 and 601 referring domains—higher-authority competitors outrank superior content.", 0.6, 1.5, 12, 0.5, 12, False, "muted")
    
    metrics = [("22", "Authority Score", "blue"), ("2,466", "Backlinks", "green"), ("601", "Ref Domains", "purple"), ("33", "Competitor Avg", "red")]
    for i, (val, label, color) in enumerate(metrics):
        x = 0.8 + i * 3.1
        add_shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, 2.3, 2.8, 2, color)
        add_text(slide, val, x, 2.5, 2.8, 1, 36, True, "white", "CENTER")
        add_text(slide, label, x, 3.6, 2.8, 0.5, 12, False, "white", "CENTER")
    
    # Comparison
    add_text(slide, "Competitive Authority Gap", 0.6, 4.6, 12, 0.4, 14, True, "black")
    domains = [("Construct Digital", "22", "601"), ("OOM", "36", "1,892"), ("Brew Interactive", "36", "1,420"), ("MediaOne", "33", "5,392")]
    for i, (domain, auth, refs) in enumerate(domains):
        y = 5.1 + i * 0.35
        add_text(slide, f"{domain}: Authority {auth} | {refs} referring domains", 0.6, y, 12, 0.3, 10, False, "black")
    
    add_footer(slide, "DOMAIN AUTHORITY")
    
    # Slide 25: Authority Summary
    create_summary_slide(prs, "Summary: Domain Authority",
        "Authority score of 22 means entering every competitive keyword battle at a disadvantage.",
        [
            {"title": "AUTHORITY POSITION",
             "issues": ["Score 22 vs competitor avg 33", "Only 601 referring domains", "Quality content outranked"],
             "actions": ["Secure 5 editorial links monthly", "Launch digital PR campaigns", "Pursue guest posting"]},
            {"title": "LINK PROFILE HEALTH",
             "issues": ["Link velocity plateaued", "Competitor acquisition outpaces", "Limited high-authority links"],
             "actions": ["Monthly link prospecting (20+)", "Create linkable assets", "Monitor competitor links"]}
        ], "SUMMARY")
    
    # Slide 26: Section Divider - Final
    create_section_divider(prs, 5, "Plan & Priorities", "Findings Summary • Recommendations • KPIs", "blue")
    
    # Slide 27: Findings Summary - EXACT CONTENT FROM MARKDOWN
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    add_header_bar(slide, "Priority Actions for Growth")
    
    # Subtitle
    add_text(slide, "Technical remediation and content expansion must work in tandem to unlock Construct Digital's search potential and capture market share from competitors.", 0.6, 1.5, 12, 0.5, 11, False, "muted")
    
    # Three columns with exact content
    columns = [
        {"title": "TECHNICAL SEO [H]", "color": "blue",
         "issues": [
             "Site health score of 70% falls short of 85%+ best practice threshold",
             "379 redirect chains dilute link equity and waste crawl budget",
             "Mobile performance score of 39 creates user experience barriers"
         ],
         "actions": [
             "Consolidate redirect chains into direct 301s to improve crawl efficiency",
             "Fix broken pages and resolve 415 flagged issues to reach 85% health",
             "Optimize mobile page speed to achieve Core Web Vitals compliance"
         ]},
        {"title": "CONTENT SEO [H]", "color": "red",
         "issues": [
             "1,472 keyword gaps hand market share to competitors by default",
             "Only 105 ranking keywords versus competitor average of 500+",
             "Limited content prevents capture of early-stage research traffic"
         ],
         "actions": [
             "Create 10-15 comprehensive guides targeting top keyword gaps",
             "Optimize meta tags and headings across service pages",
             "Build topic clusters to establish topical authority"
         ]},
        {"title": "DOMAIN AUTHORITY [M]", "color": "green",
         "issues": [
             "Authority score of 22 trails competitor average by 11 points",
             "Only 601 referring domains versus competitor average of 1,884",
             "No active link acquisition program to close the gap"
         ],
         "actions": [
             "Secure 5 editorial links monthly from industry publications",
             "Launch digital PR around original research and thought leadership",
             "Create linkable assets that attract natural editorial coverage"
         ]}
    ]
    
    box_width = 3.9
    for i, col in enumerate(columns):
        x = 0.5 + i * 4.1
        
        # Container
        add_shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, 2.1, box_width, 5.0, "light_gray")
        add_shape(slide, MSO_SHAPE.RECTANGLE, x, 2.1, box_width, 0.45, col["color"])
        add_text(slide, col["title"], x + 0.1, 2.17, box_width - 0.2, 0.35, 11, True, "white", "CENTER")
        
        # Issues section
        add_text(slide, "Issues:", x + 0.15, 2.65, box_width - 0.3, 0.25, 9, True, "red")
        y = 2.9
        for issue in col["issues"]:
            add_text(slide, f"• {issue}", x + 0.15, y, box_width - 0.3, 0.55, 8, False, "black")
            y += 0.55
        
        # Actions section
        add_text(slide, "Next Actions:", x + 0.15, 4.6, box_width - 0.3, 0.25, 9, True, "green")
        y = 4.85
        for action in col["actions"]:
            add_text(slide, f"• {action}", x + 0.15, y, box_width - 0.3, 0.55, 8, False, "black")
            y += 0.55
    
    add_footer(slide, "SEO AUDIT FINDINGS SUMMARY")
    
    # Slide 28: KPI
    create_kpi_slide(prs)
    
    # Slide 29: Thank You
    create_closing(prs)
    
    # Save
    output_path = Path(__file__).parent / "output" / "SEO_Audit_Complete.pptx"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(output_path))
    
    print(f"✅ Presentation saved: {output_path}")
    print(f"   Total slides: {len(prs.slides)}")
    return str(output_path)

if __name__ == "__main__":
    generate_presentation()
