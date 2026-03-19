import requests
from bs4 import BeautifulSoup

def scrape_cloud_computing():
    """Scrape Cloud Computing info and provide roadmap."""
    url = "https://en.wikipedia.org/wiki/Cloud_computing"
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
        print(f"Error scraping Wikipedia for Cloud Computing: {e}")
        introduction = "Cloud computing is the on-demand availability of computer system resources, especially data storage and computing power, without direct active management by the user."

    return {
        "name": "Cloud Computing",
        "description": "Master the deployment of services over the internet, including storage, databases, and networking.",
        "introduction": introduction,
        "current_trends": [
            "Serverless Computing (FaaS)",
            "Hybrid and Multi-cloud strategies",
            "Cloud Native and Microservices",
            "Sustainable and Green Cloud Computing"
        ],
        "future_scope": "As businesses shift entirely to digital, cloud computing remains the foundational layer for all modern software architecture and scalability.",
        "job_roles": [
            "Cloud Architect",
            "DevOps Engineer",
            "Cloud Security Specialist",
            "Cloud Solutions Architect"
        ],
        "prerequisites": [
            "Basic Networking Concepts",
            "Linux Operating System",
            "Virtualization Basics",
            "General Programming Knowledge"
        ],
        "roadmap": [
            {
                "title": "Networking & Linux",
                "description": "Understand IP addressing, DNS, and master the Linux command line.",
                "resources": [
                    { "name": "Linux Journey", "platform": "Web", "link": "https://linuxjourney.com/" },
                    { "name": "Professor Messer Network+", "platform": "YouTube", "link": "https://www.professormesser.com/network-plus/n10-008/n10-008-video-index/" }
                ]
            },
            {
                "title": "Virtualization & Containers",
                "description": "Learn about Hypervisors, Virtual Machines, and Docker containers.",
                "resources": [
                    { "name": "Docker Curriculum", "platform": "Web", "link": "https://docker-curriculum.com/" },
                    { "name": "Virtualization Guide", "platform": "VMware", "link": "https://www.vmware.com/topics/glossary/content/virtualization.html" }
                ]
            },
            {
                "title": "Cloud Providers (AWS/Azure/GCP)",
                "description": "Get certified in one of the major cloud platforms.",
                "resources": [
                    { "name": "AWS Cloud Practitioner", "platform": "AWS", "link": "https://aws.amazon.com/training/digital/aws-cloud-practitioner-essentials/" },
                    { "name": "Azure Fundamentals", "platform": "Microsoft", "link": "https://learn.microsoft.com/en-us/training/paths/az-900-describe-cloud-concepts/" }
                ]
            },
            {
                "title": "Infrastructure as Code (IaC)",
                "description": "Learn to manage cloud infrastructure using tools like Terraform or CloudFormation.",
                "resources": [
                    { "name": "Terraform Learning", "platform": "HashiCorp", "link": "https://learn.hashicorp.com/terraform" },
                    { "name": "IaC Best Practices", "platform": "RedHat", "link": "https://www.redhat.com/en/topics/automation/what-is-infrastructure-as-code-iac" }
                ]
            },
            {
                "title": "Container Orchestration",
                "description": "Master Kubernetes for managing containerized applications at scale.",
                "resources": [
                    { "name": "Kubernetes for Beginners", "platform": "Udemy", "link": "https://www.udemy.com/course/learn-kubernetes/" },
                    { "name": "K8s Official Docs", "platform": "Official", "link": "https://kubernetes.io/docs/home/" }
                ]
            },
            {
                "title": "Cloud Security & Serverless",
                "description": "Implement security best practices and understand serverless architectures.",
                "resources": [
                    { "name": "AWS Security Fundamentals", "platform": "AWS", "link": "https://aws.amazon.com/training/digital/aws-security-fundamentals/" },
                    { "name": "Serverless Guide", "platform": "Serverless.com", "link": "https://www.serverless.com/learn" }
                ]
            }
        ]
    }
