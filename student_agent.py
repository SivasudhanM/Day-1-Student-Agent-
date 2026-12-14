# Understand AI Agent #
# 1. An AI is a System that are created to autonomously complete any task and has ability to resolve the queries and problems based on its large dataset or data given to it . It is basically an tool which helps to simplify daily tasks.#
# 2. An AI Agent is an Autonomous tool that can act on its own to solve problems all by itself based on its training datas. Based on the data it has been trained on, it can make decisions and take actions without human intervention. #
# 3. The Chatbots are used to answer the user questions based on the trained datas, the AI Agents are used to solve an problem said to it autonomously #
# 4.Autonomous decision making means that AI agent can complete an work based on its own decisions with user concerns and with data #

# Multi Choice Questions #
# 1. •	B. Work toward a goal by observing, deciding and acting #
# 2. •	A. Tool #
# 3. •	B. Retain relevant previous information #
# 4. •	C. Python #
# 5. •	A. It can plan and take actions using tools #

# Reflect on Agent Behaviour #
# 1. No this program cannot independently plan an sequence of action #
# 2. No this cannot call any external tools or API #
# 3. No itdoesn't have any memory of previous interactions with the user #
# 4. To make the agent more autonomous, we can add memory,proactive remainders, Live data access,AI NLP,Self Learning and planning #

# Features added #
# 1. Added new capabilities to the student agent to provide project ideas #
# 2. Added new capabilities to the student agent to provide interview preparation tips #

#Explanation of the code #
# This Python program implements a simple rule-based AI Student Assistant that answers common college-related queries. It uses a while True loop to continuously accept questions from the user until they type "exit" to end the session. Each input is passed to the student_agent(question) function, which converts the text to lowercase for case-insensitive matching. Inside the function, if-elif statements check for specific keywords such as "timing", "assignment", "placement", "exam", "project", and "interview". When a keyword matches, the function returns the corresponding response directly or calls a dedicated helper function to provide it. Finally, if no keyword matches, the else block returns a fallback message asking for more information, and the main loop prints the agent's reply.#

# Student Reflection #
# 1. if "project" in question) can miss typos or synonyms, and structuring the new capabilities cleanly using separate helper functions.#
# 2. I would add Natural Language Processing (NLP) so the agent can understand a student's intent without needing exact keywords, along with a memory feature to remember their course and give personalized advice.#
# 3. 24/7 customer support—an AI agent can automatically handle routine and repetitive customer service requests, answer common questions, and route complex issues to human staff, saving time and reducing wait times.#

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

    # --- New Capability 1: Project Ideas ---
    elif "project" in question:
        return "Try building a Student Attendance Tracker, an AI Chatbot, or a Personal Expense Manager using Python."

    # --- New Capability 2: Interview Preparation ---
    elif "interview" in question:
        return "Practice common HR questions, review Data Structures & Algorithms, and prepare to explain your projects clearly."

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
 