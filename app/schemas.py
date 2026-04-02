from pathlib import Path

def load_prompt(filename: str) -> str:
    prompt_path = Path(__file__).parent / "prompts" / filename
    return prompt_path.read_text(encoding="utf-8")


def validate_sentiment_result(data: dict) -> bool:
    allowed_sentiments = {"positive", "neutral", "negative"}

    if "sentiment" not in data or data["sentiment"] not in allowed_sentiments:
        return False

    if "confidence" not in data or not isinstance(data["confidence"], (int, float)):
        return False

    if not (0 <= data["confidence"] <= 1):
        return False

    if "reason" not in data or not isinstance(data["reason"], str):
        return False

    return True


def validate_ticket_result(data: dict) -> bool:
    allowed_categories = {
        "device_issue",
        "billing_issue",
        "network_issue",
        "account_issue",
        "other"
    }
    allowed_priorities = {"low", "medium", "high"}

    if "category" not in data or data["category"] not in allowed_categories:
        return False

    if "priority" not in data or data["priority"] not in allowed_priorities:
        return False

    if "need_human" not in data or not isinstance(data["need_human"], bool):
        return False

    if "reason" not in data or not isinstance(data["reason"], str):
        return False

    return True

def validate_extract_result(data: dict) -> bool:
    required_fields = {
        "person_name",
        "time",
        "location",
        "amount",
        "event_summary"
    }

    if not required_fields.issubset(data.keys()):
        return False

    # person_name / time / location 可以是字符串或 None
    for field in ["person_name", "time", "location"]:
        if data[field] is not None and not isinstance(data[field], str):
            return False

    # amount 可以是数字或 None
    if data["amount"] is not None and not isinstance(data["amount"], (int, float)):
        return False

    # event_summary 必须是字符串
    if not isinstance(data["event_summary"], str):
        return False

    return True