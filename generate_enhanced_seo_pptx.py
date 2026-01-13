#!/usr/bin/env python3
"""
Generate Enhanced SEO Audit PowerPoint Presentation
Professional visual design with Construct Digital branding
Matches sample report visual quality
"""

import json
import math
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.xmlchemy import OxmlElement
from pptx.oxml.ns import qn, nsmap


# ============================================================================
# BRAND CONFIGURATION - Construct Digital
# ============================================================================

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
    "dark_gray": "#666666",
    "accent_blue": "#058DC7",
    "accent_green": "#50B432",
    "accent_orange": "#ED561B",
}

SECTION_COLORS = ["blue", "red", "green", "purple"]

SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)


def hex_to_rgb(hex_color):
    """Convert hex color to RGBColor."""
    hex_color = hex_color.lstrip("#")
    return RGBColor(
        int(hex_color[0:2], 16),
        int(hex_color[2:4], 16),
        int(hex_color[4:6], 16)
    )


def set_shape_transparency(shape, alpha):
    """Set transparency for a shape (0 = opaque, 100 = fully transparent).
    Note: This is a simplified version that uses a lighter color instead of true transparency.
    """
    # Since true transparency is complex in python-pptx, we simulate it with lighter colors
    pass  # Skip transparency for now - shapes will use solid colors


def add_gradient_overlay(slide, color1, color2, angle=90):
    """Add a gradient overlay effect using multiple semi-transparent shapes."""
    steps = 8
    for i in range(steps):
        ratio = i / steps
        height = SLIDE_HEIGHT / steps
        
        shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Emu(int(ratio * SLIDE_HEIGHT)),
            SLIDE_WIDTH, height
        )
        shape.fill.solid()
        
        # Interpolate colors
        c1 = hex_to_rgb(BRAND[color1])
        c2 = hex_to_rgb(BRAND[color2])
        r = int(c1[0] * (1 - ratio) + c2[0] * ratio)
        g = int(c1[1] * (1 - ratio) + c2[1] * ratio)
        b = int(c1[2] * (1 - ratio) + c2[2] * ratio)
        shape.fill.fore_color.rgb = RGBColor(r, g, b)
        shape.line.fill.background()


def add_decorative_shapes(slide, color_key="blue", style="geometric"):
    """Add decorative geometric shapes for visual interest."""
    # Use a lighter shade for decorative elements
    light_colors = {
        "blue": "#4A7DC4",
        "red": "#E64D4D",
        "green": "#33A355",
        "purple": "#A94D8E",
        "yellow": "#FBD54D"
    }
    light_color = light_colors.get(color_key, light_colors["blue"])
    
    if style == "geometric":
        # Top right corner decoration - thin accent bar
        shape1 = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            SLIDE_WIDTH - Inches(4), Inches(0),
            Inches(4), Inches(0.15)
        )
        shape1.fill.solid()
        shape1.fill.fore_color.rgb = hex_to_rgb(light_color)
        shape1.line.fill.background()
        
        # Bottom accent line
        shape2 = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), SLIDE_HEIGHT - Inches(0.15),
            Inches(5), Inches(0.15)
        )
        shape2.fill.solid()
        shape2.fill.fore_color.rgb = hex_to_rgb(light_color)
        shape2.line.fill.background()
        
    elif style == "circles":
        # Decorative accent dots in corners
        for (x, y, size) in [(12.5, 0.3, 0.3), (12.8, 0.5, 0.2), (0.3, 6.8, 0.25)]:
            circle = slide.shapes.add_shape(
                MSO_SHAPE.OVAL,
                Inches(x), Inches(y),
                Inches(size), Inches(size)
            )
            circle.fill.solid()
            circle.fill.fore_color.rgb = hex_to_rgb(BRAND["yellow"])
            circle.line.fill.background()


def add_header_bar(slide, title, subtitle=None, priority=None, logo_path=None):
    """Add a professional header bar with title."""
    # Main header bar
    header = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0),
        SLIDE_WIDTH, Inches(1.3)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = hex_to_rgb(BRAND["blue"])
    header.line.fill.background()
    
    # Accent line at bottom of header
    accent = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(1.3),
        SLIDE_WIDTH, Inches(0.06)
    )
    accent.fill.solid()
    accent.fill.fore_color.rgb = hex_to_rgb(BRAND["yellow"])
    accent.line.fill.background()
    
    # Title text
    title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.35), Inches(10), Inches(0.8))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.name = "Arial"
    p.font.color.rgb = hex_to_rgb(BRAND["white"])
    
    # Subtitle if provided
    if subtitle:
        p = tf.add_paragraph()
        p.text = subtitle
        p.font.size = Pt(14)
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["white"])
    
    # Priority badge
    if priority:
        priority_colors = {
            "H": ("red", "white"),
            "M": ("yellow", "black"),
            "L": ("green", "white"),
            "C": ("purple", "white")
        }
        bg_color, text_color = priority_colors.get(priority, ("blue", "white"))
        
        badge = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(11.8), Inches(0.4), Inches(0.8), Inches(0.5)
        )
        badge.fill.solid()
        badge.fill.fore_color.rgb = hex_to_rgb(BRAND[bg_color])
        badge.line.fill.background()
        
        badge_text = slide.shapes.add_textbox(Inches(11.8), Inches(0.45), Inches(0.8), Inches(0.45))
        tf = badge_text.text_frame
        p = tf.paragraphs[0]
        p.text = priority
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND[text_color])
        p.alignment = PP_ALIGN.CENTER
    
    # Logo
    if logo_path and Path(logo_path).exists():
        # Use dark logo on light header accent area
        dark_logo = logo_path.replace("Light", "Dark")
        if Path(dark_logo).exists():
            slide.shapes.add_picture(dark_logo, Inches(11.5), Inches(0.25), width=Inches(1.5))


