"""
examples/simple_qa_chain.py

Simple Question Answering chain using LangChain.
This demonstrates a basic but complete Q&A system that can be used in real applications.

What this example shows:
- Building a reusable Q&A chain with templates
- Using system prompts to control AI behavior
- Handling different types of questions
- Error handling for production use
"""

import os
from dotenv import load_dotenv


def create_qa_chain():
    """Create a question-answering chain with proper system instructions"""
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    # System prompt defines the AI's behavior
    system_prompt = """You are a helpful and knowledgeable assistant. 
    Answer questions clearly and concisely. If you don't know something, 
    say so honestly rather than guessing."""
    
    # Template for user questions
    qa_template = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("user", "{question}")
    ])
    
    # Create model and parser
    model = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
    parser = StrOutputParser()
    
    # Build the chain
    qa_chain = qa_template | model | parser
    
    return qa_chain


def ask_question(chain, question):
    """Ask a question using the Q&A chain with error handling"""
    
    try:
        response = chain.invoke({"question": question})
        return response
    except Exception as e:
        return f"Sorry, I encountered an error: {e}"


def interactive_qa_session():
    """Run an interactive Q&A session"""
    
    load_dotenv()
    
    print("=== Simple Q&A System ===")
    print("Ask me anything! Type 'quit' to exit.")
    
    # Create the Q&A chain
    qa_chain = create_qa_chain()
    
    while True:
        question = input("\nYour question: ")
        
        if question.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if question.strip():
            answer = ask_question(qa_chain, question)
            print(f"\nAnswer: {answer}")
        else:
            print("Please enter a question.")


def demo_different_questions():
    """Demonstrate the Q&A chain with various types of questions"""
    
    load_dotenv()
    
    qa_chain = create_qa_chain()
    
    # Different types of questions to test the system
    test_questions = [
        "What is Python programming?",
        "How do APIs work?",
        "What's the weather like on Mars?",  # Test unknown info
        "Explain machine learning in simple terms",
        "What are the benefits of using databases?"
    ]
    
    print("=== Q&A Chain Demo ===")
    
    for question in test_questions:
        print(f"\nQ: {question}")
        answer = ask_question(qa_chain, question)
        print(f"A: {answer[:100]}...")


def streaming_qa_chain():
    """Show streaming version for better user experience"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    # Same template as before
    system_prompt = "You are a helpful assistant. Provide clear, detailed answers."
    qa_template = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("user", "{question}")
    ])
    
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    chain = qa_template | model | parser
    
    question = "Explain how the internet works"
    
    try:
        print(f"Q: {question}")
        print("A: ", end="", flush=True)
        
        # Stream the response for better UX
        for chunk in chain.stream({"question": question}):
            print(chunk, end="", flush=True)
        
        print("\n")
        
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Run the Q&A chain examples"""
    
    print("Choose an option:")
    print("1. Demo with sample questions")
    print("2. Interactive Q&A session")
    print("3. Streaming response demo")
    
    choice = input("Enter choice (1/2/3): ")
    
    if choice == "1":
        demo_different_questions()
    elif choice == "2":
        interactive_qa_session()
    elif choice == "3":
        streaming_qa_chain()
    else:
        print("Invalid choice. Running demo...")
        demo_different_questions()


if __name__ == "__main__":
    main()