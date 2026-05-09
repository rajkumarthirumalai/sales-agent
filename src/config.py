import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")
RESEND_API_KEY = os.getenv("RESEND_API_KEY")
RECIPIENT_EMAIL = os.getenv("RECIPIENT_EMAIL") # Default to the original hardcoded email

# Default LLM
DEFAULT_LLM = "groq/llama-3.1-8b-instant"

# Ideal Customer Profile (ICP)
ICP = {
    "industry": "SaaS",
    "company_size": "50-500 employees",
    "target_roles": [
        "Founder",
        "CEO",
        "Head of Marketing",
        "Growth Lead"
    ]
}
