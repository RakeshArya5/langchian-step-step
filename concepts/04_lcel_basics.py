"""
concepts/04_lcel_basics.py

WHAT WE'RE GOING TO DO:
Learn LangChain Expression Language (LCEL) - the declarative way to compose Runnables.
LCEL uses the | operator to chain components together into powerful workflows.

Key LCEL concepts:
- Chain components with | operator (pipe)
- Automatic optimization, streaming, and async support  
- Any LCEL chain is also a Runnable
- Declarative: describe what you want, not how to implement it

LCEL handles parallelization, streaming, and error handling automatically.
"""

import os
from dotenv import load_dotenv


def basic_lcel_chain():
    """Create a simple LCEL chain: prompt | model | parser"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    # Individual components
    prompt = ChatPromptTemplate.from_template("Tell me a joke about {topic}")
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    # LCEL: Chain with | operator
    chain = prompt | model | parser
    
    try:
        # Chain is a Runnable - use invoke()
        result = chain.invoke({"topic": "programming"})
        print(f"Basic chain: {result}")
        
    except Exception as e:
        print(f"Error: {e}")


def lcel_with_multiple_inputs():
    """Show LCEL chain with multiple input variables"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    # Prompt with multiple variables
    prompt = ChatPromptTemplate.from_template(
        "You are a {role}. Explain {concept} in {style} style."
    )
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    # Same LCEL pattern
    chain = prompt | model | parser
    
    try:
        result = chain.invoke({
            "role": "teacher",
            "concept": "APIs", 
            "style": "simple"
        })
        print(f"Multi-input chain: {result[:80]}...")
        
    except Exception as e:
        print(f"Error: {e}")


def lcel_automatic_streaming():
    """Show that LCEL chains automatically support streaming"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    prompt = ChatPromptTemplate.from_template("Write a short story about {topic}")
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    # Create LCEL chain
    chain = prompt | model | parser
    
    try:
        print("LCEL streaming (automatic):")
        
        # stream() works automatically on any LCEL chain
        for chunk in chain.stream({"topic": "a robot learning to code"}):
            print(chunk, end="", flush=True)
        
        print("\n")
        
    except Exception as e:
        print(f"Error: {e}")


def lcel_batch_processing():
    """Show LCEL chains work with batch processing automatically"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    prompt = ChatPromptTemplate.from_template("Define {term} in one sentence")
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    chain = prompt | model | parser
    
    # Multiple inputs for batch processing
    inputs = [
        {"term": "API"},
        {"term": "JSON"},
        {"term": "HTTP"}
    ]
    
    try:
        # batch() works automatically on LCEL chains
        results = chain.batch(inputs)
        
        for i, result in enumerate(results):
            print(f"Batch {i+1}: {result}")
            
    except Exception as e:
        print(f"Error: {e}")


def complex_lcel_chain():
    """Build a more complex LCEL chain with multiple steps"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.runnables import RunnableLambda
    
    # Custom function as a Runnable
    def make_uppercase(text):
        """Convert text to uppercase - shows custom Runnables"""
        return text.upper()
    
    # Components
    prompt = ChatPromptTemplate.from_template("Say hello to {name}")
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    uppercase = RunnableLambda(make_uppercase)
    
    try:
        # Complex LCEL chain with custom function
        chain = prompt | model | parser | uppercase
        
        result = chain.invoke({"name": "Alice"})
        print(f"Complex chain: {result}")
        
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Demonstrate LCEL basics and automatic features"""
    
    # Basic LCEL chaining
    basic_lcel_chain()
    
    # Multiple inputs
    lcel_with_multiple_inputs()
    
    # Automatic streaming
    lcel_automatic_streaming()
    
    # Automatic batch processing
    lcel_batch_processing()
    
    # Complex chains
    complex_lcel_chain()


if __name__ == "__main__":
    main()