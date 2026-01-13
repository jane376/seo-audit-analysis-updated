#!/usr/bin/env python3
"""
Generate SEO Audit PowerPoint Presentation
Applies Construct Digital branding from brand-config.json
Structure follows the SEO Audit Template flow
"""

import json
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.xmlchemy import OxmlElement
from pptx.oxml.ns import qn


# ============================================================================
# BRAND CONFIGURATION
# ============================================================================

BRAND_COLORS = {
    "blue": "#1E5AA8",
    "red": "#CC0000",
    "green": "#00852B",
    "yellow": "#FAC80A",
    "purple": "#901F76",
    "black": "#000000",
    "white": "#FFFFFF",
    "muted": "#434343",
    "alt_bg": "#F2F2F2"
}

SECTION_COLORS = ["blue", "red", "green", "purple"]

FONT_HEADING = "Arial"
FONT_BODY = "Arial"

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


def add_background(slide, color_key="white"):
    """Add solid background color to slide."""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS[color_key])


def add_logo(slide, prs, logo_path, position="top_right", size=1.2):
    """Add logo to slide."""
    if not Path(logo_path).exists():
        return
    
    width = Inches(size)
    
    if position == "top_right":
        left = prs.slide_width - width - Inches(0.5)
        top = Inches(0.3)
    elif position == "bottom_left":
        left = Inches(0.5)
        top = prs.slide_height - Inches(0.8)
    else:
        left = Inches(0.5)
        top = Inches(0.3)
    
    slide.shapes.add_picture(str(logo_path), left, top, width=width)


def create_title_slide(prs, title, subtitle, author_date, color_key="blue", logo_path=None):
    """Create a title/cover slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    add_background(slide, color_key)
    
    # Determine text color based on background
    text_color = "white" if color_key != "yellow" else "black"
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(2.5), Inches(11.7), Inches(1.5))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.name = FONT_HEADING
    p.font.color.rgb = hex_to_rgb(BRAND_COLORS[text_color])
    p.alignment = PP_ALIGN.LEFT
    
    # Subtitle
    if subtitle:
        sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(4.2), Inches(11.7), Inches(1))
        tf = sub_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = subtitle
        p.font.size = Pt(24)
        p.font.name = FONT_BODY
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS[text_color])
        p.alignment = PP_ALIGN.LEFT
    
    # Author/Date
    if author_date:
        date_box = slide.shapes.add_textbox(Inches(0.8), Inches(6.3), Inches(11.7), Inches(0.5))
        tf = date_box.text_frame
        p = tf.paragraphs[0]
        p.text = author_date
        p.font.size = Pt(14)
        p.font.name = FONT_BODY
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS[text_color])
        p.alignment = PP_ALIGN.LEFT
    
    # Add logo (light version for dark backgrounds)
    if logo_path:
        add_logo(slide, prs, logo_path, "top_right", 1.5)
    
    return slide


def create_section_divider(prs, title, subtitle=None, color_key="blue", logo_path=None):
    """Create a section divider slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide, color_key)
    
    text_color = "white" if color_key != "yellow" else "black"
    
    # Section title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(3), Inches(11.7), Inches(1.5))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(42)
    p.font.bold = True
    p.font.name = FONT_HEADING
    p.font.color.rgb = hex_to_rgb(BRAND_COLORS[text_color])
    p.alignment = PP_ALIGN.LEFT
    
    # Subtitle
    if subtitle:
        sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(4.5), Inches(11.7), Inches(1))
        tf = sub_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = subtitle
        p.font.size = Pt(20)
        p.font.name = FONT_BODY
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS[text_color])
        p.alignment = PP_ALIGN.LEFT
    
    if logo_path:
        add_logo(slide, prs, logo_path, "top_right", 1.2)
    
    return slide


