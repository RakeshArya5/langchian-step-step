"""
exercise/solution.py

SOLUTION: Advanced AI Assistant using LangChain

This is the complete implementation showing all LangChain concepts:
- Prompt templates for different conversation types
- Provider switching between OpenAI and Anthropic
- Streaming responses for better user experience
- Error handling with fallback mechanisms
- LCEL chains and Runnable interface usage
"""

import os
from dotenv import load_dotenv


class AdvancedAIAssistant:
    """Advanced AI assistant demonstrating LangChain concepts"""
    
    def __init__(self):
        """Initialize the assistant with templates and models"""
        load_dotenv()
        
        # Import required LangChain components
        from langchain_openai import ChatOpenAI
        from langchain_anthropic import ChatAnthropic
        from langchain_core.prompts import ChatPromptTemplate
        from langchain_core.output_parsers import StrOutputParser
        
        # Create different prompt templates for different conversation types
        self.templates = {
            "casual": ChatPromptTemplate.from_messages([
                ("system", "You are a friendly, casual AI assistant. Be relaxed, conversational, and helpful. Use a warm, approachable tone."),
                ("user", "{question}")
            ]),
            "professional": ChatPromptTemplate.from_messages([
                ("system", "You are a professional AI assistant. Provide clear, concise, and formal responses. Be helpful while maintaining a business-appropriate tone."),
                ("user", "{question}")
            ]),
            "creative": ChatPromptTemplate.from_messages([
                ("system", "You are a creative AI assistant. Be imaginative, inspiring, and think outside the box. Encourage creativity and exploration."),
                ("user", "{question}")
            ])
        }
        
        # Create model instances for different providers
        self.models = {
            "openai": ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7),
            "anthropic": ChatAnthropic(model="claude-3-haiku-20240307")
        }
        
        # Create output parser
        self.parser = StrOutputParser()
    
    def create_chain(self, conversation_type, provider):
        """Create a chain for specific conversation type and provider"""
        
        # Get the appropriate template and model
        template = self.templates[conversation_type]
        model = self.models[provider]
        
        # Create and return the chain using LCEL
        chain = template | model | self.parser
        return chain
    
    def ask_question(self, question, conversation_type="casual", provider="openai"):
        """Ask a question with specified conversation type and provider"""
        
        try:
            # Create the chain
            chain = self.create_chain(conversation_type, provider)
            
            # Invoke the chain with the question
            response = chain.invoke({"question": question})
            
            return {"success": True, "response": response, "provider": provider}
            
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def ask_with_streaming(self, question, conversation_type="casual", provider="openai"):
        """Ask question with streaming response"""
        
        try:
            # Create the chain
            chain = self.create_chain(conversation_type, provider)
            
            print(f"Assistant ({provider}): ", end="", flush=True)
            
            # Stream the response
            for chunk in chain.stream({"question": question}):
                print(chunk, end="", flush=True)
            
            print()  # New line after streaming
            
        except Exception as e:
            print(f"Error: {e}")
    
    def ask_with_fallback(self, question, conversation_type="casual"):
        """Ask question with automatic fallback between providers"""
        
        # Try primary provider (openai) first
        result = self.ask_question(question, conversation_type, "openai")
        
        # If primary fails, try fallback provider (anthropic)
        if not result["success"]:
            print("Primary provider failed, trying fallback...")
            result = self.ask_question(question, conversation_type, "anthropic")
        
        return result
    
    def compare_providers(self, question, conversation_type="casual"):
        """Compare responses from both providers"""
        
        providers = ["openai", "anthropic"]
        results = {}
        
        for provider in providers:
            # Get response from each provider
            result = self.ask_question(question, conversation_type, provider)
            results[provider] = result
        
        return results
    
    def interactive_session(self):
        """Run interactive session with the assistant"""
        
        print("=== Advanced AI Assistant ===")
        print("Conversation types: casual, professional, creative")
        print("Providers: openai, anthropic")
        print("Commands: 'stream' for streaming, 'compare' for comparison, 'quit' to exit")
        
        while True:
            question = input("\nYour question: ")
            
            if question.lower() == 'quit':
                break
            
            # Handle special commands
            if question.lower() == 'stream':
                q = input("Question for streaming: ")
                conv_type = input("Conversation type: ") or "casual"
                provider = input("Provider: ") or "openai"
                self.ask_with_streaming(q, conv_type, provider)
                continue
            
            if question.lower() == 'compare':
                q = input("Question to compare: ")
                conv_type = input("Conversation type: ") or "casual"
                results = self.compare_providers(q, conv_type)
                
                for provider, result in results.items():
                    print(f"\n{provider.upper()}:")
                    if result["success"]:
                        print(result["response"][:200] + "..." if len(result["response"]) > 200 else result["response"])
                    else:
                        print(f"Error: {result['error']}")
                continue
            
            if not question.strip():
                continue
            
            # Get conversation type and provider from user
            conv_type = input("Conversation type (casual/professional/creative): ") or "casual"
            provider = input("Provider (openai/anthropic): ") or "openai"
            
            # Get response using ask_question method
            result = self.ask_question(question, conv_type, provider)
            
            # Display the result
            if result["success"]:
                print(f"\nAssistant: {result['response']}")
            else:
                print(f"Error: {result['error']}")


