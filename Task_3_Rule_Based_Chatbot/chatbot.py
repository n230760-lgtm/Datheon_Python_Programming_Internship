import json
import re
try:
    with open("sample_faq.json", "r") as file:
        faq_data = json.load(file)

except FileNotFoundError:
    print("Error: FAQ file not found!")
    exit()

except json.JSONDecodeError:
    print("Error: Invalid JSON file!")
    exit()

print("Welcome to Customer Support Chatbot!")
print("How can I help you today?")

while True:
    user = input("You: ").lower().strip()

    # Exit condition
    if user in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a great day!")
        break

    # Greeting intent
    elif any(re.search(r"\b" + re.escape(greeting) + r"\b", user)
            for greeting in faq_data["greetings"]):
        print("Bot: Hello! Welcome to Customer Support!")
    # FAQ intent
    elif any(re.search(r"\b" + re.escape(word) + r"\b", user)
             for word in ["hours", "operation", "timing"]):
        print(faq_data["faqs"][0]["answer"])
    # Certificate FAQ
    elif re.search(r"\bcertificate\b", user):
        print("Bot:", faq_data["faqs"][2]["answer"])
    # Internship submission FAQ
    elif re.search(r"\b(submit|submission|project|github)\b", user):
        print("Bot:", faq_data["faqs"][1]["answer"])

    # Products FAQ
    elif re.search(r"\b(product|products)\b", user):
        print("Bot:", faq_data["faqs"][3]["answer"])
    # Fallback response
    else:
        print("Bot: Sorry, I didn't understand that.")
