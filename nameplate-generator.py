import csv
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib import colors
import os

# CSV file path
csv_file = 'names.csv'
output_folder = './nameplates/'
os.makedirs(output_folder, exist_ok=True)

def create_tent_card(name, org, country, filename):
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    
    # Draw column borders
    c.setStrokeColor(colors.black)
    c.setLineWidth(2)
    
    # Left column border (entire half)
    c.rect(5*mm, 5*mm, width/2 - 10*mm, height - 10*mm)
    
    # Right column border (entire half)  
    c.rect(width/2 + 5*mm, 5*mm, width/2 - 10*mm, height - 10*mm)
    
    # Add fold line in the middle
    c.setStrokeColorRGB(0.8, 0.8, 0.8)
    c.setLineWidth(0.5)
    c.line(width/2, 10*mm, width/2, height - 10*mm)
    
    # LEFT SIDE - normal orientation but rotated text
    c.saveState()
    # Position in left half, center vertically
    c.translate(width/4, height/2)
    # Rotate 90 degrees counter-clockwise for vertical text
    c.rotate(90)
    
    # Calculate 80% of available space
    available_width = height * 0.8  # 80% of page height (now our width after rotation)
    
    # Adjust font sizes to fit 80% of available space
    # Name
    name_font_size = 32
    name_width = c.stringWidth(name, "Helvetica-Bold", name_font_size)
    while name_width > available_width and name_font_size > 8:
        name_font_size -= 1
        name_width = c.stringWidth(name, "Helvetica-Bold", name_font_size)
    
    # Organization
    org_font_size = 18
    org_width = c.stringWidth(org, "Helvetica", org_font_size)
    while org_width > available_width and org_font_size > 6:
        org_font_size -= 1
        org_width = c.stringWidth(org, "Helvetica", org_font_size)
    
    # Country
    country_font_size = 16
    country_width = c.stringWidth(country, "Helvetica", country_font_size)
    while country_width > available_width and country_font_size > 6:
        country_font_size -= 1
        country_width = c.stringWidth(country, "Helvetica", country_font_size)
    
    # Draw text centered within 80% space
    c.setFont("Helvetica-Bold", name_font_size)
    c.drawCentredString(0, 0, name)
    
    c.setFont("Helvetica", org_font_size)
    c.drawCentredString(0, -25*mm, org)
    
    c.setFont("Helvetica", country_font_size)
    c.drawCentredString(0, -45*mm, country)
    
    c.restoreState()
    
    # RIGHT SIDE - rotated 180 degrees but text also rotated
    c.saveState()
    # Position in right half, center vertically
    c.translate(3*width/4, height/2)
    # Rotate 270 degrees (90+180) so text appears upright when folded
    c.rotate(270)
    
    # Use the same font sizes as left side
    c.setFont("Helvetica-Bold", name_font_size)
    c.drawCentredString(0, 0, name)
    
    c.setFont("Helvetica", org_font_size)
    c.drawCentredString(0, -25*mm, org)
    
    c.setFont("Helvetica", country_font_size)
    c.drawCentredString(0, -45*mm, country)
    
    c.restoreState()
    
    # Add "Fold Here" text
    c.setFont("Helvetica", 10)
    c.setFillColor(colors.gray)
    c.drawString(width/2 - 15*mm, 5*mm, "← Fold Here →")
    
    c.save()

print("Creating vertical text tent cards with column borders...")

# Read CSV and generate PDFs
with open(csv_file, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    
    for i, row in enumerate(reader):
        name = row.get('Name', '').strip()
        org = row.get('Org', '').strip()
        country = row.get('Country', '').strip()
        
        if name:
            print(f"Creating tent card for: {name}")
            filename = os.path.join(output_folder, f"{name.replace(' ', '_')}_tent.pdf")
            create_tent_card(name, org, country, filename)

print("Tent cards with column borders generated! Print and fold in the middle.")
