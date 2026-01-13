"""
exercise/exercise.py

EXERCISE: Build an Advanced AI Assistant using LangChain

GOAL: Create a smart AI assistant that demonstrates all key LangChain concepts:
- Prompt templates for different conversation types
- Provider switching (OpenAI and Anthropic)
- Streaming responses for better UX
- Error handling and fallback mechanisms
- Different AI personalities based on context

YOUR TASK: Fill in the missing code to complete this advanced AI assistant.
The assistant should be able to:
1. Handle different types of conversations (casual, professional, creative)
2. Switch between AI providers based on user preference
3. Stream responses for real-time experience
4. Handle errors gracefully with fallbacks
5. Maintain conversation context

TODO: Complete the functions where you see # TODO comments
"""

import os
from dotenv import load_dotenv


class AdvancedAIAssistant:
    """Advanced AI assistant demonstrating LangChain concepts"""
    
    def __init__(self):
        """Initialize the assistant with templates and models"""
        load_dotenv()
        
        # TODO: Import required LangChain components
        # Hint: You'll need ChatOpenAI, ChatAnthropic, ChatPromptTemplate, StrOutputParser
        
        # TODO: Create different prompt templates for different conversation types
        # Create templates for: casual, professional, creative conversations
        self.templates = {
            "casual": None,      # TODO: Create casual conversation template
            "professional": None, # TODO: Create professional template  
            "creative": None     # TODO: Create creative template
        }
        
        # TODO: Create model instances for different providers
        self.models = {
            "openai": None,     # TODO: Create ChatOpenAI instance
            "anthropic": None   # TODO: Create ChatAnthropic instance
        }
        
        # TODO: Create output parser
        self.parser = None
    
    def create_chain(self, conversation_type, provider):
        """Create a chain for specific conversation type and provider"""
        
        # TODO: Get the appropriate template and model
        template = None  # TODO: Get template from self.templates
        model = None     # TODO: Get model from self.models
        
        # TODO: Create and return the chain using LCEL (template | model | parser)
        chain = None
        return chain
    
    def ask_question(self, question, conversation_type="casual", provider="openai"):
        """Ask a question with specified conversation type and provider"""
        
        try:
            # TODO: Create the chain
            chain = None  # TODO: Use create_chain method
            
            # TODO: Invoke the chain with the question
            response = None
            
            return {"success": True, "response": response, "provider": provider}
            
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def ask_with_streaming(self, question, conversation_type="casual", provider="openai"):
        """Ask question with streaming response"""
        
        try:
            # TODO: Create the chain
            chain = None
            
            print(f"Assistant ({provider}): ", end="", flush=True)
            
            # TODO: Stream the response
            # Hint: Use chain.stream() method
            
            print()  # New line after streaming
            
        except Exception as e:
            print(f"Error: {e}")
    
    def ask_with_fallback(self, question, conversation_type="casual"):
        """Ask question with automatic fallback between providers"""
        
        # TODO: Try primary provider (openai) first
        result = None  # TODO: Use ask_question method
        
        # TODO: If primary fails, try fallback provider (anthropic)
        if not result["success"]:
            print("Primary provider failed, trying fallback...")
            # TODO: Try with anthropic provider
        
        return result
    
    def compare_providers(self, question, conversation_type="casual"):
        """Compare responses from both providers"""
        
        providers = ["openai", "anthropic"]
        results = {}
        
        for provider in providers:
            # TODO: Get response from each provider
            result = None  # TODO: Use ask_question method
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
            
            # TODO: Handle special commands
            if question.lower() == 'stream':
                # TODO: Get question and run streaming response
                continue
            
            if question.lower() == 'compare':
                # TODO: Get question and compare providers
                continue
            
            if not question.strip():
                continue
            
            # TODO: Get conversation type and provider from user
            conv_type = input("Conversation type (casual/professional/creative): ") or "casual"
            provider = input("Provider (openai/anthropic): ") or "openai"
            
            # TODO: Get response using ask_question method
            result = None
            
            # TODO: Display the result
            if result["success"]:
                print(f"\nAssistant: {result['response']}")
            else:
                print(f"Error: {result['error']}")


def test_basic_functionality():
    """Test basic assistant functionality"""
    
    assistant = AdvancedAIAssistant()
    
    # TODO: Test basic question asking
    result = None  # TODO: Ask a simple question
    
    print("=== Basic Test ===")
    if result and result["success"]:
        print(f"Response: {result['response'][:100]}...")
    else:
        print("Basic test failed")


def test_different_conversation_types():
    """Test different conversation types"""
    
    assistant = AdvancedAIAssistant()
    
    question = "How do I learn programming?"
    
    print("=== Conversation Types Test ===")
    
    # TODO: Test all conversation types
    for conv_type in ["casual", "professional", "creative"]:
        # TODO: Get response for each conversation type
        result = None
        
        print(f"\n{conv_type.title()}: {result['response'][:80]}..." if result and result['success'] else f"{conv_type}: Failed")


def test_provider_comparison():
    """Test provider comparison"""
    
    assistant = AdvancedAIAssistant()
    
    question = "What is artificial intelligence?"
    
    print("=== Provider Comparison Test ===")
    
    # TODO: Compare providers
    results = None  # TODO: Use compare_providers method
    
    # TODO: Display results from both providers
    for provider, result in results.items():
        if result["success"]:
            print(f"\n{provider.title()}: {result['response'][:100]}...")
        else:
            print(f"{provider}: Failed")


def main():
    """Run the exercise"""
    
    print("LangChain Exercise: Advanced AI Assistant")
    print("=" * 50)
    
    # TODO: Uncomment these tests as you implement the functionality
    
    # test_basic_functionality()
    # test_different_conversation_types()
    # test_provider_comparison()
    
    # TODO: Uncomment to run interactive session
    # assistant = AdvancedAIAssistant()
    # assistant.interactive_session()
    
    print("\nComplete the TODOs to make the assistant work!")
    print("Check solution.py for the complete implementation.")


if __name__ == "__main__":
    main()