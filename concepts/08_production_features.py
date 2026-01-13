"""
concepts/08_production_features.py

WHAT WE'RE GOING TO DO:
Learn LangChain's built-in production features that make applications robust and scalable.
These features work automatically with any LangChain component.

Production features covered:
- Streaming responses for better user experience
- Async support for high-concurrency applications
- Automatic retry logic with exponential backoff
- Error handling and graceful degradation
- Built-in monitoring and tracing capabilities

These features require no additional code - they're built into LangChain's core.
"""

import os
import asyncio
from dotenv import load_dotenv


def streaming_responses():
    """Show streaming responses for better user experience"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    prompt = ChatPromptTemplate.from_template("Write a short story about {topic}")
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    chain = prompt | model | parser
    
    try:
        print("Streaming response:")
        
        # stream() method works automatically on any LangChain component
        for chunk in chain.stream({"topic": "a coding robot"}):
            print(chunk, end="", flush=True)
        
        print("\n")
        
    except Exception as e:
        print(f"Error: {e}")


def batch_processing():
    """Show efficient batch processing for multiple inputs"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    prompt = ChatPromptTemplate.from_template("Define {term} briefly")
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    chain = prompt | model | parser
    
    # Multiple inputs processed efficiently
    inputs = [
        {"term": "API"},
        {"term": "JSON"},
        {"term": "HTTP"},
        {"term": "REST"}
    ]
    
    try:
        # batch() processes multiple inputs in parallel when possible
        results = chain.batch(inputs)
        
        for i, result in enumerate(results):
            print(f"Definition {i+1}: {result[:50]}...")
            
    except Exception as e:
        print(f"Error: {e}")


async def async_support():
    """Show async support for high-concurrency applications"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    prompt = ChatPromptTemplate.from_template("Explain {concept} in one sentence")
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    chain = prompt | model | parser
    
    try:
        # ainvoke() for async operations
        result = await chain.ainvoke({"concept": "async programming"})
        print(f"Async result: {result}")
        
        # astream() for async streaming
        print("Async streaming:")
        async for chunk in chain.astream({"concept": "concurrency"}):
            print(chunk, end="", flush=True)
        print("\n")
        
    except Exception as e:
        print(f"Async error: {e}")


def error_handling_and_retries():
    """Show built-in error handling and retry mechanisms"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.runnables import RunnableRetry
    
    prompt = ChatPromptTemplate.from_template("Answer: {question}")
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    # Add retry logic to chain
    chain_with_retry = RunnableRetry(
        bound=prompt | model | parser,
        max_attempts=3,
        wait_exponential_jitter=True
    )
    
    try:
        result = chain_with_retry.invoke({"question": "What is resilience?"})
        print(f"Retry-enabled result: {result}")
        
    except Exception as e:
        print(f"Error after retries: {e}")


def fallback_chains():
    """Show fallback patterns for graceful degradation"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_anthropic import ChatAnthropic
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.runnables import RunnableFallback
    
    prompt = ChatPromptTemplate.from_template("Explain {topic}")
    parser = StrOutputParser()
    
    # Primary and fallback models
    primary_model = ChatOpenAI(model="gpt-3.5-turbo")
    fallback_model = ChatAnthropic(model="claude-3-haiku-20240307")
    
    # Create chains
    primary_chain = prompt | primary_model | parser
    fallback_chain = prompt | fallback_model | parser
    
    # Fallback chain - tries primary, falls back to secondary
    robust_chain = RunnableFallback(
        runnable=primary_chain,
        fallbacks=[fallback_chain]
    )
    
    try:
        result = robust_chain.invoke({"topic": "fault tolerance"})
        print(f"Robust chain result: {result[:80]}...")
        
    except Exception as e:
        print(f"Error: {e}")


def monitoring_and_tracing():
    """Show built-in monitoring capabilities"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.tracers import ConsoleCallbackHandler
    
    # Enable console tracing to see what happens
    tracer = ConsoleCallbackHandler()
    
    prompt = ChatPromptTemplate.from_template("Summarize: {text}")
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    chain = prompt | model | parser
    
    try:
        # Chain execution is automatically traced
        result = chain.invoke(
            {"text": "LangChain provides monitoring capabilities"},
            config={"callbacks": [tracer]}
        )
        print(f"Traced result: {result}")
        
    except Exception as e:
        print(f"Error: {e}")


def concurrent_processing():
    """Show concurrent processing capabilities"""
    
    import time
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    prompt = ChatPromptTemplate.from_template("Rate {item} from 1-10")
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    chain = prompt | model | parser
    
    items = [
        {"item": "Python programming"},
        {"item": "JavaScript development"}, 
        {"item": "Database design"},
        {"item": "API development"}
    ]
    
    try:
        start_time = time.time()
        
        # Batch processing runs concurrently when possible
        results = chain.batch(items, config={"max_concurrency": 2})
        
        end_time = time.time()
        
        print(f"Processed {len(items)} items in {end_time - start_time:.2f} seconds")
        for i, result in enumerate(results):
            print(f"Rating {i+1}: {result[:40]}...")
            
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Demonstrate LangChain's production features"""
    
    # Streaming responses
    streaming_responses()
    
    # Batch processing
    batch_processing()
    
    # Async support
    print("Running async example:")
    asyncio.run(async_support())
    
    # Error handling and retries
    error_handling_and_retries()
    
    # Fallback patterns
    fallback_chains()
    
    # Monitoring and tracing
    monitoring_and_tracing()
    
    # Concurrent processing
    concurrent_processing()


if __name__ == "__main__":
    main()