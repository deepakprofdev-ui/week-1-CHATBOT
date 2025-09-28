faq_data = {
    "account registration": "Customers must register with accurate personal details to use the platform.",
    "age requirement": "Users must be at least 18 years old to create an account and place orders.",
    "account security": "Customers are responsible for keeping their login credentials confidential.",
    "payment methods": "We accept Credit/Debit cards, Net Banking, UPI, Wallets, and COD.",
    "cod limit": "Cash on Delivery is available only for orders below ₹10,000.",
    "order confirmation": "Orders are confirmed via SMS and email once payment is completed or COD is accepted.",
    "shipping partners": "We use trusted courier services for nationwide delivery.",
    "delivery time": "Delivery is expected within 5–7 business days unless stated otherwise.",
    "delivery delays": "Delays may occur due to weather, holidays, or unforeseen logistics issues.",
    "tracking order": "You can track your order through your account dashboard or email links.",
    "return policy": "Returns are accepted within 7 days of delivery for eligible products.",
    "return pickup": "A return pickup will be scheduled within 3 business days of approval.",
    "refund timeline": "Refunds are processed within 5–10 business days after product verification.",
    "refund method": "Refunds are made to the original payment method used during purchase.",
    "cancellation policy": "Orders can be cancelled before shipment. Shipped orders must follow the return process.",
    "non returnable items": "Innerwear, personal hygiene, and perishable goods are non-returnable.",
    "warranty": "For warranty-related issues, customers must contact the manufacturer directly.",
    "authenticity": "We ensure all products listed are 100% genuine and verified.",
    "wrong product": "Raise a complaint within 48 hours if you receive an incorrect product.",
    "damaged product": "Customers must report damage with photo evidence within 48 hours of delivery.",
    "account suspension": "Accounts involved in misuse, fraud, or abuse may be suspended permanently.",
    "promotional offers": "Discounts and offers are valid only during the promotional period.",
    "coupon usage": "Only one coupon can be used per order unless explicitly mentioned.",
    "price changes": "Prices may change without prior notice due to market fluctuations.",
    "product availability": "Products shown as 'Out of Stock' are unavailable for purchase.",
    "support hours": "Support is available Monday to Saturday, 9:00 AM to 6:00 PM.",
    "support channels": "You can contact support via email, phone, or live chat.",
    "privacy": "We do not share personal data with third parties without your consent.",
    "data collection": "We collect data only to improve user experience and fulfill orders.",
    "policy updates": "These terms may be revised periodically. Continued use indicates acceptance."
}

def chatbot():
    print("🤖 E-Commerce Policy Chatbot")
    print("Ask me about account security, account suspension, data collection, policy updates, product availability, privacy, support channels, support hours, price changes, promotional offers, coupon usage, damaged product, authenticity, warranty, non returnable items, refund timeline, payment methods, return policy, return pickup, tracking order, age requirement, delivery delays, shipping partners, delivery time, cod limit, order confirmation, cancellation policy, refund method, wrong product, account registration, etc.")
    print("Type 'exit' to quit.\n")

    while True:
        query = input("You: ").lower()

        if query == "exit":
            print("Bot: Thank you for chatting! Have a nice day 🙂")
            break

        found = False
        for keyword, answer in faq_data.items():
            if keyword in query:
                print(f"Bot: {answer}")
                found = True
                break

        if not found:
            print("Bot: Sorry, I couldn't find an exact answer. Please contact customer support for detailed help.")

# Call the chatbot
chatbot()
