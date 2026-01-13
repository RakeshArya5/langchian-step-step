"""
concepts/07_provider_switching.py

WHAT WE'RE GOING TO DO:
Demonstrate LangChain's provider-agnostic approach - same code works with any LLM.
Switch between OpenAI and Anthropic by changing just the model configuration.

Key benefits:
- No vendor lock-in - switch providers easily
- Compare responses from different models
- Optimize costs by using cheapest suitable model
- Future-proof applications against provider changes

This is one of LangChain's most powerful features for production applications.
"""

import os
from dotenv import load_dotenv


def same_code_different_providers():
    """Show how the same function works with different providers"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_anthropic import ChatAnthropic
    from langchain_core.messages import HumanMessage
    
    def ask_question(model, question):
        """Universal function - works with any LangChain model"""
        message = [HumanMessage(content=question)]
        response = model.invoke(message)
        return response.content
    
    # Different providers, same interface
    openai_model = ChatOpenAI(model="gpt-3.5-turbo")
    anthropic_model = ChatAnthropic(model="claude-3-haiku-20240307")
    
    question = "What is machine learning?"
    
    try:
        # Same function works with both providers
        openai_answer = ask_question(openai_model, question)
        anthropic_answer = ask_question(anthropic_model, question)
        
        print(f"OpenAI: {openai_answer[:80]}...")
        print(f"Anthropic: {anthropic_answer[:80]}...")
        
    except Exception as e:
        print(f"Error: {e}")


def chain_with_different_providers():
    """Show LCEL chains working with different providers"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_anthropic import ChatAnthropic
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    # Same prompt and parser for both
    prompt = ChatPromptTemplate.from_template("Explain {topic} in simple terms")
    parser = StrOutputParser()
    
    # Different models, same chain structure
    openai_model = ChatOpenAI(model="gpt-3.5-turbo")
    anthropic_model = ChatAnthropic(model="claude-3-haiku-20240307")
    
    # Chains with different providers
    openai_chain = prompt | openai_model | parser
    anthropic_chain = prompt | anthropic_model | parser
    
    try:
        topic = {"topic": "APIs"}
        
        # Same input, different providers
        openai_result = openai_chain.invoke(topic)
        anthropic_result = anthropic_chain.invoke(topic)
        
        print(f"OpenAI chain: {openai_result[:80]}...")
        print(f"Anthropic chain: {anthropic_result[:80]}...")
        
    except Exception as e:
        print(f"Error: {e}")


def configuration_based_switching():
    """Show how to switch providers based on configuration"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_anthropic import ChatAnthropic
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    def create_model(provider_name):
        """Factory function to create models based on configuration"""
        if provider_name == "openai":
            return ChatOpenAI(model="gpt-3.5-turbo")
        elif provider_name == "anthropic":
            return ChatAnthropic(model="claude-3-haiku-20240307")
        else:
            raise ValueError(f"Unknown provider: {provider_name}")
    
    def create_chain(provider_name):
        """Create complete chain with specified provider"""
        model = create_model(provider_name)
        prompt = ChatPromptTemplate.from_template("Define {term}")
        parser = StrOutputParser()
        return prompt | model | parser
    
    try:
        # Switch providers with configuration
        providers = ["openai", "anthropic"]
        
        for provider in providers:
            chain = create_chain(provider)
            result = chain.invoke({"term": "artificial intelligence"})
            print(f"{provider.title()}: {result[:60]}...")
            
    except Exception as e:
        print(f"Error: {e}")


def cost_optimization_switching():
    """Show switching between models based on task complexity"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_anthropic import ChatAnthropic
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    def get_model_for_task(task_complexity):
        """Choose model based on task complexity and cost"""
        if task_complexity == "simple":
            # Use cheapest model for simple tasks
            return ChatAnthropic(model="claude-3-haiku-20240307")
        elif task_complexity == "complex":
            # Use more capable model for complex tasks
            return ChatOpenAI(model="gpt-4")
        else:
            # Default to balanced option
            return ChatOpenAI(model="gpt-3.5-turbo")
    
    prompt = ChatPromptTemplate.from_template("{task}")
    parser = StrOutputParser()
    
    tasks = [
        {"task": "Say hello", "complexity": "simple"},
        {"task": "Explain quantum computing", "complexity": "complex"},
        {"task": "What is Python?", "complexity": "medium"}
    ]
    
    try:
        for task_info in tasks:
            model = get_model_for_task(task_info["complexity"])
            chain = prompt | model | parser
            
            result = chain.invoke({"task": task_info["task"]})
            print(f"{task_info['complexity'].title()}: {result[:50]}...")
            
    except Exception as e:
        print(f"Error: {e}")


def fallback_provider_pattern():
    """Show fallback pattern - try one provider, fall back to another"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_anthropic import ChatAnthropic
    from langchain_core.messages import HumanMessage
    
    def robust_llm_call(question, primary_provider="openai"):
        """Try primary provider, fallback to secondary if it fails"""
        
        providers = {
            "openai": ChatOpenAI(model="gpt-3.5-turbo"),
            "anthropic": ChatAnthropic(model="claude-3-haiku-20240307")
        }
        
        # Determine fallback provider
        fallback = "anthropic" if primary_provider == "openai" else "openai"
        
        message = [HumanMessage(content=question)]
        
        try:
            # Try primary provider
            result = providers[primary_provider].invoke(message)
            print(f"Success with {primary_provider}: {result.content[:60]}...")
            return result.content
            
        except Exception as e:
            print(f"Primary provider {primary_provider} failed: {e}")
            
            try:
                # Try fallback provider
                result = providers[fallback].invoke(message)
                print(f"Fallback {fallback} worked: {result.content[:60]}...")
                return result.content
                
            except Exception as e2:
                print(f"Both providers failed: {e2}")
                return "Sorry, AI services are currently unavailable."
    
    # Test the fallback pattern
    robust_llm_call("What is programming?")


def main():
    """Demonstrate provider switching capabilities"""
    
    # Same code, different providers
    same_code_different_providers()
    
    # Chains with different providers
    chain_with_different_providers()
    
    # Configuration-based switching
    configuration_based_switching()
    
    # Cost optimization
    cost_optimization_switching()
    
    # Fallback pattern
    fallback_provider_pattern()


if __name__ == "__main__":
    main()