import json
import anthropic
from backend.config import settings

_client = anthropic.Anthropic(api_key=settings.anthropic_api_key)

SYSTEM_PROMPT = (
    "You are an IT helpdesk ticket classifier. Given a ticket title and description, "
    "return ONLY valid JSON with no extra text: "
    '{"category": "<hardware|software|network|access|general>", '
    '"urgency": "<low|medium|high|critical>", '
    '"reasoning": "<one sentence explaining your classification>"}. '
    "Categories: hardware=physical devices/peripherals, software=applications/OS, "
    "network=connectivity/VPN/drives, access=accounts/passwords/permissions, general=other requests. "
    "Base urgency on business impact: critical=full outage or many users blocked, "
    "high=single user fully blocked or deadline imminent, medium=partial impact with workaround, "
    "low=minor inconvenience or request."
)

VALID_CATEGORIES = {"hardware", "software", "network", "access", "general"}
VALID_URGENCIES = {"low", "medium", "high", "critical"}


async def classify_ticket(title: str, description: str) -> dict:
    user_content = f"Title: {title}\n\nDescription: {description}"
    message = _client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=256,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_content}],
    )
    raw = message.content[0].text.strip()
    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        return {"category": "general", "urgency": "low", "reasoning": "Unable to classify automatically."}

    return {
        "category": result.get("category", "general") if result.get("category") in VALID_CATEGORIES else "general",
        "urgency": result.get("urgency", "low") if result.get("urgency") in VALID_URGENCIES else "low",
        "reasoning": result.get("reasoning", ""),
    }
