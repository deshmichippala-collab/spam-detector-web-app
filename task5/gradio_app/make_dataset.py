"""Creates a practice sms_messages.csv (5,520 messages, ~13% spam) if you do not have your Task 2 file.
If you already have your own sms_messages.csv (columns: label, message), SKIP this script."""
import random
import pandas as pd

random.seed(42)
N, SPAM_RATE = 5520, 0.13

ham_parts = [
    ["Are we", "Can we", "Shall we", "Should we"],
    ["still meeting", "meet", "catch up", "have lunch", "study together"],
    ["at the library", "at the canteen", "near the bus stop", "at my place", "at the station"],
    ["at 5?", "tomorrow?", "tonight?", "after class?", "around 7pm?", "on Sunday?"],
]
ham_free = [
    "Ok see you soon", "I'll call you when I reach home", "Thanks for the notes, they helped a lot",
    "Don't forget to bring the charger", "Happy birthday! Have a great day", "Running late, start without me",
    "Mom says dinner is ready", "Did you finish the assignment?", "Let me know when you are free to talk",
    "I am on the way, traffic is bad", "Can you send me the address again?", "Good night, talk tomorrow",
    "The meeting has moved to 3pm", "Just reached the office", "Lol that was so funny yesterday",
    "Please pick up some milk on your way back", "Reminder: your dentist appointment is on Friday",
    "Your OTP for login is 482910. Do not share it with anyone", "Your package will be delivered today between 2 and 6pm",
    "Bank statement for March is ready in your app", "Sorry, my phone died. What did I miss?",
]
spam_free = [
    "URGENT: your account KYC is pending, update now at http://kyc-update.example/{n}",
    "WINNER! You have won a {prize}. Claim now at http://claim-{n}.example",
    "Congratulations! You are selected for a free {prize}. Reply YES to claim",
    "Your bank account will be blocked today. Verify immediately: http://secure-{n}.example",
    "Get a loan of Rs {amt} in 5 minutes with no documents. Apply now http://loan-{n}.example",
    "FREE entry in our weekly draw to win a {prize}. Text WIN to {n}",
    "Limited offer! Buy 1 get 3 free. Click http://offer-{n}.example before midnight",
    "You have been pre-approved for a credit card. Claim your gift now, call 09{n}",
    "Earn Rs {amt} per day working from home. Join now http://earn-{n}.example",
    "Final notice: your parcel is held. Pay the customs fee at http://parcel-{n}.example",
    "Dear customer your SIM will be deactivated. Update KYC now http://sim-{n}.example",
    "Hot singles in your area want to chat. Reply STOP to opt out. Call {n}",
]
prizes = ["iPhone 15", "Rs 50,000 cash prize", "holiday trip to Goa", "brand new laptop", "gift voucher worth Rs 5000"]

def ham():
    if random.random() < 0.5:
        return " ".join(random.choice(p) for p in ham_parts)
    return random.choice(ham_free)

def spam():
    return random.choice(spam_free).format(n=random.randint(1000, 99999), prize=random.choice(prizes),
                                           amt=random.choice([5000, 10000, 50000, 100000]))

rows = []
for _ in range(N):
    if random.random() < SPAM_RATE:
        rows.append(("spam", spam()))
    else:
        rows.append(("ham", ham()))
pd.DataFrame(rows, columns=["label", "message"]).to_csv("sms_messages.csv", index=False)
print("saved sms_messages.csv", len(rows), "rows")
