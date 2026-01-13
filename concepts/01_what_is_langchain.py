"""
concepts/01_what_is_langchain.py

WHAT WE'RE GOING TO DO:
Compare direct API usage with LangChain approach to understand why LangChain exists.
See the same task implemented both ways and understand the benefits of abstraction.

Problems with direct APIs:
- Provider-specific code that doesn't work with other providers  
- Different response formats require custom parsing
- No built-in retry logic, streaming, or monitoring
- Repetitive authentication and error handling

LangChain solution:
- Unified interface works with any provider
- Consistent response format
- Built-in production features
"""

import openai
import anthropic
import os
from dotenv import load_dotenv


def direct_api_approach():
    """Show how we do the same task with direct APIs - provider specific code"""
    
    load_dotenv()
    
    question = "What is machine learning?"
    
    # OpenAI approach - specific to OpenAI
    def ask_openai():
        client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": question}]
        )
        # OpenAI-specific response parsing
        return response.choices[0].message.content
    
    # Anthropic approach - completely different code
    def ask_anthropic():
        client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        response = client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=100,
            messages=[{"role": "user", "content": question}]
        )
        # Anthropic-specific response parsing
        return response.content[0].text
    
    try:
        openai_result = ask_openai()
        print(f"OpenAI result: {openai_result[:80]}...")
    except Exception as e:
        print(f"OpenAI error: {e}")
    
    try:
        anthropic_result = ask_anthropic()
        print(f"Anthropic result: {anthropic_result[:80]}...")
    except Exception as e:
        print(f"Anthropic error: {e}")


def langchain_approach():
    """Show the same task with LangChain - unified interface"""
    
    load_dotenv()
    
    # Import LangChain components
    from langchain_openai import ChatOpenAI
    from langchain_anthropic import ChatAnthropic
    from langchain_core.messages import HumanMessage
    
    question = "What is machine learning?"
    message = [HumanMessage(content=question)]
    
    # Same interface for both providers
    openai_model = ChatOpenAI(model="gpt-3.5-turbo")
    anthropic_model = ChatAnthropic(model="claude-3-haiku-20240307")
    
    try:
        # Same method call works with both providers
        openai_result = openai_model.invoke(message)
        print(f"OpenAI via LangChain: {openai_result.content[:80]}...")
        
        anthropic_result = anthropic_model.invoke(message)
        print(f"Anthropic via LangChain: {anthropic_result.content[:80]}...")
        
    except Exception as e:
        print(f"Error: {e}")


def provider_switching_demo():
    """Show how easy it is to switch providers with LangChain"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_anthropic import ChatAnthropic
    from langchain_core.messages import HumanMessage
    
    def ask_question(model, question):
        """Same function works with any LangChain model"""
        message = [HumanMessage(content=question)]
        response = model.invoke(message)
        return response.content
    
    question = "Explain Python in one sentence"
    
    # Switch providers by just changing the model - same function
    openai_model = ChatOpenAI(model="gpt-3.5-turbo")
    anthropic_model = ChatAnthropic(model="claude-3-haiku-20240307")
    
    try:
        # Same function, different providers
        result1 = ask_question(openai_model, question)
        result2 = ask_question(anthropic_model, question)
        
        print(f"OpenAI: {result1}")
        print(f"Anthropic: {result2}")
        
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Compare direct API usage vs LangChain approach"""
    
    print("=== Direct API Approach ===")
    print("Provider-specific code, different parsing for each")
    direct_api_approach()
    
    print("\n=== LangChain Approach ===") 
    print("Unified interface, same code for all providers")
    langchain_approach()
    
    print("\n=== Provider Switching ===")
    print("Same function works with any provider")
    provider_switching_demo()


if __name__ == "__main__":
    main()