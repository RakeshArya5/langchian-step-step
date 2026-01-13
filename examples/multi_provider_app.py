"""
examples/multi_provider_app.py

Multi-provider AI application that can work with OpenAI, Anthropic, or both.
This demonstrates the power of LangChain's provider-agnostic approach.

What this example shows:
- Building apps that work with multiple LLM providers
- Runtime provider switching based on user choice
- Cost optimization by choosing cheaper models for simple tasks
- Fallback mechanisms when one provider fails
- Comparing responses from different providers
"""

import os
from dotenv import load_dotenv


class MultiProviderAI:
    """AI application that can use multiple providers seamlessly"""
    
    def __init__(self):
        """Initialize with all available providers"""
        load_dotenv()
        
        from langchain_openai import ChatOpenAI
        from langchain_anthropic import ChatAnthropic
        from langchain_core.prompts import ChatPromptTemplate
        from langchain_core.output_parsers import StrOutputParser
        
        # Available models from different providers
        self.models = {
            "openai-fast": ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7),
            "openai-smart": ChatOpenAI(model="gpt-4", temperature=0.7),
            "anthropic-fast": ChatAnthropic(model="claude-3-haiku-20240307"),
            "anthropic-smart": ChatAnthropic(model="claude-3-sonnet-20240229")
        }
        
        # Common template that works with all providers
        self.template = ChatPromptTemplate.from_template(
            "You are a helpful assistant. {instruction}\n\nUser question: {question}"
        )
        
        self.parser = StrOutputParser()
    
    def ask_question(self, question, provider="openai-fast", instruction="Answer clearly and concisely."):
        """Ask a question using specified provider"""
        
        if provider not in self.models:
            return f"Unknown provider: {provider}"
        
        try:
            # Build chain with selected provider
            chain = self.template | self.models[provider] | self.parser
            
            result = chain.invoke({
                "question": question,
                "instruction": instruction
            })
            
            return result
            
        except Exception as e:
            return f"Error with {provider}: {e}"
    
    def ask_with_fallback(self, question, primary="openai-fast", fallback="anthropic-fast"):
        """Ask question with automatic fallback if primary provider fails"""
        
        # Try primary provider
        result = self.ask_question(question, primary)
        
        if result.startswith("Error"):
            print(f"Primary provider {primary} failed, trying {fallback}...")
            result = self.ask_question(question, fallback)
        
        return result
    
    def compare_providers(self, question, providers=None):
        """Compare responses from multiple providers"""
        
        if providers is None:
            providers = ["openai-fast", "anthropic-fast"]
        
        results = {}
        
        for provider in providers:
            if provider in self.models:
                result = self.ask_question(question, provider)
                results[provider] = result
        
        return results
    
    def cost_optimized_query(self, question, complexity="simple"):
        """Choose provider based on task complexity for cost optimization"""
        
        # Map complexity to appropriate models
        complexity_mapping = {
            "simple": "anthropic-fast",  # Cheapest option
            "medium": "openai-fast",     # Balanced option
            "complex": "anthropic-smart" # Most capable, reasonable cost
        }
        
        provider = complexity_mapping.get(complexity, "openai-fast")
        return self.ask_question(question, provider)


def demo_provider_switching():
    """Demonstrate switching between providers"""
    
    ai = MultiProviderAI()
    
    question = "What is artificial intelligence?"
    
    print("=== Provider Switching Demo ===")
    
    # Try different providers
    providers = ["openai-fast", "anthropic-fast"]
    
    for provider in providers:
        print(f"\nUsing {provider}:")
        result = ai.ask_question(question, provider)
        print(result[:100] + "..." if len(result) > 100 else result)


def demo_fallback_mechanism():
    """Demonstrate automatic fallback between providers"""
    
    ai = MultiProviderAI()
    
    question = "Explain machine learning"
    
    print("=== Fallback Mechanism Demo ===")
    
    # This will try OpenAI first, fallback to Anthropic if needed
    result = ai.ask_with_fallback(
        question,
        primary="openai-fast",
        fallback="anthropic-fast"
    )
    
    print(f"Final result: {result[:100]}...")


def demo_provider_comparison():
    """Compare responses from different providers"""
    
    ai = MultiProviderAI()
    
    question = "What are the benefits of using APIs?"
    
    print("=== Provider Comparison ===")
    
    # Get responses from multiple providers
    results = ai.compare_providers(
        question,
        providers=["openai-fast", "anthropic-fast"]
    )
    
    for provider, response in results.items():
        print(f"\n{provider.upper()}:")
        print(response[:150] + "..." if len(response) > 150 else response)


def demo_cost_optimization():
    """Demonstrate cost optimization by choosing appropriate models"""
    
    ai = MultiProviderAI()
    
    questions = [
        {"q": "Say hello", "complexity": "simple"},
        {"q": "Explain Python programming", "complexity": "medium"},
        {"q": "Design a microservices architecture", "complexity": "complex"}
    ]
    
    print("=== Cost Optimization Demo ===")
    
    for item in questions:
        print(f"\nQuestion ({item['complexity']}): {item['q']}")
        result = ai.cost_optimized_query(item['q'], item['complexity'])
        print(f"Answer: {result[:80]}...")


def demo_specialized_instructions():
    """Show how to use specialized instructions with different providers"""
    
    ai = MultiProviderAI()
    
    question = "What is Python?"
    
    print("=== Specialized Instructions Demo ===")
    
    # Different instruction styles
    instructions = [
        "Explain like I'm 5 years old",
        "Give a technical explanation for developers",
        "Provide a brief one-sentence answer"
    ]
    
    for instruction in instructions:
        print(f"\nInstruction: {instruction}")
        result = ai.ask_question(question, "openai-fast", instruction)
        print(f"Response: {result[:100]}...")


def interactive_multi_provider():
    """Interactive session where user can choose providers"""
    
    ai = MultiProviderAI()
    
    print("=== Interactive Multi-Provider AI ===")
    print("Available providers:", list(ai.models.keys()))
    print("Type 'quit' to exit, 'compare' to compare providers")
    
    while True:
        question = input("\nYour question: ")
        
        if question.lower() == 'quit':
            break
        
        if question.lower() == 'compare':
            question = input("Question to compare: ")
            if question:
                results = ai.compare_providers(question)
                for provider, response in results.items():
                    print(f"\n{provider}: {response[:100]}...")
            continue
        
        if not question.strip():
            continue
        
        provider = input("Choose provider (or press Enter for auto): ")
        
        if not provider:
            # Use cost-optimized selection
            result = ai.cost_optimized_query(question)
            print(f"\nAnswer (auto-selected): {result}")
        else:
            result = ai.ask_question(question, provider)
            print(f"\nAnswer ({provider}): {result}")


def main():
    """Run multi-provider application demos"""
    
    print("Multi-Provider AI Application")
    print("=" * 40)
    
    # Provider switching
    demo_provider_switching()
    
    # Fallback mechanism
    demo_fallback_mechanism()
    
    # Provider comparison
    demo_provider_comparison()
    
    # Cost optimization
    demo_cost_optimization()
    
    # Specialized instructions
    demo_specialized_instructions()
    
    # Interactive mode
    choice = input("\nRun interactive mode? (y/n): ")
    if choice.lower() == 'y':
        interactive_multi_provider()


if __name__ == "__main__":
    main()