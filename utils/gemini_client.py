import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

def generate_prd(notes):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables.")

    api_key = api_key.strip()
    genai.configure(api_key=api_key)
    
    # Try common model names found in the API list
    available_models = [
        'models/gemini-3.1-flash-lite',
        'models/gemini-flash-lite-latest', 
        'models/gemini-pro-latest',
        'models/gemini-1.5-flash'
    ]
    model = None
    
    for model_name in available_models:
        try:
            model = genai.GenerativeModel(model_name)
            # Test model availability with a dummy call
            break
        except:
            continue
            
    if not model:
        model = genai.GenerativeModel('models/gemini-pro') # Final fallback
    
    prompt = f"""
    You are an expert Product Manager. Transform the following messy stakeholder notes into a professional, well-structured Product Requirements Document (PRD).
    
    STAKEHOLDER NOTES:
    {notes}
    
    THE PRD MUST INCLUDE THESE EXACT SECTIONS:
    1. Product Overview: A high-level summary.
    2. Problem Statement: What core issue are we solving?
    3. Goals: Clear, measurable objectives.
    4. User Personas: Who is this for?
    5. Features: Detailed list of features.
    6. User Stories: Format: "As a [user], I want to [action], so that [value]".
    7. Acceptance Criteria: How do we know a feature is done?
    8. Edge Cases: Potential pitfalls or unusual scenarios.
    9. Metrics: KPIs to track success.
    10. Risks: Potential blockers or downsides.
    11. Roadmap: High-level phases for development.
    
    Use clear, professional language. Use Markdown formatting for headings and lists.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"GEMINI API ERROR: {str(e)}")
        raise e