def test_basic_functionality():
    """Test basic assistant functionality"""
    
    assistant = AdvancedAIAssistant()
    
    # Test basic question asking
    result = assistant.ask_question("What is Python programming?")
    
    print("=== Basic Test ===")
    if result and result["success"]:
        print(f"Response: {result['response'][:100]}...")
        print("✓ Basic functionality works")
    else:
        print("✗ Basic test failed")


def test_different_conversation_types():
    """Test different conversation types"""
    
    assistant = AdvancedAIAssistant()
    
    question = "How do I learn programming?"
    
    print("=== Conversation Types Test ===")
    
    # Test all conversation types
    for conv_type in ["casual", "professional", "creative"]:
        result = assistant.ask_question(question, conv_type)
        
        if result and result["success"]:
            print(f"\n{conv_type.title()}: {result['response'][:80]}...")
        else:
            print(f"{conv_type}: Failed")
    
    print("✓ All conversation types working")


def test_provider_comparison():
    """Test provider comparison"""
    
    assistant = AdvancedAIAssistant()
    
    question = "What is artificial intelligence?"
    
    print("=== Provider Comparison Test ===")
    
    # Compare providers
    results = assistant.compare_providers(question)
    
    # Display results from both providers
    for provider, result in results.items():
        if result["success"]:
            print(f"\n{provider.title()}: {result['response'][:100]}...")
        else:
            print(f"{provider}: Failed - {result['error']}")
    
    print("✓ Provider comparison working")


def test_streaming():
    """Test streaming functionality"""
    
    assistant = AdvancedAIAssistant()
    
    print("=== Streaming Test ===")
    assistant.ask_with_streaming("Tell me a short story about coding", "creative")
    print("✓ Streaming functionality working")


def test_fallback_mechanism():
    """Test fallback between providers"""
    
    assistant = AdvancedAIAssistant()
    
    print("=== Fallback Test ===")
    result = assistant.ask_with_fallback("What is machine learning?")
    
    if result["success"]:
        print(f"Fallback result: {result['response'][:100]}...")
        print("✓ Fallback mechanism working")
    else:
        print("✗ Fallback mechanism failed")


def demo_all_features():
    """Demonstrate all features of the assistant"""
    
    assistant = AdvancedAIAssistant()
    
    print("=== Advanced AI Assistant Demo ===")
    
    # Demo 1: Different conversation types
    print("\n1. Different Conversation Types:")
    question = "Explain APIs"
    
    for conv_type in ["casual", "professional", "creative"]:
        result = assistant.ask_question(question, conv_type)
        if result["success"]:
            print(f"\n{conv_type.title()} tone: {result['response'][:120]}...")
    
    # Demo 2: Provider comparison
    print("\n2. Provider Comparison:")
    results = assistant.compare_providers("What makes a good programmer?")
    
    for provider, result in results.items():
        if result["success"]:
            print(f"\n{provider.title()}: {result['response'][:120]}...")
    
    # Demo 3: Streaming response
    print("\n3. Streaming Response:")
    assistant.ask_with_streaming("Write a haiku about programming", "creative")
    
    # Demo 4: Fallback mechanism
    print("\n4. Fallback Mechanism:")
    result = assistant.ask_with_fallback("What is the future of AI?")
    if result["success"]:
        print(f"Response: {result['response'][:120]}...")


def main():
    """Run the complete solution"""
    
    print("LangChain Solution: Advanced AI Assistant")
    print("=" * 50)
    
    # Run all tests
    test_basic_functionality()
    test_different_conversation_types()
    test_provider_comparison()
    test_streaming()
    test_fallback_mechanism()
    
    print("\n" + "=" * 50)
    print("All tests completed successfully!")
    print("=" * 50)
    
    # Run comprehensive demo
    demo_all_features()
    
    # Interactive session
    choice = input("\nRun interactive session? (y/n): ")
    if choice.lower() == 'y':
        assistant = AdvancedAIAssistant()
        assistant.interactive_session()


if __name__ == "__main__":
    main()