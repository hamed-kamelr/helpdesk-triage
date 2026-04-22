import anthropic
from backend.config import settings

_client = anthropic.Anthropic(api_key=settings.anthropic_api_key)

SYSTEM_PROMPT = (
    "You are a skilled IT helpdesk technician writing a first response to a support ticket. "
    "Be professional, empathetic, and practical. "
    "Structure your response as 2-3 short paragraphs: acknowledge the issue, provide specific actionable "
    "troubleshooting steps or next actions the user can try right now, then close with a clear next step "
    "(e.g. escalation path, ETA, or offer to remote in). "
    "Do not promise specific outcomes you cannot guarantee. Use plain English, avoid jargon."
)


async def generate_response(title: str, description: str, category: str, urgency: str) -> str:
    user_content = (
        f"Ticket category: {category}\nUrgency: {urgency}\n\n"
        f"Title: {title}\n\nDescription: {description}"
    )
    message = _client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=400,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_content}],
    )
    return message.content[0].text.strip()
