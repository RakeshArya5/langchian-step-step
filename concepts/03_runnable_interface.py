"""
concepts/03_runnable_interface.py

WHAT WE'RE GOING TO DO:
Learn the Runnable interface - the foundation of all LangChain components.
Every LangChain component (LLMs, prompts, chains) implements Runnable interface.

Key methods all Runnables have:
- invoke(): Run with single input
- batch(): Run with multiple inputs  
- stream(): Get results as they're generated
- astream(): Async streaming

This unified interface means once you learn one component, you know them all.
"""

import os
from dotenv import load_dotenv


def basic_runnable_usage():
    """Show basic Runnable methods with an LLM"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.messages import HumanMessage
    
    # Every LangChain component is a Runnable
    model = ChatOpenAI(model="gpt-3.5-turbo")
    message = [HumanMessage(content="What is Python?")]
    
    try:
        # invoke() - single input, get complete result
        result = model.invoke(message)
        print(f"invoke(): {result.content[:60]}...")
        
    except Exception as e:
        print(f"Error: {e}")


def batch_processing():
    """Show batch() method - process multiple inputs at once"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.messages import HumanMessage
    
    model = ChatOpenAI(model="gpt-3.5-turbo")
    
    # Multiple inputs for batch processing
    inputs = [
        [HumanMessage(content="What is AI?")],
        [HumanMessage(content="What is ML?")],
        [HumanMessage(content="What is Python?")]
    ]
    
    try:
        # batch() - process multiple inputs efficiently
        results = model.batch(inputs)
        
        for i, result in enumerate(results):
            print(f"Batch {i+1}: {result.content[:40]}...")
            
    except Exception as e:
        print(f"Error: {e}")


def streaming_responses():
    """Show stream() method - get results as they're generated"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.messages import HumanMessage
    
    model = ChatOpenAI(model="gpt-3.5-turbo")
    message = [HumanMessage(content="Write a short poem about coding")]
    
    try:
        print("Streaming response:")
        
        # stream() - get chunks as they're generated
        for chunk in model.stream(message):
            if chunk.content:
                print(chunk.content, end="", flush=True)
        
        print("\n")
        
    except Exception as e:
        print(f"Error: {e}")


def different_components_same_interface():
    """Show that different components use the same Runnable interface"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.messages import HumanMessage
    
    # Different components, same interface
    model = ChatOpenAI(model="gpt-3.5-turbo")
    prompt = ChatPromptTemplate.from_template("Explain {topic} in one sentence")
    parser = StrOutputParser()
    
    try:
        # All use invoke() method
        prompt_result = prompt.invoke({"topic": "machine learning"})
        model_result = model.invoke([HumanMessage(content="What is AI?")])
        parser_result = parser.invoke(model_result)
        
        print("All components use same methods:")
        print(f"Prompt: {len(prompt_result.messages)} messages")
        print(f"Model: {model_result.content[:40]}...")
        print(f"Parser: {parser_result[:40]}...")
        
    except Exception as e:
        print(f"Error: {e}")


def runnable_composition():
    """Show how Runnables can be chained together"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    # Individual Runnables
    prompt = ChatPromptTemplate.from_template("Explain {topic} simply")
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    try:
        # Chain Runnables together with | operator
        chain = prompt | model | parser
        
        # The chain is also a Runnable with same interface
        result = chain.invoke({"topic": "APIs"})
        print(f"Chained result: {result[:60]}...")
        
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Demonstrate the Runnable interface across different components"""
    
    # Basic usage
    basic_runnable_usage()
    
    # Batch processing
    batch_processing()
    
    # Streaming
    streaming_responses()
    
    # Same interface across components
    different_components_same_interface()
    
    # Composition
    runnable_composition()


if __name__ == "__main__":
    main()