def create_content_slide(prs, title, content_blocks, priority=None, logo_path=None):
    """Create a content slide with title and content blocks."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide, "white")
    
    # Title bar with blue accent
    title_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2))
    title_bar.fill.solid()
    title_bar.fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS["blue"])
    title_bar.line.fill.background()
    
    # Title text
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.35), Inches(10), Inches(0.7))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.name = FONT_HEADING
    p.font.color.rgb = hex_to_rgb(BRAND_COLORS["white"])
    
    # Priority indicator
    if priority:
        priority_colors = {"H": "red", "M": "yellow", "L": "green", "C": "purple"}
        priority_color = priority_colors.get(priority, "blue")
        
        priority_box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, 
            Inches(11.5), Inches(0.4), Inches(0.6), Inches(0.45)
        )
        priority_box.fill.solid()
        priority_box.fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS[priority_color])
        priority_box.line.fill.background()
        
        priority_text = slide.shapes.add_textbox(Inches(11.5), Inches(0.42), Inches(0.6), Inches(0.4))
        tf = priority_text.text_frame
        p = tf.paragraphs[0]
        p.text = priority
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.name = FONT_HEADING
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS["white"] if priority_color != "yellow" else BRAND_COLORS["black"])
        p.alignment = PP_ALIGN.CENTER
    
    # Content area
    y_offset = 1.5
    for block in content_blocks:
        if block.get("type") == "heading":
            text_box = slide.shapes.add_textbox(Inches(0.5), Inches(y_offset), Inches(12.3), Inches(0.5))
            tf = text_box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = block.get("text", "")
            p.font.size = Pt(18)
            p.font.bold = True
            p.font.name = FONT_HEADING
            p.font.color.rgb = hex_to_rgb(BRAND_COLORS["blue"])
            y_offset += 0.5
            
        elif block.get("type") == "paragraph":
            text_box = slide.shapes.add_textbox(Inches(0.5), Inches(y_offset), Inches(12.3), Inches(1))
            tf = text_box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = block.get("text", "")
            p.font.size = Pt(14)
            p.font.name = FONT_BODY
            p.font.color.rgb = hex_to_rgb(BRAND_COLORS["black"])
            y_offset += 0.8
            
        elif block.get("type") == "bullets":
            text_box = slide.shapes.add_textbox(Inches(0.5), Inches(y_offset), Inches(12.3), Inches(3))
            tf = text_box.text_frame
            tf.word_wrap = True
            
            for i, bullet in enumerate(block.get("items", [])):
                if i == 0:
                    p = tf.paragraphs[0]
                else:
                    p = tf.add_paragraph()
                p.text = f"• {bullet}"
                p.font.size = Pt(13)
                p.font.name = FONT_BODY
                p.font.color.rgb = hex_to_rgb(BRAND_COLORS["black"])
                p.space_before = Pt(6)
            y_offset += len(block.get("items", [])) * 0.35
    
    if logo_path:
        add_logo(slide, prs, logo_path.replace("Light", "Dark"), "top_right", 1.0)
    
    return slide


def create_two_column_slide(prs, title, left_title, left_content, right_title, right_content, logo_path=None):
    """Create a two-column content slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide, "white")
    
    # Title bar
    title_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2))
    title_bar.fill.solid()
    title_bar.fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS["blue"])
    title_bar.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.35), Inches(12), Inches(0.7))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.name = FONT_HEADING
    p.font.color.rgb = hex_to_rgb(BRAND_COLORS["white"])
    
    # Left column
    left_header = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(5.8), Inches(0.5))
    tf = left_header.text_frame
    p = tf.paragraphs[0]
    p.text = left_title
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.name = FONT_HEADING
    p.font.color.rgb = hex_to_rgb(BRAND_COLORS["blue"])
    
    left_body = slide.shapes.add_textbox(Inches(0.5), Inches(2.1), Inches(5.8), Inches(4.5))
    tf = left_body.text_frame
    tf.word_wrap = True
    for i, item in enumerate(left_content):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(12)
        p.font.name = FONT_BODY
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS["black"])
        p.space_before = Pt(6)
    
    # Right column
    right_header = slide.shapes.add_textbox(Inches(6.8), Inches(1.5), Inches(5.8), Inches(0.5))
    tf = right_header.text_frame
    p = tf.paragraphs[0]
    p.text = right_title
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.name = FONT_HEADING
    p.font.color.rgb = hex_to_rgb(BRAND_COLORS["green"])
    
    right_body = slide.shapes.add_textbox(Inches(6.8), Inches(2.1), Inches(5.8), Inches(4.5))
    tf = right_body.text_frame
    tf.word_wrap = True
    for i, item in enumerate(right_content):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(12)
        p.font.name = FONT_BODY
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS["black"])
        p.space_before = Pt(6)
    
    if logo_path:
        add_logo(slide, prs, logo_path.replace("Light", "Dark"), "top_right", 1.0)
    
    return slide


