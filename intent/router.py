def detect_intent(text):
    text = text.lower()

    if any(word in text for word in ["book", "schedule", "set"]):
        return "task"
    elif any(word in text for word in ["hi", "hello", "what", "why"]):
        return "chat"
    else:
        return "unknown"