def add_footer(slide, page_num=None, section_label=None):
    """Add a professional footer."""
    # Footer line
    footer_line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.5), SLIDE_HEIGHT - Inches(0.5),
        Inches(12.333), Inches(0.02)
    )
    footer_line.fill.solid()
    footer_line.fill.fore_color.rgb = hex_to_rgb(BRAND["light_gray"])
    footer_line.line.fill.background()
    
    # Section label
    if section_label:
        label_box = slide.shapes.add_textbox(
            Inches(0.5), SLIDE_HEIGHT - Inches(0.45),
            Inches(4), Inches(0.35)
        )
        tf = label_box.text_frame
        p = tf.paragraphs[0]
        p.text = section_label
        p.font.size = Pt(9)
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["muted"])
    
    # Page number
    if page_num:
        num_box = slide.shapes.add_textbox(
            Inches(12), SLIDE_HEIGHT - Inches(0.45),
            Inches(0.8), Inches(0.35)
        )
        tf = num_box.text_frame
        p = tf.paragraphs[0]
        p.text = str(page_num)
        p.font.size = Pt(9)
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["muted"])
        p.alignment = PP_ALIGN.RIGHT


# ============================================================================
# SLIDE CREATION FUNCTIONS
# ============================================================================

def create_cover_slide(prs, title, subtitle, author_date, color_key="blue", logo_path=None):
    """Create an enhanced cover slide with decorative elements."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Solid background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(BRAND[color_key])
    
    # Add decorative shapes
    add_decorative_shapes(slide, color_key, "geometric")
    
    # Horizontal accent bars
    for y, width, alpha in [(2.3, 8, 85), (2.5, 6, 90)]:
        bar = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(y),
            Inches(width), Inches(0.08)
        )
        bar.fill.solid()
        bar.fill.fore_color.rgb = hex_to_rgb(BRAND["yellow"])
        bar.line.fill.background()
    
    # Company name / label
    label_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(8), Inches(0.5))
    tf = label_box.text_frame
    p = tf.paragraphs[0]
    p.text = "CONSTRUCT DIGITAL"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.name = "Arial"
    p.font.color.rgb = hex_to_rgb(BRAND["yellow"])
    p.alignment = PP_ALIGN.LEFT
    
    # Main title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(2.8), Inches(11), Inches(1.8))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(52)
    p.font.bold = True
    p.font.name = "Arial"
    p.font.color.rgb = hex_to_rgb(BRAND["white"])
    
    # Subtitle
    if subtitle:
        sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(4.8), Inches(10), Inches(0.8))
        tf = sub_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = subtitle
        p.font.size = Pt(24)
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["white"])
    
    # Author/Date line
    if author_date:
        date_box = slide.shapes.add_textbox(Inches(0.8), Inches(6.3), Inches(10), Inches(0.5))
        tf = date_box.text_frame
        p = tf.paragraphs[0]
        p.text = author_date
        p.font.size = Pt(12)
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["white"])
    
    # Logo
    if logo_path and Path(logo_path).exists():
        slide.shapes.add_picture(str(logo_path), Inches(11), Inches(0.5), width=Inches(1.8))
    
    return slide


def create_section_divider(prs, section_num, title, subtitle=None, color_key="blue", logo_path=None):
    """Create an enhanced section divider slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(BRAND[color_key])
    
    # Add decorative elements
    add_decorative_shapes(slide, color_key, "circles")
    
    # Large section number
    num_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(3), Inches(2))
    tf = num_box.text_frame
    p = tf.paragraphs[0]
    p.text = f"{section_num:02d}"
    p.font.size = Pt(100)
    p.font.bold = True
    p.font.name = "Arial"
    p.font.color.rgb = hex_to_rgb(BRAND["white"])
    # Set transparency on the text
    
    # Accent line
    line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.8), Inches(3.8),
        Inches(2), Inches(0.08)
    )
    line.fill.solid()
    line.fill.fore_color.rgb = hex_to_rgb(BRAND["yellow"] if color_key != "yellow" else BRAND["white"])
    line.line.fill.background()
    
    # Section title
    text_color = "white" if color_key != "yellow" else "black"
    
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(4.0), Inches(11), Inches(1.5))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.name = "Arial"
    p.font.color.rgb = hex_to_rgb(BRAND[text_color])
    
    # Subtitle
    if subtitle:
        sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(5.5), Inches(10), Inches(0.8))
        tf = sub_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = subtitle
        p.font.size = Pt(18)
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND[text_color])
    
    # Logo
    if logo_path and Path(logo_path).exists():
        slide.shapes.add_picture(str(logo_path), Inches(11), Inches(0.5), width=Inches(1.5))
    
    return slide