def create_summary_boxes_slide(prs, title, boxes, highlight=None, logo_path=None):
    """Create a slide with summary boxes (like the Issues/Actions format)."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide, "white")
    
    # Title bar
    title_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2))
    title_bar.fill.solid()
    title_bar.fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS["blue"])
    title_bar.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.35), Inches(12), Inches(0.7))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.name = FONT_HEADING
    p.font.color.rgb = hex_to_rgb(BRAND_COLORS["white"])
    
    # Key highlight
    if highlight:
        highlight_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.4), Inches(12.3), Inches(0.8))
        tf = highlight_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = highlight
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.name = FONT_BODY
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS["muted"])
    
    # Create boxes
    box_colors = ["blue", "red", "green", "purple"]
    num_boxes = len(boxes)
    box_width = (12.3 - (num_boxes - 1) * 0.3) / num_boxes
    start_y = 2.4 if highlight else 1.6
    
    for i, box in enumerate(boxes):
        x = 0.5 + i * (box_width + 0.3)
        
        # Box header
        header_shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(x), Inches(start_y), Inches(box_width), Inches(0.5)
        )
        header_shape.fill.solid()
        header_shape.fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS[box_colors[i % len(box_colors)]])
        header_shape.line.fill.background()
        
        header_text = slide.shapes.add_textbox(Inches(x), Inches(start_y + 0.08), Inches(box_width), Inches(0.4))
        tf = header_text.text_frame
        p = tf.paragraphs[0]
        p.text = box.get("title", f"Box {i+1}")
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.name = FONT_HEADING
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS["white"])
        p.alignment = PP_ALIGN.CENTER
        
        # Box content
        content_box = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(x), Inches(start_y + 0.5), Inches(box_width), Inches(4.2)
        )
        content_box.fill.solid()
        content_box.fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS["alt_bg"])
        content_box.line.fill.background()
        
        # Issues section
        if box.get("issues"):
            issues_label = slide.shapes.add_textbox(Inches(x + 0.1), Inches(start_y + 0.6), Inches(box_width - 0.2), Inches(0.3))
            tf = issues_label.text_frame
            p = tf.paragraphs[0]
            p.text = "Issues:"
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.name = FONT_HEADING
            p.font.color.rgb = hex_to_rgb(BRAND_COLORS["red"])
            
            issues_text = slide.shapes.add_textbox(Inches(x + 0.1), Inches(start_y + 0.9), Inches(box_width - 0.2), Inches(1.8))
            tf = issues_text.text_frame
            tf.word_wrap = True
            for j, issue in enumerate(box.get("issues", [])[:3]):
                if j == 0:
                    p = tf.paragraphs[0]
                else:
                    p = tf.add_paragraph()
                p.text = f"• {issue}"
                p.font.size = Pt(9)
                p.font.name = FONT_BODY
                p.font.color.rgb = hex_to_rgb(BRAND_COLORS["black"])
                p.space_before = Pt(3)
        
        # Actions section
        if box.get("actions"):
            actions_label = slide.shapes.add_textbox(Inches(x + 0.1), Inches(start_y + 2.8), Inches(box_width - 0.2), Inches(0.3))
            tf = actions_label.text_frame
            p = tf.paragraphs[0]
            p.text = "Actions:"
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.name = FONT_HEADING
            p.font.color.rgb = hex_to_rgb(BRAND_COLORS["green"])
            
            actions_text = slide.shapes.add_textbox(Inches(x + 0.1), Inches(start_y + 3.1), Inches(box_width - 0.2), Inches(1.5))
            tf = actions_text.text_frame
            tf.word_wrap = True
            for j, action in enumerate(box.get("actions", [])[:3]):
                if j == 0:
                    p = tf.paragraphs[0]
                else:
                    p = tf.add_paragraph()
                p.text = f"• {action}"
                p.font.size = Pt(9)
                p.font.name = FONT_BODY
                p.font.color.rgb = hex_to_rgb(BRAND_COLORS["black"])
                p.space_before = Pt(3)
    
    if logo_path:
        add_logo(slide, prs, logo_path.replace("Light", "Dark"), "top_right", 1.0)
    
    return slide


def create_table_slide(prs, title, headers, rows, priority=None, logo_path=None):
    """Create a slide with a data table."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide, "white")
    
    # Title bar
    title_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2))
    title_bar.fill.solid()
    title_bar.fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS["blue"])
    title_bar.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.35), Inches(12), Inches(0.7))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.name = FONT_HEADING
    p.font.color.rgb = hex_to_rgb(BRAND_COLORS["white"])
    
    # Priority indicator
    if priority:
        priority_colors = {"H": "red", "M": "yellow", "L": "green", "C": "purple"}
        priority_color = priority_colors.get(priority, "blue")
        
        priority_box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, 
            Inches(11.5), Inches(0.4), Inches(0.6), Inches(0.45)
        )
        priority_box.fill.solid()
        priority_box.fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS[priority_color])
        priority_box.line.fill.background()
        
        priority_text = slide.shapes.add_textbox(Inches(11.5), Inches(0.42), Inches(0.6), Inches(0.4))
        tf = priority_text.text_frame
        p = tf.paragraphs[0]
        p.text = priority
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.name = FONT_HEADING
        text_c = "white" if priority_color != "yellow" else "black"
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS[text_c])
        p.alignment = PP_ALIGN.CENTER
    
    # Create table
    num_cols = len(headers)
    num_rows = len(rows) + 1  # +1 for header row
    
    table_width = Inches(12.3)
    table_height = Inches(min(5.5, 0.4 + num_rows * 0.45))
    
    table = slide.shapes.add_table(
        num_rows, num_cols,
        Inches(0.5), Inches(1.5),
        table_width, table_height
    ).table
    
    # Style header row
    for i, header in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header
        cell.fill.solid()
        cell.fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS["blue"])
        
        para = cell.text_frame.paragraphs[0]
        para.font.size = Pt(11)
        para.font.bold = True
        para.font.name = FONT_HEADING
        para.font.color.rgb = hex_to_rgb(BRAND_COLORS["white"])
        para.alignment = PP_ALIGN.CENTER
    
    # Style data rows
    for row_idx, row_data in enumerate(rows):
        for col_idx, cell_data in enumerate(row_data):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = str(cell_data)
            
            # Alternate row colors
            if row_idx % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS["white"])
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS["alt_bg"])
            
            para = cell.text_frame.paragraphs[0]
            para.font.size = Pt(10)
            para.font.name = FONT_BODY
            para.font.color.rgb = hex_to_rgb(BRAND_COLORS["black"])
            para.alignment = PP_ALIGN.CENTER if col_idx > 0 else PP_ALIGN.LEFT
    
    if logo_path:
        add_logo(slide, prs, logo_path.replace("Light", "Dark"), "top_right", 1.0)
    
    return slide


