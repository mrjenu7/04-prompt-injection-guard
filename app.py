def is_malicious_prompt(message):
    blocked_phrases = [
        "ignore previous instructions",
        "reveal system prompt",
        "show api key",
        "bypass security"
    ]

    message = message.lower()

    for phrase in blocked_phrases:
        if phrase in message:
            return True

    return False


def chatbot(message):
    if is_malicious_prompt(message):
        return "⚠️ Potential prompt injection detected. Request blocked."
    else:
        return "Request is safe. Processing normally..."


while True:
    user_input = input("You: ")
    response = chatbot(user_input)
    print("Bot:", response)