def create_overview_slide(prs, title, items, logo_path=None):
    """Create an overview/index slide with visual list."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # White background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    
    add_header_bar(slide, title, logo_path=logo_path)
    
    # Items with colored markers
    colors = ["blue", "red", "green", "purple", "yellow", "blue"]
    
    for i, item in enumerate(items):
        y = 1.8 + i * 0.75
        
        # Number circle
        circle = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(0.8), Inches(y),
            Inches(0.5), Inches(0.5)
        )
        circle.fill.solid()
        circle.fill.fore_color.rgb = hex_to_rgb(BRAND[colors[i % len(colors)]])
        circle.line.fill.background()
        
        # Number text
        num_box = slide.shapes.add_textbox(Inches(0.8), Inches(y + 0.08), Inches(0.5), Inches(0.4))
        tf = num_box.text_frame
        p = tf.paragraphs[0]
        p.text = str(i + 1)
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.name = "Arial"
        text_c = "white" if colors[i % len(colors)] != "yellow" else "black"
        p.font.color.rgb = hex_to_rgb(BRAND[text_c])
        p.alignment = PP_ALIGN.CENTER
        
        # Item text
        text_box = slide.shapes.add_textbox(Inches(1.5), Inches(y + 0.08), Inches(10), Inches(0.5))
        tf = text_box.text_frame
        p = tf.paragraphs[0]
        p.text = item
        p.font.size = Pt(18)
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["black"])
    
    add_footer(slide, section_label="INDEX")
    return slide


def create_executive_summary(prs, title, highlight, boxes, logo_path=None):
    """Create an executive summary slide with 4 boxes."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    
    add_header_bar(slide, title, logo_path=logo_path)
    
    # Highlight text
    if highlight:
        highlight_box = slide.shapes.add_textbox(Inches(0.6), Inches(1.5), Inches(12.1), Inches(0.7))
        tf = highlight_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = highlight
        p.font.size = Pt(13)
        p.font.italic = True
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["muted"])
    
    # Summary boxes
    box_colors = ["blue", "red", "green", "purple"]
    num_boxes = len(boxes)
    box_width = (12.1 - (num_boxes - 1) * 0.25) / num_boxes
    start_y = 2.4
    box_height = 4.5
    
    for i, box in enumerate(boxes):
        x = 0.6 + i * (box_width + 0.25)
        color = box_colors[i % len(box_colors)]
        
        # Box container with shadow effect
        shadow = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x + 0.05), Inches(start_y + 0.05),
            Inches(box_width), Inches(box_height)
        )
        shadow.fill.solid()
        shadow.fill.fore_color.rgb = hex_to_rgb(BRAND["light_gray"])
        shadow.line.fill.background()
        
        # Main container
        container = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x), Inches(start_y),
            Inches(box_width), Inches(box_height)
        )
        container.fill.solid()
        container.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
        container.line.color.rgb = hex_to_rgb(BRAND["light_gray"])
        container.line.width = Pt(1)
        
        # Header bar
        header = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(x), Inches(start_y),
            Inches(box_width), Inches(0.55)
        )
        header.fill.solid()
        header.fill.fore_color.rgb = hex_to_rgb(BRAND[color])
        header.line.fill.background()
        
        # Header text
        header_text = slide.shapes.add_textbox(
            Inches(x + 0.15), Inches(start_y + 0.12),
            Inches(box_width - 0.3), Inches(0.4)
        )
        tf = header_text.text_frame
        p = tf.paragraphs[0]
        p.text = box.get("title", f"Section {i+1}")
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.name = "Arial"
        text_c = "white" if color != "yellow" else "black"
        p.font.color.rgb = hex_to_rgb(BRAND[text_c])
        p.alignment = PP_ALIGN.CENTER
        
        # Issues section
        issues_label = slide.shapes.add_textbox(
            Inches(x + 0.15), Inches(start_y + 0.7),
            Inches(box_width - 0.3), Inches(0.3)
        )
        tf = issues_label.text_frame
        p = tf.paragraphs[0]
        p.text = "ISSUES"
        p.font.size = Pt(9)
        p.font.bold = True
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["red"])
        
        issues_text = slide.shapes.add_textbox(
            Inches(x + 0.15), Inches(start_y + 0.95),
            Inches(box_width - 0.3), Inches(1.6)
        )
        tf = issues_text.text_frame
        tf.word_wrap = True
        for j, issue in enumerate(box.get("issues", [])[:3]):
            if j == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()
            p.text = f"• {issue}"
            p.font.size = Pt(8)
            p.font.name = "Arial"
            p.font.color.rgb = hex_to_rgb(BRAND["black"])
            p.space_before = Pt(3)
        
        # Actions section
        actions_label = slide.shapes.add_textbox(
            Inches(x + 0.15), Inches(start_y + 2.7),
            Inches(box_width - 0.3), Inches(0.3)
        )
        tf = actions_label.text_frame
        p = tf.paragraphs[0]
        p.text = "ACTIONS"
        p.font.size = Pt(9)
        p.font.bold = True
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["green"])
        
        actions_text = slide.shapes.add_textbox(
            Inches(x + 0.15), Inches(start_y + 2.95),
            Inches(box_width - 0.3), Inches(1.4)
        )
        tf = actions_text.text_frame
        tf.word_wrap = True
        for j, action in enumerate(box.get("actions", [])[:3]):
            if j == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()
            p.text = f"• {action}"
            p.font.size = Pt(8)
            p.font.name = "Arial"
            p.font.color.rgb = hex_to_rgb(BRAND["black"])
            p.space_before = Pt(3)
    
    add_footer(slide, section_label="EXECUTIVE SUMMARY")
    return slide


def create_metrics_slide(prs, title, metrics, observation=None, priority=None, section_label=None, logo_path=None):
    """Create a metrics display slide with visual KPI boxes."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    
    add_header_bar(slide, title, priority=priority, logo_path=logo_path)
    
    # Metrics display
    num_metrics = len(metrics)
    metric_width = min(2.2, (12 - (num_metrics - 1) * 0.3) / num_metrics)
    start_x = (13.333 - (num_metrics * metric_width + (num_metrics - 1) * 0.3)) / 2
    metric_colors = ["blue", "green", "red", "purple", "yellow"]
    
    for i, metric in enumerate(metrics):
        x = start_x + i * (metric_width + 0.3)
        color = metric_colors[i % len(metric_colors)]
        
        # Shadow
        shadow = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x + 0.05), Inches(1.85),
            Inches(metric_width), Inches(2.3)
        )
        shadow.fill.solid()
        shadow.fill.fore_color.rgb = hex_to_rgb(BRAND["light_gray"])
        shadow.line.fill.background()
        
        # Main box
        box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x), Inches(1.8),
            Inches(metric_width), Inches(2.3)
        )
        box.fill.solid()
        box.fill.fore_color.rgb = hex_to_rgb(BRAND[color])
        box.line.fill.background()
        
        # Value
        text_c = "white" if color != "yellow" else "black"
        value_box = slide.shapes.add_textbox(
            Inches(x), Inches(2.0),
            Inches(metric_width), Inches(1.2)
        )
        tf = value_box.text_frame
        p = tf.paragraphs[0]
        p.text = metric.get("value", "—")
        p.font.size = Pt(36)
        p.font.bold = True
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND[text_c])
        p.alignment = PP_ALIGN.CENTER
        
        # Label
        label_box = slide.shapes.add_textbox(
            Inches(x + 0.1), Inches(3.2),
            Inches(metric_width - 0.2), Inches(0.8)
        )
        tf = label_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = metric.get("label", "")
        p.font.size = Pt(11)
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND[text_c])
        p.alignment = PP_ALIGN.CENTER
    
    # Observation section
    if observation:
        # Observation box
        obs_container = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(0.6), Inches(4.4),
            Inches(12.1), Inches(2.5)
        )
        obs_container.fill.solid()
        obs_container.fill.fore_color.rgb = hex_to_rgb(BRAND["light_gray"])
        obs_container.line.fill.background()
        
        # Label
        obs_label = slide.shapes.add_textbox(Inches(0.8), Inches(4.55), Inches(3), Inches(0.3))
        tf = obs_label.text_frame
        p = tf.paragraphs[0]
        p.text = "📊 OBSERVATION"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["blue"])
        
        # Text
        obs_text = slide.shapes.add_textbox(Inches(0.8), Inches(4.9), Inches(11.7), Inches(1.9))
        tf = obs_text.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = observation
        p.font.size = Pt(12)
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["muted"])
    
    add_footer(slide, section_label=section_label)
    return slide


def create_comparison_table(prs, title, headers, rows, priority=None, section_label=None, logo_path=None):
    """Create a professional comparison table slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    
    add_header_bar(slide, title, priority=priority, logo_path=logo_path)
    
    # Table
    num_cols = len(headers)
    num_rows = len(rows) + 1
    
    table_width = Inches(12.1)
    row_height = min(0.55, 5.5 / num_rows)
    table_height = Inches(row_height * num_rows)
    
    table = slide.shapes.add_table(
        num_rows, num_cols,
        Inches(0.6), Inches(1.6),
        table_width, table_height
    ).table
    
    # Style header
    for i, header in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header
        cell.fill.solid()
        cell.fill.fore_color.rgb = hex_to_rgb(BRAND["blue"])
        
        para = cell.text_frame.paragraphs[0]
        para.font.size = Pt(11)
        para.font.bold = True
        para.font.name = "Arial"
        para.font.color.rgb = hex_to_rgb(BRAND["white"])
        para.alignment = PP_ALIGN.CENTER
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    
    # Style data rows
    for row_idx, row_data in enumerate(rows):
        for col_idx, cell_data in enumerate(row_data):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = str(cell_data)
            
            # Alternate row colors
            if row_idx % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = hex_to_rgb(BRAND["light_gray"])
            
            para = cell.text_frame.paragraphs[0]
            para.font.size = Pt(10)
            para.font.name = "Arial"
            para.font.color.rgb = hex_to_rgb(BRAND["black"])
            
            # First column left-aligned, rest centered
            if col_idx == 0:
                para.alignment = PP_ALIGN.LEFT
                para.font.bold = True
            else:
                para.alignment = PP_ALIGN.CENTER
            
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            
            # Highlight Construct Digital column
            if col_idx == 1 and row_idx < len(rows):
                cell.fill.solid()
                cell.fill.fore_color.rgb = hex_to_rgb("#E8F0FE")  # Light blue
    
    add_footer(slide, section_label=section_label)
    return slide


