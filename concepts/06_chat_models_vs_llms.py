"""
concepts/06_chat_models_vs_llms.py

WHAT WE'RE GOING TO DO:
Understand the difference between LLMs and Chat Models in LangChain.
Learn when to use each type and how they handle different input formats.

LLMs (Traditional):
- Text in → Text out
- Simple completion interface
- Good for basic text generation

Chat Models (Modern):
- Message-based interface (system, user, assistant roles)
- Conversation-aware
- Better for interactive applications

Recommendation: Use Chat Models for new projects - they're more flexible.
"""

import os
from dotenv import load_dotenv


def basic_llm_usage():
    """Show traditional LLM interface - simple text completion"""
    
    load_dotenv()
    
    try:
        from langchain_openai import OpenAI  # Traditional LLM interface
        
        # LLM expects simple text input
        llm = OpenAI(model="gpt-3.5-turbo-instruct", temperature=0)
        
        # Simple text prompt
        prompt = "Complete this sentence: Python is a programming language that"
        
        # LLM returns simple text
        result = llm.invoke(prompt)
        print(f"LLM result: {result}")
        
    except Exception as e:
        print(f"LLM error: {e}")


def basic_chat_model_usage():
    """Show Chat Model interface - message-based conversation"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.messages import HumanMessage, SystemMessage
    
    # Chat Model expects list of messages
    chat_model = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
    
    # Messages have roles: system, user, assistant
    messages = [
        SystemMessage(content="You are a helpful programming tutor."),
        HumanMessage(content="What is Python?")
    ]
    
    try:
        # Chat Model returns message object
        result = chat_model.invoke(messages)
        print(f"Chat Model result: {result.content}")
        print(f"Response type: {type(result)}")
        
    except Exception as e:
        print(f"Chat Model error: {e}")


def message_types_demo():
    """Show different message types in Chat Models"""
    
    from langchain_core.messages import (
        SystemMessage, 
        HumanMessage, 
        AIMessage
    )
    
    # Different message types for different roles
    system_msg = SystemMessage(content="You are a code reviewer.")
    human_msg = HumanMessage(content="Review this code: print('hello')")
    ai_msg = AIMessage(content="This code looks good - simple and clear.")
    
    print("Message types:")
    print(f"System: {system_msg.content}")
    print(f"Human: {human_msg.content}")
    print(f"AI: {ai_msg.content}")
    
    # Messages have metadata
    print(f"System message type: {system_msg.type}")
    print(f"Human message type: {human_msg.type}")


def conversation_context():
    """Show how Chat Models handle conversation context"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
    
    chat_model = ChatOpenAI(model="gpt-3.5-turbo")
    
    # Build conversation with context
    conversation = [
        SystemMessage(content="You are a helpful assistant."),
        HumanMessage(content="What is Python?"),
        AIMessage(content="Python is a programming language."),
        HumanMessage(content="What makes it popular?")  # References previous context
    ]
    
    try:
        # Chat Model understands the context
        result = chat_model.invoke(conversation)
        print(f"Contextual response: {result.content[:80]}...")
        
    except Exception as e:
        print(f"Error: {e}")


def llm_vs_chat_comparison():
    """Direct comparison of LLM vs Chat Model for same task"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.messages import HumanMessage
    
    task = "Explain APIs in one sentence"
    
    # Chat Model approach (recommended)
    chat_model = ChatOpenAI(model="gpt-3.5-turbo")
    
    try:
        # Chat Model with message format
        chat_result = chat_model.invoke([HumanMessage(content=task)])
        print(f"Chat Model: {chat_result.content}")
        
        # LLM approach would be:
        # llm = OpenAI(model="gpt-3.5-turbo-instruct")
        # llm_result = llm.invoke(task)
        
    except Exception as e:
        print(f"Error: {e}")


def when_to_use_each():
    """Guidelines for choosing between LLMs and Chat Models"""
    
    print("When to use LLMs:")
    print("- Simple text completion tasks")
    print("- Legacy code that expects text in/out")
    print("- Specific models that only support LLM interface")
    
    print("\nWhen to use Chat Models (Recommended):")
    print("- Interactive applications")
    print("- Conversational interfaces")
    print("- When you need system prompts")
    print("- Multi-turn conversations")
    print("- Most new applications")
    
    print("\nChat Models are more flexible and align with modern LLM training.")


def chat_model_with_templates():
    """Show Chat Models working with prompt templates"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    # Chat template with system and user messages
    template = ChatPromptTemplate.from_messages([
        ("system", "You are an expert {subject} tutor."),
        ("user", "Explain {concept} simply.")
    ])
    
    chat_model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    # Chain template + chat model + parser
    chain = template | chat_model | parser
    
    try:
        result = chain.invoke({
            "subject": "programming",
            "concept": "functions"
        })
        print(f"Template + Chat Model: {result[:80]}...")
        
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Compare LLMs vs Chat Models with practical examples"""
    
    # Traditional LLM interface
    basic_llm_usage()
    
    # Modern Chat Model interface
    basic_chat_model_usage()
    
    # Message types
    message_types_demo()
    
    # Conversation context
    conversation_context()
    
    # Direct comparison
    llm_vs_chat_comparison()
    
    # Decision guidelines
    when_to_use_each()
    
    # Chat Models with templates
    chat_model_with_templates()


if __name__ == "__main__":
    main()