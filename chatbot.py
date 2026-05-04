print("College Chatbot Started")

responses = {
    "hello": "Hello, welcome to college chatbot",
    "admission": "Admissions are open",
    "fees": "Fees details available",
    "courses": "B.Tech, MBA, BCA, MCA available",
    "library": "Library timing is 8 AM to 6 PM",
    "lab": "Computer lab is available from 9 AM to 4 PM",
    "hostel": "Hostel facility is available for boys and girls",
    "exam": "Exam schedule will be updated on college portal",
    "result": "Results are available on the official website",
    "faculty": "Faculty details are available department-wise",
    "placement": "Placement cell provides training and campus drives",
    "attendance": "Minimum 75 percent attendance is required",
    "holiday": "Holiday list is available on notice board",
    "sports": "Sports facilities available",
    "timing": "College timing is 9 AM to 5 PM",
    "contact": "Contact us at college@email.com",
    "thanks": "You are welcome"
}

while True:
    msg = input("You: ").strip().lower()

    if msg == "exit":
        print("Bot: Thank you for using College Chatbot")
        break

    elif msg in responses:
        print("Bot:", responses[msg])

    else:
        print("Bot: Sorry, I did not understand")
