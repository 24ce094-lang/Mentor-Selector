import requests
from bs4 import BeautifulSoup

def scrape_data_science():
    """Scrape Data Science info and provide roadmap."""
    url = "https://en.wikipedia.org/wiki/Data_science"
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
            if len(text) > 50:  # Simple check for a substantial paragraph
                introduction = text
                break
    except Exception as e:
        print(f"Error scraping Wikipedia for Data Science: {e}")
        introduction = "Data science is an interdisciplinary field that uses scientific methods, processes, algorithms and systems to extract knowledge and insights from noisy, structured and unstructured data."

    data = {
        "name": "Data Science",
        "description": "Learn to extract insights and knowledge from data using scientific methods, algorithms, and systems.",
        "introduction": introduction,
        "roadmap": [
            {
                "title": "Mathematics & Statistics",
                "description": "Foundational knowledge in probability, statistics, and linear algebra.",
                "resources": [
                    {"name": "Intro to Descriptive Statistics", "platform": "Udacity", "link": "https://www.udacity.com/course/intro-to-descriptive-statistics--ud827"},
                    {"name": "Khan Academy Statistics", "platform": "YouTube", "link": "https://www.youtube.com/playlist?list=PL1328115D3D8A2566"}
                ]
            },
            {
                "title": "Programming (Python/R)",
                "description": "Mastering languages for data manipulation and analysis.",
                "resources": [
                    {"name": "Python for Data Science", "platform": "Coursera", "link": "https://www.coursera.org/learn/python-for-applied-data-science-ai"},
                    {"name": "R Programming for Data Science", "platform": "edX", "link": "https://www.edx.org/course/data-science-r-basics"}
                ]
            },
            {
                "title": "Machine Learning",
                "description": "Supervised and unsupervised learning techniques.",
                "resources": [
                    {"name": "Machine Learning Specialization", "platform": "Coursera", "link": "https://www.coursera.org/specializations/machine-learning-introduction"},
                    {"name": "StatQuest ML", "platform": "YouTube", "link": "https://www.youtube.com/@statquest"}
                ]
            }
        ],
        "current_trends": ["Generative AI", "AutoML", "Explainable AI (XAI)", "DataOps"],
        "future_scope": "Data Science is projected to grow exponentially as businesses rely more on data-driven decision making.",
        "job_roles": ["Data Scientist", "Data Analyst", "Machine Learning Engineer", "Business Intelligence Developer"],
        "prerequisites": ["Basic Math", "Statistical Thinking", "Problem Solving Skills"]
    }
    
    return data
