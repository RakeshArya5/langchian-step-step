"""
concepts/02_langchain_architecture.py

WHAT WE'RE GOING TO DO:
Understand LangChain's modular architecture through actual imports and usage.
See how different packages work together and learn the import patterns.

LangChain 0.3+ Architecture:
- langchain-core: Base abstractions and interfaces (foundation)
- langchain-openai: OpenAI-specific implementations  
- langchain-anthropic: Anthropic-specific implementations
- langchain: High-level chains and application patterns
- langchain-community: Community-maintained integrations

Key insight: You only install what you need, avoiding dependency bloat.
"""

import os
from dotenv import load_dotenv


def demonstrate_core_imports():
    """Show langchain-core imports - the foundation everything builds on"""
    
    # Core abstractions that all other packages use
    from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    print("Core imports successful:")
    print("- Messages: HumanMessage, SystemMessage, AIMessage")
    print("- Prompts: ChatPromptTemplate") 
    print("- Parsers: StrOutputParser")
    
    # Example: Create a message using core components
    human_msg = HumanMessage(content="Hello LangChain!")
    system_msg = SystemMessage(content="You are a helpful assistant")
    
    print(f"Human message: {human_msg.content}")
    print(f"System message: {system_msg.content}")


def demonstrate_provider_imports():
    """Show provider-specific imports - separate packages for each provider"""
    
    # OpenAI integration package
    from langchain_openai import ChatOpenAI
    
    # Anthropic integration package  
    from langchain_anthropic import ChatAnthropic
    
    print("\nProvider imports successful:")
    print("- langchain_openai: ChatOpenAI")
    print("- langchain_anthropic: ChatAnthropic")
    
    # These create actual model instances
    load_dotenv()
    
    try:
        openai_model = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
        anthropic_model = ChatAnthropic(model="claude-3-haiku-20240307")
        
        print("Model instances created successfully")
        
    except Exception as e:
        print(f"Error creating models (check API keys): {e}")


def demonstrate_high_level_imports():
    """Show langchain imports - high-level application components"""
    
    try:
        # High-level chain components
        from langchain.chains import LLMChain
        from langchain.schema import BaseOutputParser
        
        print("\nHigh-level imports successful:")
        print("- LLMChain: Pre-built chain patterns")
        print("- BaseOutputParser: Output processing base class")
        
    except ImportError as e:
        print(f"High-level imports not available: {e}")
        print("You may need: pip install langchain")


def show_package_relationships():
    """Demonstrate how packages work together"""
    
    load_dotenv()
    
    # Import from different packages that work together
    from langchain_core.messages import HumanMessage
    from langchain_core.output_parsers import StrOutputParser
    from langchain_openai import ChatOpenAI
    
    try:
        # Core + Provider packages working together
        model = ChatOpenAI(model="gpt-3.5-turbo")  # Provider package
        message = HumanMessage(content="Say hello")  # Core package
        parser = StrOutputParser()  # Core package
        
        # Chain them together (this shows LCEL preview)
        chain = model | parser
        result = chain.invoke([message])
        
        print(f"\nPackages working together: {result}")
        
    except Exception as e:
        print(f"Error: {e}")


def check_installations():
    """Check which LangChain packages are installed"""
    
    packages_to_check = [
        "langchain_core",
        "langchain_openai", 
        "langchain_anthropic",
        "langchain",
        "langchain_community"
    ]
    
    print("\nInstalled LangChain packages:")
    
    for package in packages_to_check:
        try:
            __import__(package)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} (not installed)")


def main():
    """Explore LangChain's modular architecture through imports"""
    
    print("=== LangChain Architecture Demo ===")
    
    # Step 1: Core foundation
    demonstrate_core_imports()
    
    # Step 2: Provider integrations  
    demonstrate_provider_imports()
    
    # Step 3: High-level components
    demonstrate_high_level_imports()
    
    # Step 4: Working together
    show_package_relationships()
    
    # Step 5: Check what's installed
    check_installations()


if __name__ == "__main__":
    main()