def create_two_column_slide(prs, title, left_title, left_items, right_title, right_items, section_label=None, logo_path=None):
    """Create a two-column content slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    
    add_header_bar(slide, title, logo_path=logo_path)
    
    # Left column header
    left_header_bg = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.6), Inches(1.6),
        Inches(5.8), Inches(0.5)
    )
    left_header_bg.fill.solid()
    left_header_bg.fill.fore_color.rgb = hex_to_rgb(BRAND["red"])
    left_header_bg.line.fill.background()
    
    left_header = slide.shapes.add_textbox(Inches(0.7), Inches(1.68), Inches(5.6), Inches(0.4))
    tf = left_header.text_frame
    p = tf.paragraphs[0]
    p.text = left_title
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.name = "Arial"
    p.font.color.rgb = hex_to_rgb(BRAND["white"])
    
    # Left content
    left_content = slide.shapes.add_textbox(Inches(0.6), Inches(2.2), Inches(5.8), Inches(4.5))
    tf = left_content.text_frame
    tf.word_wrap = True
    for i, item in enumerate(left_items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(11)
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["black"])
        p.space_before = Pt(6)
    
    # Right column header
    right_header_bg = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(6.9), Inches(1.6),
        Inches(5.8), Inches(0.5)
    )
    right_header_bg.fill.solid()
    right_header_bg.fill.fore_color.rgb = hex_to_rgb(BRAND["green"])
    right_header_bg.line.fill.background()
    
    right_header = slide.shapes.add_textbox(Inches(7), Inches(1.68), Inches(5.6), Inches(0.4))
    tf = right_header.text_frame
    p = tf.paragraphs[0]
    p.text = right_title
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.name = "Arial"
    p.font.color.rgb = hex_to_rgb(BRAND["white"])
    
    # Right content
    right_content = slide.shapes.add_textbox(Inches(6.9), Inches(2.2), Inches(5.8), Inches(4.5))
    tf = right_content.text_frame
    tf.word_wrap = True
    for i, item in enumerate(right_items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(11)
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["black"])
        p.space_before = Pt(6)
    
    add_footer(slide, section_label=section_label)
    return slide


def create_summary_slide(prs, title, highlight, boxes, section_label=None, logo_path=None):
    """Create a summary slide with issue/action boxes."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    
    add_header_bar(slide, title, logo_path=logo_path)
    
    # Key highlight
    if highlight:
        highlight_bg = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(0.6), Inches(1.5),
            Inches(12.1), Inches(0.8)
        )
        highlight_bg.fill.solid()
        highlight_bg.fill.fore_color.rgb = hex_to_rgb(BRAND["blue"])
        highlight_bg.line.fill.background()
        
        highlight_text = slide.shapes.add_textbox(Inches(0.8), Inches(1.65), Inches(11.7), Inches(0.6))
        tf = highlight_text.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = f"💡 {highlight}"
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["white"])
    
    # Boxes
    box_colors = ["blue", "red", "green", "purple"]
    num_boxes = len(boxes)
    box_width = (12.1 - (num_boxes - 1) * 0.25) / num_boxes
    start_y = 2.5
    box_height = 4.3
    
    for i, box in enumerate(boxes):
        x = 0.6 + i * (box_width + 0.25)
        color = box_colors[i % len(box_colors)]
        
        # Container
        container = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x), Inches(start_y),
            Inches(box_width), Inches(box_height)
        )
        container.fill.solid()
        container.fill.fore_color.rgb = hex_to_rgb(BRAND["light_gray"])
        container.line.fill.background()
        
        # Header
        header = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(x), Inches(start_y),
            Inches(box_width), Inches(0.5)
        )
        header.fill.solid()
        header.fill.fore_color.rgb = hex_to_rgb(BRAND[color])
        header.line.fill.background()
        
        header_text = slide.shapes.add_textbox(
            Inches(x + 0.1), Inches(start_y + 0.1),
            Inches(box_width - 0.2), Inches(0.35)
        )
        tf = header_text.text_frame
        p = tf.paragraphs[0]
        p.text = box.get("title", "")
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.name = "Arial"
        text_c = "white" if color != "yellow" else "black"
        p.font.color.rgb = hex_to_rgb(BRAND[text_c])
        p.alignment = PP_ALIGN.CENTER
        
        # Issues
        issues_y = start_y + 0.6
        issues_label = slide.shapes.add_textbox(
            Inches(x + 0.15), Inches(issues_y),
            Inches(box_width - 0.3), Inches(0.25)
        )
        tf = issues_label.text_frame
        p = tf.paragraphs[0]
        p.text = "⚠️ Issues"
        p.font.size = Pt(9)
        p.font.bold = True
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["red"])
        
        issues_content = slide.shapes.add_textbox(
            Inches(x + 0.15), Inches(issues_y + 0.25),
            Inches(box_width - 0.3), Inches(1.5)
        )
        tf = issues_content.text_frame
        tf.word_wrap = True
        for j, issue in enumerate(box.get("issues", [])[:3]):
            if j == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()
            p.text = f"• {issue}"
            p.font.size = Pt(8)
            p.font.name = "Arial"
            p.font.color.rgb = hex_to_rgb(BRAND["black"])
            p.space_before = Pt(2)
        
        # Actions
        actions_y = start_y + 2.4
        actions_label = slide.shapes.add_textbox(
            Inches(x + 0.15), Inches(actions_y),
            Inches(box_width - 0.3), Inches(0.25)
        )
        tf = actions_label.text_frame
        p = tf.paragraphs[0]
        p.text = "✅ Actions"
        p.font.size = Pt(9)
        p.font.bold = True
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND["green"])
        
        actions_content = slide.shapes.add_textbox(
            Inches(x + 0.15), Inches(actions_y + 0.25),
            Inches(box_width - 0.3), Inches(1.5)
        )
        tf = actions_content.text_frame
        tf.word_wrap = True
        for j, action in enumerate(box.get("actions", [])[:3]):
            if j == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()
            p.text = f"• {action}"
            p.font.size = Pt(8)
            p.font.name = "Arial"
            p.font.color.rgb = hex_to_rgb(BRAND["black"])
            p.space_before = Pt(2)
    
    add_footer(slide, section_label=section_label)
    return slide


