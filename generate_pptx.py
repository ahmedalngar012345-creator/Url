from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

prs = Presentation()

# Set slide width and height for widescreen (16:9)
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

slides_data = [
    ("slide1.png", "URL Scanner Pro Main Interface", 
     "URL Scanner Pro is an advanced security system designed to scan suspicious links with high precision.\nIt features a modern, dark-themed user interface that ensures a professional and comfortable user experience."),
    ("slide2.png", "Real-Time Auto-Monitoring (Auto-Scan)", 
     "The system continuously monitors the computer's clipboard in the background.\nOnce a URL is copied, it is instantly captured and scanned without requiring any manual intervention."),
    ("slide3.png", "Manual URL Scanning", 
     "The system also provides a dedicated search bar for manual URL input.\nIt supports various URL formats, ensuring comprehensive safety checks before users visit any site."),
    ("slide4.png", "Instant Analysis Process", 
     "The application securely connects to the global VirusTotal API.\nIt swiftly sends requests to analyze the link and cross-references it with global threat databases."),
    ("slide5.png", "Safe URL Results", 
     "If the link is safe, a distinct green indicator confirms the site is free of malicious software.\nThe report displays the number of security vendors that flagged the site as harmless."),
    ("slide6.png", "Threat & Phishing Detection", 
     "The system is highly capable of detecting fraudulent links and phishing attempts with great reliability.\nURLs are analyzed against constantly updated blacklists to identify potential security risks."),
    ("slide7.png", "Malicious Site Warning", 
     "If a link is classified as harmful, a clear red warning alerts the user and prevents access.\nThe detailed report specifies the exact number of security engines that marked the URL as malicious."),
    ("slide8.png", "Advanced Heuristic Analysis", 
     "The system detects malicious tricks, such as using the '@' symbol to hide the real destination.\nThis feature provides an extra layer of protection, even for links not yet registered in security databases.")
]

for i, (img_file, title, text) in enumerate(slides_data):
    blank_slide_layout = prs.slide_layouts[6] # blank layout
    slide = prs.slides.add_slide(blank_slide_layout)
    
    # Background color (Dark mode)
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(18, 18, 18)
    
    # Add image
    left = Inches(3.5)
    top = Inches(0.5)
    height = Inches(4.5)
    try:
        slide.shapes.add_picture(img_file, left, top, height=height)
    except Exception as e:
        print(f"Could not add {img_file}: {e}")
    
    # Add title
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(5.2), Inches(12.333), Inches(0.8))
    tf = txBox.text_frame
    p = tf.add_paragraph()
    p.text = title
    p.font.bold = True
    p.font.size = Pt(32)
    p.font.color.rgb = RGBColor(52, 152, 219) # Blue color
    p.alignment = PP_ALIGN.CENTER
    
    # Add text
    txBox2 = slide.shapes.add_textbox(Inches(0.5), Inches(6.0), Inches(12.333), Inches(1.2))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    p2 = tf2.add_paragraph()
    p2.text = text
    p2.font.size = Pt(20)
    p2.font.color.rgb = RGBColor(224, 224, 224) # Light grey
    p2.alignment = PP_ALIGN.CENTER

    # Add slide counter
    txBox3 = slide.shapes.add_textbox(Inches(12.0), Inches(6.8), Inches(1), Inches(0.5))
    tf3 = txBox3.text_frame
    p3 = tf3.add_paragraph()
    p3.text = f"{i+1} / 8"
    p3.font.size = Pt(16)
    p3.font.color.rgb = RGBColor(136, 136, 136)

prs.save('presentation.pptx')
print("Saved presentation.pptx successfully!")
