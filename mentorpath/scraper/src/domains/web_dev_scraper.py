import requests
from bs4 import BeautifulSoup

def scrape_web_dev():
    """Scrape Web Development info and provide roadmap."""
    url = "https://en.wikipedia.org/wiki/Web_development"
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
        print(f"Error scraping Wikipedia for Web Development: {e}")
        introduction = "Web development is the work involved in developing a Web site for the Internet or an intranet."

    data = {
        "name": "Web Development",
        "description": "Process of building and maintaining websites and web applications.",
        "introduction": introduction,
        "roadmap": [
            {
                "title": "Frontend Essentials",
                "description": "Mastering HTML, CSS, and JavaScript for user interfaces.",
                "resources": [
                    {"name": "HTML & CSS Full Course", "platform": "YouTube", "link": "https://www.youtube.com/watch?v=mJgBOIoGihA"},
                    {"name": "Modern JavaScript", "platform": "Coursera", "link": "https://www.coursera.org/learn/javascript-basics"}
                ]
            },
            {
                "title": "Frontend Frameworks (React/Vue/Angular)",
                "description": "Learning modern libraries for building dynamic UIs.",
                "resources": [
                    {"name": "React Professional", "platform": "freeCodeCamp", "link": "https://www.youtube.com/watch?v=bMknfKXIFA8"},
                    {"name": "Vue.js Guide", "platform": "Vue.org", "link": "https://vuejs.org/guide/introduction.html"}
                ]
            },
            {
                "title": "Backend Development",
                "description": "Building APIs and managing databases with Node.js, Python, or Go.",
                "resources": [
                    {"name": "Node.js & Express Course", "platform": "YouTube", "link": "https://www.youtube.com/watch?v=Oe421EPjeBE"},
                    {"name": "MongoDB University", "platform": "MongoDB", "link": "https://university.mongodb.com/"}
                ]
            }
        ],
        "current_trends": ["Serverless Architecture", "WebAssembly", "Progressive Web Apps (PWA)", "Tailwind CSS"],
        "future_scope": "Web Development is shifting towards low-code/no-code platforms and AI-driven UI generation.",
        "job_roles": ["Frontend Developer", "Backend Developer", "Full Stack Developer", "UX Engineer"],
        "prerequisites": ["Logical Thinking", "Basic Computer Literacy", "Creativity"]
    }
    
    return data
