from openai import OpenAI
import config

# Initialize client
client = OpenAI(api_key=config.OPENAI_API_KEY)

# Predefined FAQ responses
faq = {
    "what programs does iron lady offer?": "Iron Lady offers leadership development programs focused on women’s empowerment, confidence building, and career advancement.",
    "what is the program duration?": "The program duration varies, but most leadership programs run between 6 weeks to 6 months.",
    "is the program online or offline?": "Iron Lady offers both online and offline programs for flexibility.",
    "are certificates provided?": "Yes, participants receive a certificate upon successful completion of the program.",
    "who are the mentors/coaches?": "The mentors are experienced leadership coaches, industry experts, and certified professionals."
}

def chatbot_response(user_input):
    # Check FAQs first
    question = user_input.lower().strip()
    if question in faq:
        return faq[question]

    # Otherwise, use AI
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are Iron Lady’s chatbot. Answer questions about leadership programs in a helpful and concise way."},
            {"role": "user", "content": user_input}
        ]
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    print("IronLady Chatbot is running! Type 'exit' to quit.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("IronLady: Goodbye! 👋")
            break
        answer = chatbot_response(user_input)
        print(f"IronLady: {answer}")
