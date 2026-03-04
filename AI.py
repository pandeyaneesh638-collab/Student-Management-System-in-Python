# Simple AI Assistant without external libraries

def ai_response(query):
    query = query.lower()
    if "hello" in query or "hi" in query:
        return "Hello Aneesh! How can I help you today?"
    elif "name" in query:
        return "I am your Python AI Assistant."
    elif "mca" in query:
        return "MCA is Master of Computer Applications. You are preparing for admission, right?"
    elif "bye" in query or "exit" in query or "quit" in query:
        return "Goodbye! Have a great day."
    else:
        return "Sorry, I don't understand that yet. Please try another question."

def main():
    print("🤖 AI Assistant Started. Type 'exit' to quit.")
    while True:
        user_input = input("You: ")
        reply = ai_response(user_input)
        print("Assistant:", reply)
        if "goodbye" in reply.lower():
            break

if __name__ == "__main__":
    main()