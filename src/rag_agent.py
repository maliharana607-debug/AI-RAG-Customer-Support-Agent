"""
Simple RAG Agent - Works with FAQ data
"""

import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

FAQ_DATA = """
Q: What is your return policy?
A: We accept returns within 30 days of purchase. Items must be in original condition with tags attached. Refunds are processed within 5-7 business days.

Q: How long does shipping take?
A: Standard shipping takes 5-7 business days. Express shipping takes 2-3 business days. International orders take 10-15 business days.

Q: Do you offer international shipping?
A: Yes, we ship to over 50 countries worldwide. Shipping costs vary by location and weight.

Q: What payment methods do you accept?
A: We accept all major credit cards (Visa, Mastercard, American Express), PayPal, and Apple Pay.

Q: How can I track my order?
A: You'll receive a tracking number via email once your order ships. You can use this number on our website to track your package in real-time.

Q: What is your warranty policy?
A: All products come with a 1-year manufacturer's warranty covering defects in materials and workmanship.

Q: Can I cancel my order?
A: Orders can be cancelled within 2 hours of purchase. After that, the order enters fulfillment and cannot be cancelled.

Q: Do you have a physical store?
A: We operate online only. However, you can visit our headquarters for pickup orders (appointment required).

Q: What about product exchanges?
A: Yes, we offer free exchanges within 30 days if you receive a defective item or wrong size.

Q: Is there a loyalty program?
A: Yes, sign up for our rewards program and earn 1 point per dollar spent. Points can be redeemed for discounts.
"""

class RAGAgent:
    def __init__(self):
        self.conversation_history = []
    
    def chat(self, user_question):
        self.conversation_history.append({"role": "user", "content": user_question})
        
        system_prompt = f"""You are a customer support agent.
RULES:
1. ONLY use the FAQ data below
2. Answer EXACTLY as written
3. Do NOT add extra formatting
4. If not in FAQ say: I don't have that information

FAQ DATABASE:
{FAQ_DATA}"""
        
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=300,
            system=system_prompt,
            messages=self.conversation_history
        )
        
        answer = response.content[0].text
        self.conversation_history.append({"role": "assistant", "content": answer})
        return answer

if __name__ == "__main__":
    agent = RAGAgent()
    
    print("RAG Agent Ready!")
    print("=" * 50)
    print("Type 'exit' to quit\n")
    
    while True:
        user_input = input("You: ").strip()
        
        if user_input.lower() == 'exit':
            break
        
        if not user_input:
            continue
        
        response = agent.chat(user_input)
        print(f"Agent: {response}\n")