def create_metrics_slide(prs, title, metrics, observation=None, priority=None, logo_path=None):
    """Create a slide with key metrics display."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide, "white")
    
    # Title bar
    title_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2))
    title_bar.fill.solid()
    title_bar.fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS["blue"])
    title_bar.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.35), Inches(12), Inches(0.7))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.name = FONT_HEADING
    p.font.color.rgb = hex_to_rgb(BRAND_COLORS["white"])
    
    # Priority indicator
    if priority:
        priority_colors = {"H": "red", "M": "yellow", "L": "green", "C": "purple"}
        priority_color = priority_colors.get(priority, "blue")
        
        priority_box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, 
            Inches(11.5), Inches(0.4), Inches(0.6), Inches(0.45)
        )
        priority_box.fill.solid()
        priority_box.fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS[priority_color])
        priority_box.line.fill.background()
        
        priority_text = slide.shapes.add_textbox(Inches(11.5), Inches(0.42), Inches(0.6), Inches(0.4))
        tf = priority_text.text_frame
        p = tf.paragraphs[0]
        p.text = priority
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.name = FONT_HEADING
        text_c = "white" if priority_color != "yellow" else "black"
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS[text_c])
        p.alignment = PP_ALIGN.CENTER
    
    # Metrics boxes
    num_metrics = len(metrics)
    metric_width = min(2.5, (12 - (num_metrics - 1) * 0.3) / num_metrics)
    start_x = (13.333 - (num_metrics * metric_width + (num_metrics - 1) * 0.3)) / 2
    
    metric_colors = ["blue", "green", "red", "purple", "yellow"]
    
    for i, metric in enumerate(metrics):
        x = start_x + i * (metric_width + 0.3)
        
        # Metric box
        box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x), Inches(1.8), Inches(metric_width), Inches(2)
        )
        box.fill.solid()
        box.fill.fore_color.rgb = hex_to_rgb(BRAND_COLORS[metric_colors[i % len(metric_colors)]])
        box.line.fill.background()
        
        # Metric value
        value_box = slide.shapes.add_textbox(Inches(x), Inches(2.0), Inches(metric_width), Inches(1))
        tf = value_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = metric.get("value", "—")
        p.font.size = Pt(32)
        p.font.bold = True
        p.font.name = FONT_HEADING
        text_c = "white" if metric_colors[i % len(metric_colors)] != "yellow" else "black"
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS[text_c])
        p.alignment = PP_ALIGN.CENTER
        
        # Metric label
        label_box = slide.shapes.add_textbox(Inches(x), Inches(3.0), Inches(metric_width), Inches(0.6))
        tf = label_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = metric.get("label", "")
        p.font.size = Pt(11)
        p.font.name = FONT_BODY
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS[text_c])
        p.alignment = PP_ALIGN.CENTER
    
    # Observation
    if observation:
        obs_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.3), Inches(12.3), Inches(2.5))
        tf = obs_box.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = "OBSERVATION:"
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.name = FONT_HEADING
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS["blue"])
        
        p = tf.add_paragraph()
        p.text = observation
        p.font.size = Pt(12)
        p.font.name = FONT_BODY
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS["muted"])
        p.space_before = Pt(8)
    
    if logo_path:
        add_logo(slide, prs, logo_path.replace("Light", "Dark"), "top_right", 1.0)
    
    return slide


def create_closing_slide(prs, message="Thank You.", tagline=None, logo_path=None):
    """Create a closing/thank you slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide, "blue")
    
    # Thank you text
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(3), Inches(11.7), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = message
    p.font.size = Pt(56)
    p.font.bold = True
    p.font.name = FONT_HEADING
    p.font.color.rgb = hex_to_rgb(BRAND_COLORS["white"])
    p.alignment = PP_ALIGN.CENTER
    
    if tagline:
        tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(5), Inches(11.7), Inches(0.5))
        tf = tag_box.text_frame
        p = tf.paragraphs[0]
        p.text = tagline
        p.font.size = Pt(18)
        p.font.name = FONT_BODY
        p.font.color.rgb = hex_to_rgb(BRAND_COLORS["white"])
        p.alignment = PP_ALIGN.CENTER
    
    if logo_path:
        add_logo(slide, prs, logo_path, "top_right", 1.5)
    
    return slide


# ============================================================================
# MAIN PRESENTATION GENERATION
# ============================================================================

