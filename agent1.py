def student_agent(question):
    question = question.lower()

    if "timing" in question:
        return "College timing is 9 AM to 4 PM."

    elif "assignment" in question:
        return "Please check your subject assignment deadline."

    elif "placement" in question:
        return "Start preparing aptitude, Python and communication skills."

    elif "exam" in question:
        return "Prepare unit-wise notes and practise previous questions."

    elif "library" in question:
        return "Library timing is 9 AM to 5 PM."

    elif "course" in question:
        return "Available courses include BCA, BSc, BCom and BA."

    # New Feature 1
    elif "attendance" in question:
        return "Maintain at least 75% attendance in college."

    # New Feature 2
    elif "scholarship" in question:
        return "Contact the college office for scholarship details."

    else:
        return "Sorry, I need more information."


print("AI STUDENT ASSISTANT")

while True:
    user_input = input("\nAsk your question: ")

    if user_input.lower() == "exit":
        print("Thank you!")
        break

    response = student_agent(user_input)
    print("Agent:", response)