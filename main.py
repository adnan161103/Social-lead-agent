import json

# Load knowledge base
with open("knowledge.json") as f:
    kb = json.load(f)

memory = {}

def detect_intent(user_input):
    user_input = user_input.lower()
    if "hi" in user_input or "hello" in user_input:
        return "greeting"
    elif "price" in user_input or "plan" in user_input:
        return "pricing"
    elif "buy" in user_input or "try" in user_input or "subscribe" in user_input:
        return "high_intent"
    else:
        return "unknown"

def rag_response(query):
    return kb["pricing"]

def mock_lead_capture(name, email, platform):
    print(f"\n✅ Lead captured successfully: {name}, {email}, {platform}")

def agent():
    print("🤖 AutoStream Agent Started")
    
    while True:
        user = input("\nYou: ")
        intent = detect_intent(user)

        if intent == "greeting":
            print("Agent: Hello! How can I help you with AutoStream?")

        elif intent == "pricing":
            print("Agent:", rag_response(user))

        elif intent == "high_intent":
            print("Agent: Great! Let's get you started.")

            name = input("Your Name: ")
            email = input("Your Email: ")
            platform = input("Platform (YouTube/Instagram): ")

            mock_lead_capture(name, email, platform)
            break

        else:
            print("Agent: Can you please clarify?")

agent()