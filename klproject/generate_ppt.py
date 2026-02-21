from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

def create_presentation():
    prs = Presentation()

    # --- Slide 1: Title Slide ---
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "SHIELD AI"
    subtitle.text = "Intelligent URL Trust Analyzer & Malicious Detection\nNext-Gen Cybersecurity Solutions"

    # --- Slide 2: Project Overview ---
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = "Project Overview"
    tf = slide.shapes.placeholders[1].text_frame
    tf.text = "Shield AI is a state-of-the-art URL analysis platform."
    tf.add_paragraph().text = "• Real-time detection of phishing and malicious URLs."
    tf.add_paragraph().text = "• Dual-engine approach: Machine Learning + Heuristic Analysis."
    tf.add_paragraph().text = "• Ultra-premium user interface for seamless interaction."

    # --- Slide 3: The Threat ---
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = "The Modern Threat Landscape"
    tf = slide.shapes.placeholders[1].text_frame
    tf.text = "Cyber threats are evolving rapidly."
    tf.add_paragraph().text = "• Phishing remains the #1 entry point for data breaches."
    tf.add_paragraph().text = "• Malicious URLs mimic legitimate sites with high accuracy."
    tf.add_paragraph().text = "• Traditional blocklists are often outdated by hours or days."

    # --- Slide 4: Machine Learning Module ---
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = "AI-Driven Intelligence"
    tf = slide.shapes.placeholders[1].text_frame
    tf.text = "Our Random Forest Classifier analyzes structural URL features:"
    tf.add_paragraph().text = "• Feature Extraction: URL length, domain depth, TLD reputation."
    tf.add_paragraph().text = "• Pattern Recognition: Detecting obfuscation and redirection tricks."
    tf.add_paragraph().text = "• Predictive Scoring: Providing a probability-based trust verdict."

    # --- Slide 5: Heuristic Engine ---
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = "Heuristic & Structural Checks"
    tf = slide.shapes.placeholders[1].text_frame
    tf.text = "Beyond AI, Shield AI performs deep technical verification:"
    tf.add_paragraph().text = "• DNS Verification: Real-time reachability and IP resolution."
    tf.add_paragraph().text = "• SSL/Security Check: Protocol validation and encryption status."
    tf.add_paragraph().text = "• Domain Forensics: Whois records and registration age analysis."

    # --- Slide 6: Ultra-Premium UI/UX ---
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = "Ultra-Premium User Experience"
    tf = slide.shapes.placeholders[1].text_frame
    tf.text = "Design that inspires confidence:"
    tf.add_paragraph().text = "• Glassmorphism: Modern, translucent UI components."
    tf.add_paragraph().text = "• Immersive Backgrounds: Dynamic mesh gradients."
    tf.add_paragraph().text = "• Interactive Metrics: Radar charts and animated score rings."
    tf.add_paragraph().text = "• AI Scanner: Futuristic scanning animations during analysis."

    # --- Slide 7: Technical Architecture ---
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = "Technical Architecture"
    tf = slide.shapes.placeholders[1].text_frame
    tf.text = "Built on a modern, scalable stack:"
    tf.add_paragraph().text = "• Backend: Python (Flask API)."
    tf.add_paragraph().text = "• ML Engine: Scikit-learn, Pandas, Joblib."
    tf.add_paragraph().text = "• Frontend: HTML5, CSS3, JavaScript (Vanilla)."
    tf.add_paragraph().text = "• Data Visualization: Chart.js for safety metrics."

    # --- Slide 8: Scalability & Performance ---
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = "Resilience & Performance"
    tf = slide.shapes.placeholders[1].text_frame
    tf.text = "Shield AI is designed for reliability:"
    tf.add_paragraph().text = "• Robust Error Handling: Analysis continues even if DNS fails."
    tf.add_paragraph().text = "• Low Latency: Optimized feature extraction for instant results."
    tf.add_paragraph().text = "• Extendable Modules: Easy to add new detection sensors."

    # --- Slide 9: Conclusion ---
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = "Conclusion"
    tf = slide.shapes.placeholders[1].text_frame
    tf.text = "Shield AI represents the future of URL safety."
    tf.add_paragraph().text = "• Proactive, AI-led defense."
    tf.add_paragraph().text = "• User-centric, beautiful interface."
    tf.add_paragraph().text = "• Technical excellence in vulnerability detection."

    # --- Slide 10: Thank You ---
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = "THANK YOU"
    slide.placeholders[1].text = "Questions? Contact the Shield AI Team."

    # Save
    file_name = "Shield_AI_Presentation.pptx"
    prs.save(file_name)
    print(f"Presentation saved successfully as {file_name}")

if __name__ == "__main__":
    create_presentation()
