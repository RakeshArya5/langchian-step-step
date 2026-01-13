"""
concepts/05_prompt_templates.py

WHAT WE'RE GOING TO DO:
Learn to use prompt templates instead of hardcoded strings.
Templates make prompts reusable, testable, and maintainable.

Problems with hardcoded prompts:
- Hard to change and maintain
- Can't reuse with different variables
- No type safety for variables
- Difficult to test and version

Prompt template benefits:
- Reusable with different variables
- Type safety and validation
- Easy to test and modify
- Version control friendly
"""

import os
from dotenv import load_dotenv


def hardcoded_vs_template():
    """Compare hardcoded strings vs prompt templates"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import PromptTemplate
    
    model = ChatOpenAI(model="gpt-3.5-turbo")
    
    # BAD: Hardcoded prompt - hard to maintain and reuse
    def hardcoded_approach(topic):
        hardcoded_prompt = f"Explain {topic} in simple terms for beginners"
        # This approach doesn't work well with LangChain
        return hardcoded_prompt
    
    # GOOD: Template approach - reusable and maintainable
    template = PromptTemplate(
        input_variables=["topic"],
        template="Explain {topic} in simple terms for beginners"
    )
    
    try:
        # Template can be used with invoke()
        formatted_prompt = template.invoke({"topic": "machine learning"})
        print(f"Template result: {formatted_prompt.text}")
        
        # Templates work with different variables
        formatted_prompt2 = template.invoke({"topic": "APIs"})
        print(f"Reused template: {formatted_prompt2.text}")
        
    except Exception as e:
        print(f"Error: {e}")


def chat_prompt_templates():
    """Learn ChatPromptTemplate for conversation-style prompts"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    # ChatPromptTemplate handles system/user/assistant messages
    chat_template = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful {role} assistant."),
        ("user", "Explain {topic} to me")
    ])
    
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    # Chain template with model
    chain = chat_template | model | parser
    
    try:
        result = chain.invoke({
            "role": "programming", 
            "topic": "variables in Python"
        })
        print(f"Chat template: {result[:80]}...")
        
    except Exception as e:
        print(f"Error: {e}")


def template_with_multiple_variables():
    """Show templates with multiple input variables"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    # Template with multiple variables
    multi_var_template = ChatPromptTemplate.from_template(
        """You are a {expertise_level} {subject} expert.
        
        Question: {question}
        
        Please provide a {response_style} answer."""
    )
    
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    chain = multi_var_template | model | parser
    
    try:
        result = chain.invoke({
            "expertise_level": "senior",
            "subject": "Python",
            "question": "What are decorators?",
            "response_style": "concise"
        })
        print(f"Multi-variable: {result[:80]}...")
        
    except Exception as e:
        print(f"Error: {e}")


def template_reusability():
    """Show how templates can be reused for different scenarios"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    # One template, multiple use cases
    explanation_template = ChatPromptTemplate.from_template(
        "Explain {concept} to a {audience} in {length} format"
    )
    
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    chain = explanation_template | model | parser
    
    # Different scenarios with same template
    scenarios = [
        {"concept": "APIs", "audience": "beginner", "length": "brief"},
        {"concept": "databases", "audience": "student", "length": "detailed"},
        {"concept": "functions", "audience": "child", "length": "simple"}
    ]
    
    try:
        for i, scenario in enumerate(scenarios, 1):
            result = chain.invoke(scenario)
            print(f"Scenario {i}: {result[:60]}...")
            
    except Exception as e:
        print(f"Error: {e}")


def template_composition():
    """Show how to build complex prompts with templates"""
    
    from langchain_core.prompts import ChatPromptTemplate
    
    # Build prompt step by step
    system_message = "You are an expert code reviewer."
    
    user_template = """
    Review this {language} code:
    
    ```{language}
    {code}
    ```
    
    Focus on: {review_aspects}
    """
    
    # Compose into chat template
    review_template = ChatPromptTemplate.from_messages([
        ("system", system_message),
        ("user", user_template)
    ])
    
    try:
        # Test template formatting
        formatted = review_template.invoke({
            "language": "python",
            "code": "def hello():\n    print('Hello')",
            "review_aspects": "style and best practices"
        })
        
        print("Complex template formatted:")
        for message in formatted.messages:
            print(f"{message.type}: {message.content[:50]}...")
            
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Demonstrate prompt template concepts and benefits"""
    
    # Hardcoded vs template comparison
    hardcoded_vs_template()
    
    # Chat-style templates
    chat_prompt_templates()
    
    # Multiple variables
    template_with_multiple_variables()
    
    # Reusability
    template_reusability()
    
    # Complex template composition
    template_composition()


if __name__ == "__main__":
    main()