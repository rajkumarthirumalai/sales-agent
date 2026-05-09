import requests
from src.config import RESEND_API_KEY

def send_email(to_email: str, subject: str, html_content: str) -> dict:
    """
    Sends an email using the Resend API.
    """
    url = "https://api.resend.com/emails"

    headers = {
        "Authorization": f"Bearer {RESEND_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "from": "AI SDR <rajkumar@resend.dev>",
        "to": [to_email],
        "subject": subject,
        "html": html_content
    }

    response = requests.post(
        url,
        json=payload,
        headers=headers
    )
    
    response.raise_for_status()
    return response.json()