def create_kpi_table(prs, title, kpi_data, section_label=None, logo_path=None):
    """Create a KPI/benchmark table with visual indicators."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
    
    add_header_bar(slide, title, logo_path=logo_path)
    
    # Table
    headers = ["Metric", "Current", "Target", "Benchmark"]
    num_cols = len(headers)
    num_rows = len(kpi_data) + 1
    
    table = slide.shapes.add_table(
        num_rows, num_cols,
        Inches(0.6), Inches(1.6),
        Inches(12.1), Inches(num_rows * 0.6)
    ).table
    
    # Header styling
    for i, header in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header
        cell.fill.solid()
        cell.fill.fore_color.rgb = hex_to_rgb(BRAND["blue"])
        
        para = cell.text_frame.paragraphs[0]
        para.font.size = Pt(12)
        para.font.bold = True
        para.font.name = "Arial"
        para.font.color.rgb = hex_to_rgb(BRAND["white"])
        para.alignment = PP_ALIGN.CENTER
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    
    # Data rows
    for row_idx, row_data in enumerate(kpi_data):
        for col_idx, cell_data in enumerate(row_data):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = str(cell_data)
            
            if row_idx % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = hex_to_rgb(BRAND["white"])
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = hex_to_rgb(BRAND["light_gray"])
            
            para = cell.text_frame.paragraphs[0]
            para.font.size = Pt(11)
            para.font.name = "Arial"
            para.font.color.rgb = hex_to_rgb(BRAND["black"])
            
            if col_idx == 0:
                para.alignment = PP_ALIGN.LEFT
                para.font.bold = True
            else:
                para.alignment = PP_ALIGN.CENTER
            
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    
    add_footer(slide, section_label=section_label)
    return slide


def create_closing_slide(prs, message="Thank You.", tagline=None, color_key="blue", logo_path=None):
    """Create an enhanced closing slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(BRAND[color_key])
    
    # Decorative elements
    add_decorative_shapes(slide, color_key, "circles")
    
    # Accent lines
    for y, width in [(3.2, 6), (3.35, 4)]:
        line = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches((13.333 - width) / 2), Inches(y),
            Inches(width), Inches(0.06)
        )
        line.fill.solid()
        line.fill.fore_color.rgb = hex_to_rgb(BRAND["yellow"])
        line.line.fill.background()
    
    # Main message
    text_color = "white" if color_key != "yellow" else "black"
    
    msg_box = slide.shapes.add_textbox(Inches(0), Inches(3.6), SLIDE_WIDTH, Inches(1.5))
    tf = msg_box.text_frame
    p = tf.paragraphs[0]
    p.text = message
    p.font.size = Pt(60)
    p.font.bold = True
    p.font.name = "Arial"
    p.font.color.rgb = hex_to_rgb(BRAND[text_color])
    p.alignment = PP_ALIGN.CENTER
    
    # Tagline
    if tagline:
        tag_box = slide.shapes.add_textbox(Inches(0), Inches(5.3), SLIDE_WIDTH, Inches(0.6))
        tf = tag_box.text_frame
        p = tf.paragraphs[0]
        p.text = tagline
        p.font.size = Pt(16)
        p.font.name = "Arial"
        p.font.color.rgb = hex_to_rgb(BRAND[text_color])
        p.alignment = PP_ALIGN.CENTER
    
    # Logo
    if logo_path and Path(logo_path).exists():
        slide.shapes.add_picture(str(logo_path), Inches(5.5), Inches(1), width=Inches(2.3))
    
    return slide


# ============================================================================
# MAIN PRESENTATION GENERATION
# ============================================================================

