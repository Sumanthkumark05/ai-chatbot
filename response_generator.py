def ai_response(message):

    message = message.lower()

    if "hello" in message:
        return "Hello User!"

    elif "artificial intelligence" in message:
        return "AI is simulation of human intelligence."

    elif "python" in message:
        return "Python is widely used in AI."

    else:
        return "I don't understand."