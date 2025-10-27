import json
import difflib

# Predefined dataset
DATA = {
    "questions": [
        {
            "question": "What does the eligibility verification agent (EVA) do?",
            "answer": "EVA automates the process of verifying a patient’s eligibility and benefits information in real-time, eliminating manual data entry errors and reducing claim rejections."
        },
        {
            "question": "What does the claims processing agent (CAM) do?",
            "answer": "CAM streamlines the submission and management of claims, improving accuracy, reducing manual intervention, and accelerating reimbursements."
        },
        {
            "question": "How does the payment posting agent (PHIL) work?",
            "answer": "PHIL automates the posting of payments to patient accounts, ensuring fast, accurate reconciliation of payments and reducing administrative burden."
        },
        {
            "question": "Tell me about Thoughtful AI's Agents.",
            "answer": "Thoughtful AI provides a suite of AI-powered automation agents designed to streamline healthcare processes. These include Eligibility Verification (EVA), Claims Processing (CAM), and Payment Posting (PHIL), among others."
        },
        {
            "question": "What are the benefits of using Thoughtful AI's agents?",
            "answer": "Using Thoughtful AI's Agents can significantly reduce administrative costs, improve operational efficiency, and reduce errors in critical processes like claims management and payment posting."
        }
    ]
}

def find_closest_question(user_input):
    """Find the closest matching question using specific agent matching and fuzzy matching as fallback."""
    user_input_lower = user_input.lower()
    questions = [q["question"].lower() for q in DATA["questions"]]
    
    # First, check for specific agent mentions
    agents = {
        "eva": "What does the eligibility verification agent (EVA) do?",
        "cam": "What does the claims processing agent (CAM) do?",
        "phil": "How does the payment posting agent (PHIL) work?"
    }
    for agent, question in agents.items():
        if agent in user_input_lower and "do" in user_input_lower:  # Ensure context of "do" for action
            for item in DATA["questions"]:
                if item["question"] == question:
                    return item["answer"]
    
    # Fallback to fuzzy matching with a lenient cutoff
    closest_match = difflib.get_close_matches(user_input_lower, questions, n=1, cutoff=0.4)
    if closest_match:
        for item in DATA["questions"]:
            if item["question"].lower() == closest_match[0]:
                return item["answer"]
    return None

def handle_query(user_input):
    """Handle user query and return a response."""
    if not user_input or not isinstance(user_input, str):
        return "Error: Please provide a valid question."
    
    # Try to find a matching answer
    answer = find_closest_question(user_input)
    if answer:
        return answer
    else:
        return "Sorry, I don't have an answer for that. Please try asking about Thoughtful AI's agents, such as EVA, CAM, or PHIL."

def main():
    """Main function to run the CLI-based AI Agent."""
    print("Welcome to Thoughtful AI Customer Support Agent!")
    print("Ask about our agents (EVA, CAM, PHIL) or type 'exit' to quit.")
    
    while True:
        try:
            user_input = input("\nYour question: ").strip()
            if user_input.lower() == 'exit':
                print("Goodbye!")
                break
            
            response = handle_query(user_input)
            print("\nAnswer:", response)
        
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: Something went wrong ({e}). Please try again.")

if __name__ == "__main__":
    main()