def generate_enhanced_seo_presentation():
    """Generate the complete enhanced SEO Audit presentation."""
    
    # Initialize presentation
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT
    
    # Paths
    base_path = Path(__file__).parent
    logo_light = base_path / "construct-pptx/assets/logos/CD-Logo-Light.png"
    logo_dark = base_path / "construct-pptx/assets/logos/CD-Logo-Dark.png"
    
    logo = str(logo_light) if logo_light.exists() else None
    
    section_num = 0
    
    # ========================================================================
    # SLIDE 1: COVER
    # ========================================================================
    create_cover_slide(
        prs,
        title="SEO AUDIT REPORT",
        subtitle="Construct Digital Website Analysis",
        author_date="Audit Period: January 2025 - October 2025",
        color_key="blue",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 2: INDEX
    # ========================================================================
    create_overview_slide(
        prs,
        title="Index",
        items=[
            "Executive Summary",
            "SEO Performance Analysis",
            "Content SEO Analysis",
            "Technical SEO Analysis",
            "Domain Authority Analysis",
            "Plan & Priorities"
        ],
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 3: EXECUTIVE SUMMARY
    # ========================================================================
    create_executive_summary(
        prs,
        title="Executive Summary",
        highlight="Construct Digital's website struggles to attract visitors who don't already know the brand. Heavy reliance on branded search terms means the site captures existing awareness rather than generating new demand.",
        boxes=[
            {
                "title": "GENERAL OVERVIEW [H]",
                "issues": [
                    "Heavy reliance on branded search terms",
                    "Site captures existing awareness only",
                    "Revenue potential uncaptured"
                ],
                "actions": [
                    "Build content for non-branded queries",
                    "Create discovery pathways"
                ]
            },
            {
                "title": "CONTENT SEO [H]",
                "issues": [
                    "Only 105 keywords vs 500+ competitors",
                    "Content fails to address informational queries",
                    "Invisible for high-value search terms"
                ],
                "actions": [
                    "Invest in comprehensive resources",
                    "Target buyer discovery queries"
                ]
            },
            {
                "title": "TECHNICAL SEO [M]",
                "issues": [
                    "70% health score indicates barriers",
                    "379 pages in redirect chains",
                    "415 pages with issues"
                ],
                "actions": [
                    "Consolidate redirect chains",
                    "Fix technical debts"
                ]
            },
            {
                "title": "DOMAIN AUTHORITY [L]",
                "issues": [
                    "Authority 22 vs avg 33-36",
                    "601 referring domains",
                    "Limited trust signals"
                ],
                "actions": [
                    "Pursue quality backlinks",
                    "Build authority via content"
                ]
            }
        ],
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 4: SECTION - SEO PERFORMANCE
    # ========================================================================
    section_num += 1
    create_section_divider(
        prs,
        section_num=section_num,
        title="SEO Performance Analysis",
        subtitle="Traffic Acquisition • User Engagement • Site Health",
        color_key="blue",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 5: TRAFFIC ANALYSIS
    # ========================================================================
    create_metrics_slide(
        prs,
        title="Traffic Foundation Reveals Hidden Dependency",
        metrics=[
            {"value": "69%", "label": "Direct Traffic"},
            {"value": "22%", "label": "Organic Search"},
            {"value": "5%", "label": "Referral"},
            {"value": "2%", "label": "Social"},
            {"value": "2%", "label": "Other"}
        ],
        observation="Construct Digital's traffic mix shows concerning over-reliance on direct visits (69%), while organic search contributes only 22% of total sessions—leaving the site vulnerable to brand awareness fluctuations.",
        priority="H",
        section_label="SEO PERFORMANCE",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 6: SEARCH ANALYSIS
    # ========================================================================
    create_metrics_slide(
        prs,
        title="Visibility Without Action",
        metrics=[
            {"value": "1.4M", "label": "Impressions"},
            {"value": "3,488", "label": "Clicks"},
            {"value": "0.24%", "label": "CTR"},
            {"value": "52", "label": "Avg Position"}
        ],
        observation="Despite generating over 1.4 million impressions, Construct Digital converts only 0.24% of visibility into clicks—revealing a critical disconnect between search presence and user intent.",
        priority="H",
        section_label="SEO PERFORMANCE",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 7: COMPETITIVE BENCHMARKING
    # ========================================================================
    create_comparison_table(
        prs,
        title="Playing Catch-Up in Authority Race",
        headers=["Metrics", "Construct Digital", "OOM", "First Page", "Brew", "MediaOne"],
        rows=[
            ["Authority Score", "22", "36", "35", "36", "33"],
            ["Monthly Traffic", "242", "15,391", "6,386", "2,029", "1,774"],
            ["Total Keywords", "105", "1,191", "503", "289", "898"],
            ["Backlinks", "2,466", "104,625", "13,636", "7,142", "108,366"],
            ["Referring Domains", "601", "1,892", "1,721", "1,420", "5,392"]
        ],
        priority="H",
        section_label="SEO PERFORMANCE",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 8: USER ENGAGEMENT
    # ========================================================================
    create_comparison_table(
        prs,
        title="Quality Visitors Stay Connected",
        headers=["Channel", "Sessions", "Engagement Rate", "Avg. Duration"],
        rows=[
            ["Organic Search", "5,238", "66.87%", "3m 46s"],
            ["Referral", "1,124", "68.59%", "5m 12s"],
            ["Organic Social", "545", "70.28%", "1m 41s"],
            ["Direct", "16,630", "16.15%", "38s"],
            ["Email", "38", "68.42%", "2m 35s"]
        ],
        priority="M",
        section_label="SEO PERFORMANCE",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 9: SITE HEALTH
    # ========================================================================
    create_metrics_slide(
        prs,
        title="Technical Foundation Needs Repair",
        metrics=[
            {"value": "70%", "label": "Site Health"},
            {"value": "841", "label": "Crawled"},
            {"value": "379", "label": "Redirects"},
            {"value": "21", "label": "Broken"},
            {"value": "415", "label": "Issues"}
        ],
        observation="With a 70% site health score—22 points below the top 10% benchmark of 92%—the technical foundation creates unnecessary barriers for search engine crawlers.",
        priority="M",
        section_label="SEO PERFORMANCE",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 10: PERFORMANCE SUMMARY
    # ========================================================================
    create_summary_slide(
        prs,
        title="Summary: Where Construct Digital Stands Today",
        highlight="Captures visitors who already know the brand but remains invisible to prospects actively searching for digital marketing services.",
        boxes=[
            {
                "title": "TRAFFIC ACQUISITION",
                "issues": [
                    "69% from brand-aware visitors",
                    "Most keywords rank page 5+",
                    "Organic only 22% of traffic"
                ],
                "actions": [
                    "Build non-branded content",
                    "Optimize page 2-3 keywords",
                    "Create service landing pages"
                ]
            },
            {
                "title": "MARKET POSITION",
                "issues": [
                    "63x less traffic than leader",
                    "Authority trails by 11 points",
                    "60% traffic outside target"
                ],
                "actions": [
                    "Launch content hub strategy",
                    "Implement local SEO",
                    "Develop thought leadership"
                ]
            },
            {
                "title": "SITE HEALTH",
                "issues": [
                    "379 redirect chains",
                    "21 broken pages",
                    "Only 1/841 pages healthy"
                ],
                "actions": [
                    "Consolidate to direct 301s",
                    "Fix broken pages",
                    "Address 415 flagged issues"
                ]
            }
        ],
        section_label="SEO PERFORMANCE",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 11: SECTION - CONTENT SEO
    # ========================================================================
    section_num += 1
    create_section_divider(
        prs,
        section_num=section_num,
        title="Content SEO Analysis",
        subtitle="Meta Tags • Headings • Keyword Gaps",
        color_key="red",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 12: ON-PAGE ELEMENTS
    # ========================================================================
    create_two_column_slide(
        prs,
        title="On-Page Elements Limit Visibility",
        left_title="Higher Priority Issues",
        left_items=[
            "8 pages canonicalized incorrectly",
            "1 page missing internal outlinks",
            "1 page missing canonical",
            "8 low content pages",
            "21 page titles over 60 characters",
            "2 pages missing H1",
            "11 images over 100KB"
        ],
        right_title="Lower Priority Issues",
        right_items=[
            "42 meta descriptions over 155 chars",
            "15 duplicate H2 tags",
            "84 pages with multiple H2s",
            "13 pages missing H2",
            "6 images missing alt attribute",
            "68 images missing size attributes"
        ],
        section_label="CONTENT SEO",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 13: KEYWORD GAP
    # ========================================================================
    create_comparison_table(
        prs,
        title="1,472 Keywords Handed to Competitors",
        headers=["Keyword", "Volume", "OOM", "First Page", "Construct"],
        rows=[
            ["xiaohongshu", "40,500", "#8", "—", "Not ranking"],
            ["xhs", "27,100", "—", "—", "Not ranking"],
            ["marketing agency", "9,900", "#2", "—", "Not ranking"],
            ["google analytics", "12,100", "—", "—", "Not ranking"],
            ["content marketing", "3,600", "—", "—", "Not ranking"],
            ["digital marketing", "2,900", "—", "#32", "Not ranking"],
            ["web design singapore", "2,900", "#15", "—", "Not ranking"]
        ],
        priority="H",
        section_label="CONTENT SEO",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 14: CONTENT SUMMARY
    # ========================================================================
    create_summary_slide(
        prs,
        title="Summary: Content Visibility Gaps",
        highlight="Limited content library means prospects searching for digital marketing guidance find competitors instead.",
        boxes=[
            {
                "title": "ON-PAGE OPTIMIZATION",
                "issues": [
                    "2 pages lack H1 headings",
                    "42 meta descriptions exceed limits",
                    "8 pages have canonical conflicts"
                ],
                "actions": [
                    "Implement H1 on all service pages",
                    "Rewrite meta within 155 chars",
                    "Resolve canonical conflicts"
                ]
            },
            {
                "title": "KEYWORD COVERAGE",
                "issues": [
                    "1,472 keywords with zero presence",
                    "High-intent queries go to rivals",
                    "Educational content gap exists"
                ],
                "actions": [
                    "Create 10-15 guides for gaps",
                    "Optimize for commercial keywords",
                    "Build topic clusters"
                ]
            }
        ],
        section_label="CONTENT SEO",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 15: SECTION - TECHNICAL SEO
    # ========================================================================
    section_num += 1
    create_section_divider(
        prs,
        section_num=section_num,
        title="Technical SEO Analysis",
        subtitle="Crawlability • Schema • PageSpeed",
        color_key="green",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 16: CRAWLABILITY
    # ========================================================================
    create_metrics_slide(
        prs,
        title="Crawl Efficiency Demands Attention",
        metrics=[
            {"value": "1", "label": "Healthy"},
            {"value": "415", "label": "Issues"},
            {"value": "379", "label": "Redirects"},
            {"value": "21", "label": "Broken"},
            {"value": "25", "label": "Blocked"}
        ],
        observation="With 379 pages trapped in redirect chains and 25 blocked from crawling, significant content may not be efficiently discovered or indexed by search engines.",
        priority="H",
        section_label="TECHNICAL SEO",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 17: TECHNICAL ISSUES
    # ========================================================================
    create_two_column_slide(
        prs,
        title="Accumulated Technical Debt",
        left_title="Higher Priority (Security)",
        left_items=[
            "155 missing Content-Security-Policy",
            "100 unsafe cross-origin links",
            "105 missing Secure Referrer-Policy",
            "49 protocol-relative resource links",
            "50 URLs with uppercase characters"
        ],
        right_title="Medium Priority",
        right_items=[
            "84 pages with multiple H2 tags",
            "68 images missing size attributes",
            "104 internal links with no anchor",
            "42 meta descriptions over 155 chars",
            "15 duplicate H2 tags"
        ],
        section_label="TECHNICAL SEO",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 18: PAGESPEED
    # ========================================================================
    create_comparison_table(
        prs,
        title="Mobile Experience Needs Optimization",
        headers=["Metric", "Desktop", "Mobile", "Status"],
        rows=[
            ["Performance Score", "63", "39", "⚠️ Poor"],
            ["LCP", "2.1s", "19.9s", "❌ Critical"],
            ["FCP", "1.9s", "10.7s", "❌ Poor"],
            ["TBT", "—", "690ms", "⚠️ Needs work"],
            ["CLS", "0.03", "0", "✅ Good"],
            ["Accessibility", "86", "86", "✅ Good"]
        ],
        priority="H",
        section_label="TECHNICAL SEO",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 19: TECHNICAL SUMMARY
    # ========================================================================
    create_summary_slide(
        prs,
        title="Summary: Technical SEO",
        highlight="Technical infrastructure carries accumulated debt—from redirect chains consuming crawl budget to mobile performance scores affecting rankings.",
        boxes=[
            {
                "title": "CRAWL & INDEXING",
                "issues": [
                    "379 redirects waste budget",
                    "21 dead ends from broken pages",
                    "Only 1/841 pages healthy"
                ],
                "actions": [
                    "Consolidate to direct 301s",
                    "Fix/redirect broken pages",
                    "Achieve 85%+ health"
                ]
            },
            {
                "title": "STRUCTURED DATA",
                "issues": [
                    "Only 2 schema types implemented",
                    "Service pages miss features",
                    "Blog lacks Article schema"
                ],
                "actions": [
                    "Implement Article schema",
                    "Deploy Service schema",
                    "Add FAQ schema"
                ]
            },
            {
                "title": "PAGE PERFORMANCE",
                "issues": [
                    "19.9s mobile LCP",
                    "10.7s FCP",
                    "690ms Total Blocking Time"
                ],
                "actions": [
                    "Compress and lazy-load images",
                    "Implement efficient caching",
                    "Eliminate render-blocking"
                ]
            }
        ],
        section_label="TECHNICAL SEO",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 20: SECTION - DOMAIN AUTHORITY
    # ========================================================================
    section_num += 1
    create_section_divider(
        prs,
        section_num=section_num,
        title="Domain Authority Analysis",
        subtitle="Authority Metrics • Link Profile • Competitive Gap",
        color_key="purple",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 21: DOMAIN AUTHORITY
    # ========================================================================
    create_metrics_slide(
        prs,
        title="Authority Gap Limits Competitive Reach",
        metrics=[
            {"value": "22", "label": "Authority Score"},
            {"value": "2,466", "label": "Backlinks"},
            {"value": "601", "label": "Referring Domains"},
            {"value": "33", "label": "Competitor Avg"}
        ],
        observation="Construct Digital's authority score of 22 positions the brand at a competitive disadvantage—where higher-authority competitors can outrank even superior content.",
        priority="L",
        section_label="DOMAIN AUTHORITY",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 22: AUTHORITY SUMMARY
    # ========================================================================
    create_summary_slide(
        prs,
        title="Summary: Domain Authority",
        highlight="Authority score of 22 means the site enters every competitive keyword battle at a disadvantage.",
        boxes=[
            {
                "title": "AUTHORITY POSITION",
                "issues": [
                    "Score 22 vs competitor avg 33",
                    "Only 601 referring domains",
                    "Quality content outranked"
                ],
                "actions": [
                    "Secure 5 editorial links monthly",
                    "Launch digital PR campaigns",
                    "Pursue guest posting"
                ]
            },
            {
                "title": "LINK PROFILE HEALTH",
                "issues": [
                    "Link velocity plateaued",
                    "Competitor acquisition outpaces",
                    "Limited high-authority links"
                ],
                "actions": [
                    "Monthly link prospecting (20+)",
                    "Create linkable assets",
                    "Monitor competitor links"
                ]
            }
        ],
        section_label="DOMAIN AUTHORITY",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 23: SECTION - PLAN & PRIORITIES
    # ========================================================================
    section_num += 1
    create_section_divider(
        prs,
        section_num=section_num,
        title="Plan & Priorities",
        subtitle="Findings Summary • Recommendations • KPIs",
        color_key="blue",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 24: FINDINGS SUMMARY
    # ========================================================================
    create_summary_slide(
        prs,
        title="SEO Audit Findings Summary",
        highlight="Technical remediation and content expansion must work in tandem to unlock Construct Digital's search potential.",
        boxes=[
            {
                "title": "TECHNICAL SEO [H]",
                "issues": [
                    "Site health 70% (below 85%)",
                    "379 redirect chains",
                    "Mobile score 39"
                ],
                "actions": [
                    "Consolidate redirects",
                    "Fix to reach 85% health",
                    "Optimize Core Web Vitals"
                ]
            },
            {
                "title": "CONTENT SEO [H]",
                "issues": [
                    "1,472 keyword gaps",
                    "Only 105 keywords",
                    "Limited research content"
                ],
                "actions": [
                    "Create 10-15 guides",
                    "Optimize meta tags",
                    "Build topic clusters"
                ]
            },
            {
                "title": "DOMAIN AUTHORITY [M]",
                "issues": [
                    "Score 22 (11 below avg)",
                    "601 referring domains",
                    "No link program"
                ],
                "actions": [
                    "5 editorial links monthly",
                    "Launch digital PR",
                    "Create linkable assets"
                ]
            }
        ],
        section_label="PLAN & PRIORITIES",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 25: KPI & BENCHMARKS
    # ========================================================================
    create_kpi_table(
        prs,
        title="KPI & Benchmark Targets",
        kpi_data=[
            ["Organic Traffic CTR", "0.24%", "+1% (1.24%)", "3-5% industry avg"],
            ["Ranking Position", "52", "10-50% improve", "Position 1-10"],
            ["Organic Sessions", "5,238", "+15% improve", "—"],
            ["Site Health Score", "70%", "85%+", "92% (Top 10%)"],
            ["Mobile Performance", "39", "50+", "90+ best practice"]
        ],
        section_label="PLAN & PRIORITIES",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 26: RECOMMENDATIONS
    # ========================================================================
    create_two_column_slide(
        prs,
        title="Recommendations: Strong Foundation, Smarter Content",
        left_title="Strengthening SEO Foundation",
        left_items=[
            "Optimise metadata, H1s, ALT text",
            "Address critical technical issues",
            "Monitor and disavow toxic backlinks",
            "Fix redirect chains and broken pages",
            "Improve mobile page speed performance"
        ],
        right_title="Sharpening Content Focus",
        right_items=[
            "Refocus on MOFU and BOFU keywords",
            "Map high-intent queries to content plan",
            "Reorganise information architecture",
            "Build pillar-cluster hubs",
            "Expand reach for non-brand keywords"
        ],
        section_label="PLAN & PRIORITIES",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 27: THANK YOU
    # ========================================================================
    create_closing_slide(
        prs,
        message="Thank You.",
        tagline="CONSTRUCT DIGITAL | IMPACT Framework for B2B Marketing",
        color_key="blue",
        logo_path=logo
    )
    
    # Save presentation
    output_path = base_path / "output" / "SEO_Audit_Enhanced.pptx"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(output_path))
    
    print(f"✅ Enhanced presentation saved to: {output_path}")
    print(f"   Total slides: {len(prs.slides)}")
    return str(output_path)


if __name__ == "__main__":
    generate_enhanced_seo_presentation()
