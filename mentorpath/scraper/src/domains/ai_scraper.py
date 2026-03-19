import requests
from bs4 import BeautifulSoup

def scrape_ai():
    """Scrape Artificial Intelligence info and provide roadmap."""
    url = "https://en.wikipedia.org/wiki/Artificial_intelligence"
    introduction = ""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Extract first valid paragraph for introduction
        for p in soup.find_all('p'):
            text = p.get_text().strip()
            if len(text) > 50:
                introduction = text
                break
    except Exception as e:
        print(f"Error scraping Wikipedia for AI: {e}")
        introduction = "Artificial intelligence (AI) is intelligence demonstrated by machines, as opposed to the natural intelligence displayed by animals including humans."

    data = {
        "name": "Artificial Intelligence",
        "description": "Study of creating intelligent agents that can reason, learn, and act autonomously.",
        "introduction": introduction,
        "roadmap": [
            {
                "title": "Introduction to AI",
                "description": "Understanding the history, types, and foundations of AI.",
                "resources": [
                    {"name": "AI for Everyone", "platform": "Coursera", "link": "https://www.coursera.org/learn/ai-for-everyone"},
                    {"name": "Intro to AI", "platform": "YouTube", "link": "https://www.youtube.com/watch?v=ad79nYk2kEg"}
                ]
            },
            {
                "title": "Neural Networks & Deep Learning",
                "description": "Learning about artificial neural networks and deep thinking architectures.",
                "resources": [
                    {"name": "Deep Learning Specialization", "platform": "Coursera", "link": "https://www.coursera.org/specializations/deep-learning"},
                    {"name": "PyTorch for Deep Learning", "platform": "freeCodeCamp", "link": "https://www.youtube.com/watch?v=GIsg-ZUyG5c"}
                ]
            },
            {
                "title": "Natural Language Processing (NLP)",
                "description": "Techniques for processing and generating human language.",
                "resources": [
                    {"name": "NLP with Transformers", "platform": "Hugging Face", "link": "https://huggingface.co/learn/nlp-course"},
                    {"name": "Stanford CS224N", "platform": "YouTube", "link": "https://www.youtube.com/playlist?list=PLoROMvodv4rOhcuKWdtWmsJuzTKPpx66M"}
                ]
            }
        ],
        "current_trends": ["Large Language Models (LLMs)", "Multimodal AI", "AI Ethics", "AI in Robotics"],
        "future_scope": "AI will revolutionize every industry from healthcare to finance through automation and predictive analytics.",
        "job_roles": ["AI Engineer", "NLP Scientist", "Computer Vision Engineer", "AI Ethicist"],
        "prerequisites": ["Python Programming", "Linear Algebra", "Calculus"]
    }
    
    return data