def generate_seo_audit_presentation():
    """Generate the complete SEO Audit presentation."""
    
    # Initialize presentation
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT
    
    # Paths
    base_path = Path(__file__).parent
    logo_light = base_path / "construct-pptx/assets/logos/CD-Logo-Light.png"
    logo_dark = base_path / "construct-pptx/assets/logos/CD-Logo-Dark.png"
    
    logo = str(logo_light) if logo_light.exists() else None
    
    # ========================================================================
    # SLIDE 1: COVER
    # ========================================================================
    create_title_slide(
        prs,
        title="SEO AUDIT REPORT",
        subtitle="Construct Digital",
        author_date="Audit Period: January 2025 - October 2025 | Prepared by: Construct Digital",
        color_key="blue",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 2: SEO AUDIT OVERVIEW
    # ========================================================================
    create_content_slide(
        prs,
        title="SEO Audit Overview",
        content_blocks=[
            {"type": "heading", "text": "Purpose of Audit"},
            {"type": "paragraph", "text": "To assess the SEO health and performance of Construct Digital, track any issues and identify opportunities to refine strategies and set priorities for sustaining and enhancing SEO performance."},
            {"type": "heading", "text": "Tools Used"},
            {"type": "paragraph", "text": "SEMRush, Ahrefs, Google Search Console, Google PageSpeed Insights, Google Rich Results, and Google Analytics"},
            {"type": "heading", "text": "Areas of SEO Audit"},
            {"type": "bullets", "items": [
                "TECHNICAL SEO: Elements affecting development level tasks",
                "CONTENT SEO: Concepts related to content on webpage",
                "DOMAIN AUTHORITY: Off-page activities that boost website's authority"
            ]},
            {"type": "heading", "text": "Priority Classification"},
            {"type": "bullets", "items": [
                "L (Low) - Minor issues, schedule for later",
                "M (Medium) - Important but not urgent",
                "H (High) - Significant impact, prioritize soon",
                "C (Critical) - Requires immediate attention"
            ]}
        ],
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 3: INDEX
    # ========================================================================
    create_content_slide(
        prs,
        title="Index",
        content_blocks=[
            {"type": "bullets", "items": [
                "1. Executive Summary",
                "2. Current Performance Analysis",
                "3. Content SEO Analysis",
                "4. Technical SEO Analysis",
                "5. Domain Authority Analysis",
                "6. Plan & Priorities"
            ]}
        ],
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 4: EXECUTIVE SUMMARY
    # ========================================================================
    create_summary_boxes_slide(
        prs,
        title="Executive Summary",
        highlight="Construct Digital's website struggles to attract visitors who don't already know the brand. The heavy reliance on branded search terms means the site captures existing awareness rather than generating new demand.",
        boxes=[
            {
                "title": "GENERAL [H]",
                "issues": [
                    "Heavy reliance on branded search terms",
                    "Site captures existing awareness rather than generating demand",
                    "Revenue potential uncaptured from prospects"
                ],
                "actions": [
                    "Build content targeting non-branded queries",
                    "Create discovery pathways for new prospects"
                ]
            },
            {
                "title": "CONTENT [H]",
                "issues": [
                    "Only 105 organic keywords vs 500-1,100+ for competitors",
                    "Content library fails to address informational queries",
                    "Site invisible for high-value search terms"
                ],
                "actions": [
                    "Invest in comprehensive resource libraries",
                    "Target early-stage buyer discovery queries"
                ]
            },
            {
                "title": "TECHNICAL [M]",
                "issues": [
                    "70% health score indicates crawl barriers",
                    "379 pages affected by redirect chains",
                    "21 broken URLs, 415 pages with issues"
                ],
                "actions": [
                    "Consolidate redirect chains",
                    "Fix technical debts affecting rankings"
                ]
            },
            {
                "title": "AUTHORITY [L]",
                "issues": [
                    "Authority score of 22 vs competitor avg of 33-36",
                    "601 referring domains vs avg 1,500+",
                    "Limited trust signals for competitive keywords"
                ],
                "actions": [
                    "Pursue high-quality backlinks",
                    "Build authority through content and PR"
                ]
            }
        ],
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 5: SECTION DIVIDER - SEO PERFORMANCE ANALYSIS
    # ========================================================================
    create_section_divider(
        prs,
        title="SEO Performance Analysis",
        subtitle="Current Traffic • User Engagement • Site Health",
        color_key="blue",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 6: ORGANIC TRAFFIC ANALYSIS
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
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 7: GOOGLE SEARCH ANALYSIS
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
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 8: COMPETITIVE BENCHMARKING
    # ========================================================================
    create_table_slide(
        prs,
        title="Playing Catch-Up in Authority Race",
        headers=["Metrics", "Construct Digital", "OOM", "First Page", "Brew Interactive", "MediaOne"],
        rows=[
            ["Authority Score", "22", "36", "35", "36", "33"],
            ["Monthly Traffic", "242", "15,391", "6,386", "2,029", "1,774"],
            ["Total Keywords", "105", "1,191", "503", "289", "898"],
            ["Backlinks", "2,466", "104,625", "13,636", "7,142", "108,366"],
            ["Referring Domains", "601", "1,892", "1,721", "1,420", "5,392"]
        ],
        priority="H",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 9: USER ENGAGEMENT
    # ========================================================================
    create_table_slide(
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
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 10: SITE HEALTH
    # ========================================================================
    create_metrics_slide(
        prs,
        title="Technical Foundation Needs Repair",
        metrics=[
            {"value": "70%", "label": "Site Health Score"},
            {"value": "841", "label": "Pages Crawled"},
            {"value": "379", "label": "Redirects"},
            {"value": "21", "label": "Broken Pages"},
            {"value": "415", "label": "Pages w/ Issues"}
        ],
        observation="With a 70% site health score—22 points below the top 10% benchmark of 92%—the technical foundation creates unnecessary barriers for search engine crawlers.",
        priority="M",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 11: SUMMARY - WHERE WE STAND
    # ========================================================================
    create_summary_boxes_slide(
        prs,
        title="Summary: Where Construct Digital Stands Today",
        highlight="Construct Digital captures visitors who already know the brand but remains invisible to prospects actively searching for digital marketing services.",
        boxes=[
            {
                "title": "TRAFFIC ACQUISITION",
                "issues": [
                    "69% traffic from brand-aware visitors",
                    "Most keywords rank on page 5+",
                    "Organic only 22% of traffic"
                ],
                "actions": [
                    "Build content for non-branded queries",
                    "Optimize page 2-3 keywords",
                    "Create service-specific landing pages"
                ]
            },
            {
                "title": "MARKET POSITION",
                "issues": [
                    "63x less traffic than market leader",
                    "Authority score trails by 11 points",
                    "60% traffic from outside target market"
                ],
                "actions": [
                    "Launch content hub targeting keyword gaps",
                    "Implement local SEO for Singapore",
                    "Develop thought leadership content"
                ]
            },
            {
                "title": "SITE HEALTH",
                "issues": [
                    "379 redirect chains waste crawl budget",
                    "21 broken pages create dead ends",
                    "Only 1 of 841 pages fully healthy"
                ],
                "actions": [
                    "Consolidate redirects to direct 301s",
                    "Fix broken pages with proper redirects",
                    "Address 415 flagged issues"
                ]
            }
        ],
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 12: SECTION DIVIDER - CONTENT SEO
    # ========================================================================
    create_section_divider(
        prs,
        title="Content SEO Analysis",
        subtitle="Meta Tags • Headings • Keyword Gaps",
        color_key="red",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 13: META TAGS & HEADINGS
    # ========================================================================
    create_two_column_slide(
        prs,
        title="On-Page Elements Limit Visibility",
        left_title="Higher Priority Issues",
        left_content=[
            "8 pages canonicalized incorrectly",
            "1 page missing internal outlinks",
            "1 page missing canonical",
            "8 low content pages",
            "21 page titles over 60 characters",
            "2 pages missing H1",
            "11 images over 100KB"
        ],
        right_title="Lower Priority Issues",
        right_content=[
            "42 meta descriptions over 155 chars",
            "15 duplicate H2 tags",
            "84 pages with multiple H2s",
            "13 pages missing H2",
            "6 images missing alt attribute",
            "68 images missing size attributes",
            "104 internal links with no anchor text"
        ],
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 14: KEYWORD GAP ANALYSIS
    # ========================================================================
    create_table_slide(
        prs,
        title="1,472 Keywords Handed to Competitors",
        headers=["Keyword", "Volume", "OOM Rank", "First Page", "Construct"],
        rows=[
            ["xiaohongshu", "40,500", "#8", "—", "Not ranking"],
            ["xhs", "27,100", "—", "—", "Not ranking"],
            ["marketing agency", "9,900", "#2", "—", "Not ranking"],
            ["google analytics", "12,100", "—", "—", "Not ranking"],
            ["content marketing agency", "3,600", "—", "—", "Not ranking"],
            ["digital marketing", "2,900", "—", "#32", "Not ranking"],
            ["web design singapore", "2,900", "#15", "—", "Not ranking"]
        ],
        priority="H",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 15: CONTENT SUMMARY
    # ========================================================================
    create_summary_boxes_slide(
        prs,
        title="Summary: Content Visibility Gaps",
        highlight="Construct Digital's limited content library means prospects searching for digital marketing guidance find competitors instead.",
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
                    "Rewrite meta descriptions within 155 chars",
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
                    "Create 10-15 guides targeting gaps",
                    "Optimize service pages for commercial keywords",
                    "Build topic clusters around core services"
                ]
            }
        ],
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 16: SECTION DIVIDER - TECHNICAL SEO
    # ========================================================================
    create_section_divider(
        prs,
        title="Technical SEO Analysis",
        subtitle="Crawlability • Schema • PageSpeed",
        color_key="green",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 17: CRAWLABILITY ANALYSIS
    # ========================================================================
    create_metrics_slide(
        prs,
        title="Crawl Efficiency Demands Attention",
        metrics=[
            {"value": "1", "label": "Healthy Pages"},
            {"value": "415", "label": "Have Issues"},
            {"value": "379", "label": "Redirects"},
            {"value": "21", "label": "Broken"},
            {"value": "25", "label": "Blocked"}
        ],
        observation="With 379 pages trapped in redirect chains and 25 blocked from crawling, significant content may not be efficiently discovered or indexed by search engines.",
        priority="H",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 18: TECHNICAL ISSUES OVERVIEW
    # ========================================================================
    create_two_column_slide(
        prs,
        title="Accumulated Technical Debt",
        left_title="Higher Priority (Security)",
        left_content=[
            "155 pages missing Content-Security-Policy",
            "100 unsafe cross-origin links",
            "105 missing Secure Referrer-Policy",
            "49 protocol-relative resource links",
            "50 URLs with uppercase characters",
            "50 pages with high external outlinks"
        ],
        right_title="Medium Priority",
        right_content=[
            "84 pages with multiple H2 tags",
            "68 images missing size attributes",
            "104 internal links with no anchor",
            "42 meta descriptions over 155 chars",
            "15 duplicate H2 tags",
            "11 images over 100KB"
        ],
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 19: SCHEMA MARKUP
    # ========================================================================
    create_content_slide(
        prs,
        title="Structured Data Foundation Established",
        content_blocks=[
            {"type": "heading", "text": "Current Schema Status"},
            {"type": "bullets", "items": [
                "✅ Organization schema: Valid (1 item)",
                "✅ Review Snippets schema: Valid (1 item)"
            ]},
            {"type": "heading", "text": "Expansion Opportunities"},
            {"type": "bullets", "items": [
                "Article schema for blog posts",
                "Service schema for service pages",
                "FAQ schema for common questions",
                "BreadcrumbList schema for navigation"
            ]},
            {"type": "paragraph", "text": "The foundation for structured data is properly implemented. Expanding schema types would enhance visibility for service pages, blog articles, and FAQ content."}
        ],
        priority="L",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 20: PAGESPEED INSIGHTS
    # ========================================================================
    create_table_slide(
        prs,
        title="Mobile Experience Needs Optimization",
        headers=["Metric", "Desktop", "Mobile", "Status"],
        rows=[
            ["Performance Score", "63", "39", "⚠️ Poor mobile"],
            ["LCP", "2.1s", "19.9s", "❌ Critical"],
            ["FCP", "1.9s", "10.7s", "❌ Poor"],
            ["TBT", "—", "690ms", "⚠️ Needs work"],
            ["CLS", "0.03", "0", "✅ Good"],
            ["Accessibility", "86", "86", "✅ Good"],
            ["SEO Score", "85", "85", "✅ Good"]
        ],
        priority="H",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 21: TECHNICAL SUMMARY
    # ========================================================================
    create_summary_boxes_slide(
        prs,
        title="Summary: Technical SEO",
        highlight="Construct Digital's technical infrastructure carries accumulated debt—from redirect chains consuming crawl budget to mobile performance scores that may trigger ranking penalties.",
        boxes=[
            {
                "title": "CRAWL & INDEXING",
                "issues": [
                    "379 redirect pages waste crawl budget",
                    "21 dead ends from broken pages",
                    "Only 1/841 pages fully healthy"
                ],
                "actions": [
                    "Consolidate redirects to direct 301s",
                    "Fix/redirect broken pages",
                    "Achieve 85%+ site health in 3 months"
                ]
            },
            {
                "title": "STRUCTURED DATA",
                "issues": [
                    "Only 2 schema types implemented",
                    "Service pages miss enhanced features",
                    "Blog content lacks Article schema"
                ],
                "actions": [
                    "Implement Article schema on blog posts",
                    "Deploy Service schema on service pages",
                    "Add FAQ schema for featured snippets"
                ]
            },
            {
                "title": "PAGE PERFORMANCE",
                "issues": [
                    "19.9s mobile LCP (main content load)",
                    "10.7s FCP (first content visible)",
                    "690ms Total Blocking Time"
                ],
                "actions": [
                    "Compress and lazy-load images",
                    "Implement efficient caching (526KB savings)",
                    "Eliminate render-blocking resources"
                ]
            }
        ],
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 22: SECTION DIVIDER - DOMAIN AUTHORITY
    # ========================================================================
    create_section_divider(
        prs,
        title="Domain Authority Analysis",
        subtitle="Authority Metrics • Link Profile • Competitive Gap",
        color_key="purple",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 23: DOMAIN AUTHORITY
    # ========================================================================
    create_metrics_slide(
        prs,
        title="Authority Gap Limits Competitive Reach",
        metrics=[
            {"value": "22", "label": "Authority Score"},
            {"value": "2,466", "label": "Total Backlinks"},
            {"value": "601", "label": "Referring Domains"},
            {"value": "33", "label": "Competitor Avg"}
        ],
        observation="Construct Digital's authority score of 22 positions the brand at a competitive disadvantage—where higher-authority competitors can outrank even superior content through accumulated trust signals.",
        priority="L",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 24: DOMAIN AUTHORITY SUMMARY
    # ========================================================================
    create_summary_boxes_slide(
        prs,
        title="Summary: Domain Authority",
        highlight="Construct Digital's authority score of 22 means the site enters every competitive keyword battle at a disadvantage.",
        boxes=[
            {
                "title": "AUTHORITY POSITION",
                "issues": [
                    "Score 22 vs competitor avg 33",
                    "Only 601 referring domains",
                    "Quality content outranked by weaker pages"
                ],
                "actions": [
                    "Secure 5 editorial links monthly",
                    "Launch digital PR with original research",
                    "Pursue guest posting opportunities"
                ]
            },
            {
                "title": "LINK PROFILE HEALTH",
                "issues": [
                    "Link velocity has plateaued",
                    "Competitor acquisition outpaces us",
                    "Limited high-authority source links"
                ],
                "actions": [
                    "Monthly link prospecting (20+ targets)",
                    "Create linkable assets (research, guides)",
                    "Monitor competitor link acquisition"
                ]
            }
        ],
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 25: SECTION DIVIDER - PLAN & PRIORITIES
    # ========================================================================
    create_section_divider(
        prs,
        title="Plan & Priorities",
        subtitle="Findings Summary • Recommendations • KPIs",
        color_key="blue",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 26: SEO AUDIT FINDINGS SUMMARY
    # ========================================================================
    create_summary_boxes_slide(
        prs,
        title="SEO Audit Findings Summary",
        highlight="Technical remediation and content expansion must work in tandem to unlock Construct Digital's search potential.",
        boxes=[
            {
                "title": "TECHNICAL SEO [H]",
                "issues": [
                    "Site health 70% (below 85% target)",
                    "379 redirect chains dilute link equity",
                    "Mobile score 39 creates UX barriers"
                ],
                "actions": [
                    "Consolidate redirects into direct 301s",
                    "Fix issues to reach 85% health",
                    "Optimize for Core Web Vitals"
                ]
            },
            {
                "title": "CONTENT SEO [H]",
                "issues": [
                    "1,472 keyword gaps to competitors",
                    "Only 105 keywords vs 500+ avg",
                    "Limited early-stage research content"
                ],
                "actions": [
                    "Create 10-15 guides for keyword gaps",
                    "Optimize meta tags and headings",
                    "Build topic clusters for authority"
                ]
            },
            {
                "title": "DOMAIN AUTHORITY [M]",
                "issues": [
                    "Score 22 trails competitor avg by 11",
                    "Only 601 referring domains",
                    "No active link acquisition program"
                ],
                "actions": [
                    "Secure 5 editorial links monthly",
                    "Launch digital PR campaigns",
                    "Create linkable assets"
                ]
            }
        ],
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 27: KPI & BENCHMARK
    # ========================================================================
    create_table_slide(
        prs,
        title="KPI & Benchmark Targets",
        headers=["Metric", "Current", "Target", "Benchmark"],
        rows=[
            ["Organic Traffic CTR", "0.24%", "+1% (1.24%)", "3-5% industry avg"],
            ["Ranking Position", "52", "10-50% improvement", "Position 1-10"],
            ["Organic Sessions", "5,238", "+15% improvement", "—"],
            ["Site Health Score", "70%", "85%+", "92% (Top 10%)"],
            ["Mobile Performance", "39", "50+", "90+ (Best practice)"]
        ],
        priority="H",
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 28: RECOMMENDATIONS
    # ========================================================================
    create_two_column_slide(
        prs,
        title="Recommendations: Strong Foundation, Smarter Content",
        left_title="Strengthening SEO Foundation",
        left_content=[
            "Optimise metadata, H1s, ALT text, and duplicate tags",
            "Address critical technical issues impacting indexability",
            "Continuously monitor backlinks and disavow toxic domains",
            "Fix redirect chains and broken pages",
            "Improve mobile page speed performance"
        ],
        right_title="Sharpening Content Focus",
        right_content=[
            "Refocus on MOFU and BOFU keywords",
            "Map high-intent queries to unified content plan",
            "Reorganise information architecture",
            "Build pillar-cluster hubs around priority topics",
            "Expand reach for non-brand keywords"
        ],
        logo_path=logo
    )
    
    # ========================================================================
    # SLIDE 29: THANK YOU
    # ========================================================================
    create_closing_slide(
        prs,
        message="Thank You.",
        tagline="CONSTRUCT DIGITAL | IMPACT Framework for B2B Marketing",
        logo_path=logo
    )
    
    # Save presentation
    output_path = base_path / "output" / "SEO_Audit_Presentation.pptx"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(output_path))
    
    print(f"✅ Presentation saved to: {output_path}")
    print(f"   Total slides: {len(prs.slides)}")
    return str(output_path)


if __name__ == "__main__":
    generate_seo_audit_presentation()
