"""
examples/content_generator.py

Template-based content generation system using LangChain.
Generate different types of content (emails, blogs, social posts) with consistent quality.

What this example shows:
- Template-based content generation for different formats
- Reusable templates for consistent branding
- Dynamic content based on input parameters
- Batch content generation for efficiency
"""

import os
from dotenv import load_dotenv


def create_email_generator():
    """Create a chain for generating professional emails"""
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    email_template = ChatPromptTemplate.from_template("""
    Write a professional {email_type} email with the following details:
    
    Recipient: {recipient}
    Subject matter: {subject}
    Tone: {tone}
    Key points to include: {key_points}
    
    Make it clear, concise, and appropriate for business communication.
    Include a proper greeting and closing.
    """)
    
    model = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
    parser = StrOutputParser()
    
    return email_template | model | parser


def create_blog_generator():
    """Create a chain for generating blog post content"""
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    blog_template = ChatPromptTemplate.from_template("""
    Write a {post_length} blog post about {topic} for {target_audience}.
    
    Style: {writing_style}
    Include: {sections}
    
    Make it engaging, informative, and well-structured with clear headings.
    """)
    
    model = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.8)
    parser = StrOutputParser()
    
    return blog_template | model | parser


def create_social_media_generator():
    """Create a chain for generating social media posts"""
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    social_template = ChatPromptTemplate.from_template("""
    Create a {platform} post about {topic}.
    
    Audience: {audience}
    Tone: {tone}
    Call to action: {cta}
    
    Make it platform-appropriate with proper hashtags and engaging content.
    Keep within character limits for {platform}.
    """)
    
    model = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.9)
    parser = StrOutputParser()
    
    return social_template | model | parser


def generate_email_content():
    """Generate different types of email content"""
    
    load_dotenv()
    
    email_chain = create_email_generator()
    
    # Different email scenarios
    email_requests = [
        {
            "email_type": "follow-up",
            "recipient": "potential client",
            "subject": "software consultation proposal",
            "tone": "professional and friendly",
            "key_points": "meeting availability, project timeline, pricing"
        },
        {
            "email_type": "thank you",
            "recipient": "team member",
            "subject": "project completion",
            "tone": "appreciative and warm",
            "key_points": "excellent work, deadline met, team collaboration"
        }
    ]
    
    try:
        print("=== Email Generation Examples ===")
        
        for i, request in enumerate(email_requests, 1):
            print(f"\nEmail {i} ({request['email_type']}):")
            email = email_chain.invoke(request)
            print(email[:200] + "..." if len(email) > 200 else email)
            
    except Exception as e:
        print(f"Error: {e}")


def generate_blog_content():
    """Generate blog post content for different topics"""
    
    load_dotenv()
    
    blog_chain = create_blog_generator()
    
    blog_request = {
        "post_length": "medium-length",
        "topic": "getting started with APIs",
        "target_audience": "beginner developers",
        "writing_style": "tutorial",
        "sections": "introduction, what are APIs, how they work, first API call, conclusion"
    }
    
    try:
        print("=== Blog Post Generation ===")
        
        blog_post = blog_chain.invoke(blog_request)
        print(f"Blog post preview:\n{blog_post[:300]}...")
        
    except Exception as e:
        print(f"Error: {e}")


def generate_social_media_content():
    """Generate social media posts for different platforms"""
    
    load_dotenv()
    
    social_chain = create_social_media_generator()
    
    # Different platform posts
    social_requests = [
        {
            "platform": "LinkedIn",
            "topic": "learning Python programming",
            "audience": "professionals",
            "tone": "motivational",
            "cta": "share your learning experience"
        },
        {
            "platform": "Twitter",
            "topic": "AI development trends",
            "audience": "developers",
            "tone": "informative",
            "cta": "join the discussion"
        }
    ]
    
    try:
        print("=== Social Media Generation ===")
        
        for request in social_requests:
            print(f"\n{request['platform']} post:")
            post = social_chain.invoke(request)
            print(post)
            
    except Exception as e:
        print(f"Error: {e}")


def batch_content_generation():
    """Generate multiple pieces of content efficiently"""
    
    load_dotenv()
    
    email_chain = create_email_generator()
    
    # Multiple email requests for batch processing
    batch_requests = [
        {
            "email_type": "introduction",
            "recipient": "new client",
            "subject": "welcome and next steps",
            "tone": "welcoming",
            "key_points": "project overview, timeline, contact information"
        },
        {
            "email_type": "reminder",
            "recipient": "team",
            "subject": "meeting tomorrow",
            "tone": "casual",
            "key_points": "meeting time, agenda, preparation needed"
        },
        {
            "email_type": "proposal",
            "recipient": "stakeholder",
            "subject": "new feature implementation",
            "tone": "professional",
            "key_points": "benefits, cost, timeline, approval needed"
        }
    ]
    
    try:
        print("=== Batch Content Generation ===")
        
        # Process multiple requests efficiently
        results = email_chain.batch(batch_requests)
        
        for i, result in enumerate(results, 1):
            print(f"\nBatch email {i}:")
            print(result[:150] + "..." if len(result) > 150 else result)
            
    except Exception as e:
        print(f"Error: {e}")


def custom_content_generator():
    """Create a flexible content generator for any format"""
    
    load_dotenv()
    
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    
    # Flexible template for any content type
    flexible_template = ChatPromptTemplate.from_template("""
    Create {content_type} content about {topic}.
    
    Format: {format_requirements}
    Audience: {audience}
    Style: {style}
    Length: {length}
    
    Additional requirements: {special_requirements}
    """)
    
    model = ChatOpenAI(model="gpt-3.5-turbo")
    parser = StrOutputParser()
    
    chain = flexible_template | model | parser
    
    # Custom content request
    custom_request = {
        "content_type": "product description",
        "topic": "productivity software for developers",
        "format_requirements": "bullet points with benefits",
        "audience": "software developers",
        "style": "professional but engaging",
        "length": "concise",
        "special_requirements": "include pricing call-to-action"
    }
    
    try:
        result = chain.invoke(custom_request)
        print("=== Custom Content Generation ===")
        print(result)
        
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Run content generation examples"""
    
    print("Content Generation System Demo")
    print("=" * 40)
    
    # Email generation
    generate_email_content()
    
    # Blog generation
    generate_blog_content()
    
    # Social media generation
    generate_social_media_content()
    
    # Batch processing
    batch_content_generation()
    
    # Custom content
    custom_content_generator()


if __name__ == "__main__":
    main()