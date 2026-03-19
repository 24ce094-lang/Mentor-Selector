import requests
from bs4 import BeautifulSoup

def scrape_ml():
    """Scrape Machine Learning info and provide roadmap."""
    url = "https://en.wikipedia.org/wiki/Machine_learning"
    introduction = ""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Get the first paragraph as introduction
        paragraphs = soup.find_all('p')
        for p in paragraphs:
            if len(p.text.strip()) > 100:
                introduction = p.text.strip()
                break
    except Exception as e:
        print(f"Error scraping Wikipedia for Machine Learning: {e}")
        introduction = "Machine learning (ML) is a field of inquiry devoted to understanding and building methods that 'learn', that is, methods that leverage data to improve performance on some set of tasks."

    return {
        "name": "Machine Learning",
        "description": "Learn to build systems that learn from data and improve over time without explicit programming.",
        "introduction": introduction,
        "current_trends": [
            "Transformers and Large Language Models (LLMs)",
            "Federated Learning for privacy-preserving AI",
            "AutoML and Low-code ML platforms",
            "Edge AI and On-device Intelligence"
        ],
        "future_scope": "Machine Learning will continue to be the backbone of automation, autonomous systems, and personalized technology across every industry from healthcare to finance.",
        "job_roles": [
            "Machine Learning Engineer",
            "Data Scientist",
            "ML Research Scientist",
            "AI/ML Architect"
        ],
        "prerequisites": [
            "Python Programming",
            "Linear Algebra and Calculus",
            "Probability and Statistics",
            "Basic Algorithm Knowledge"
        ],
        "roadmap": [
            {
                "title": "Python & Libraries",
                "description": "Master Python and essential libraries like NumPy, Pandas, and Matplotlib.",
                "resources": [
                    { "name": "Kaggle Python Course", "platform": "Kaggle", "link": "https://www.kaggle.com/learn/python" },
                    { "name": "Pandas Documentation", "platform": "Official", "link": "https://pandas.pydata.org/docs/" }
                ]
            },
            {
                "title": "Mathematics for ML",
                "description": "Understand the core mathematical concepts behind ML algorithms.",
                "resources": [
                    { "name": "3Blue1Brown Linear Algebra", "platform": "YouTube", "link": "https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab" },
                    { "name": "Khan Academy Statistics", "platform": "Khan Academy", "link": "https://www.khanacademy.org/math/statistics-probability" }
                ]
            },
            {
                "title": "Supervised Learning",
                "description": "Learn Regression, Classification, and Support Vector Machines.",
                "resources": [
                    { "name": "Andrew Ng's ML Specialization", "platform": "Coursera", "link": "https://www.coursera.org/specializations/machine-learning-introduction" },
                    { "name": "Scikit-Learn Tutorials", "platform": "Official", "link": "https://scikit-learn.org/stable/tutorial/index.html" }
                ]
            },
            {
                "title": "Unsupervised Learning",
                "description": "Understand Clustering, Dimensionality Reduction, and Association Rules.",
                "resources": [
                    { "name": "StatQuest ML Series", "platform": "YouTube", "link": "https://www.youtube.com/c/joshstarmer" },
                    { "name": "ML Mastery Clustering", "platform": "ML Mastery", "link": "https://machinelearningmastery.com/clustering-algorithms-with-python/" }
                ]
            },
            {
                "title": "Deep Learning",
                "description": "Dive into Neural Networks, CNNs, and RNNs using TensorFlow or PyTorch.",
                "resources": [
                    { "name": "DeepLearning.AI Specialization", "platform": "Coursera", "link": "https://www.coursera.org/specializations/deep-learning" },
                    { "name": "Fast.ai Course", "platform": "Fast.ai", "link": "https://course.fast.ai/" }
                ]
            },
            {
                "title": "MLOps & Deployment",
                "description": "Learn to deploy and monitor models in production environments.",
                "resources": [
                    { "name": "Made With ML", "platform": "Official", "link": "https://madewithml.com/" },
                    { "name": "MLOps Zoomcamp", "platform": "GitHub", "link": "https://github.com/DataTalksClub/mlops-zoomcamp" }
                ]
            }
        ]
    }
