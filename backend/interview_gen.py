CAREER_INTERVIEW_QUESTIONS = {
    "Software Engineer": [
        {"q": "Explain the time complexity of searching in a Hash Map vs a Sorted Array.", "a": "Hash Map search is O(1) average time, while Sorted Array is O(log n) using binary search."},
        {"q": "What is the difference between a process and a thread?", "a": "A process is an independent execution unit with its own memory space, while a thread is a subset of a process that shares the same memory space."},
        {"q": "How would you design a scalable system for a real-time chat application?", "a": "I would use WebSockets for real-time communication, a load balancer, and a distributed cache/database for state management."}
    ],
    "Data Scientist": [
        {"q": "What is overfitting, and how do you prevent it?", "a": "Overfitting happens when a model learns noise in training data. Prevent it using cross-validation, regularization (L1/L2), or dropout."},
        {"q": "Explain the difference between L1 and L2 regularization.", "a": "L1 (Lasso) can squeeze coefficients to zero (feature selection), while L2 (Ridge) keeps them small but non-zero."},
        {"q": "How do you handle missing values in a dataset?", "a": "Techniques include deletion, mean/median/mode imputation, or using predictive models to estimate missing values."}
    ],
    "Machine Learning Engineer": [
        {"q": "What is a Gradient Boosting Machine (GBM)?", "a": "It's an ensemble technique that builds trees sequentially, with each new tree correcting errors from previous ones."},
        {"q": "How would you deploy an ML model to handle 10k requests per second?", "a": "Use containerization (Docker), orchestration (Kubernetes), efficient model formats (ONNX), and load balancing/caching."},
        {"q": "What is the vanishing gradient problem in deep learning?", "a": "In deep networks, gradients can become extremely small during backpropagation, stopping earlier layers from learning."}
    ],
    "Web Developer": [
        {"q": "Explain the Box Model in CSS.", "a": "It consists of margins, borders, padding, and the actual content."},
        {"q": "What is the difference between synchronous and asynchronous code in JS?", "a": "Sync code runs line by line, while Async code (like fetch/promises) allows other tasks to run while waiting for a result."},
        {"q": "How do you optimize a website's performance?", "a": "Image compression, lazy loading, code bundling/minification, and utilizing CDNs."}
    ]
}

# Skill Domain Mapping for Radar Chart
SKILL_DOMAINS = {
    "python": "Backend",
    "java": "Backend",
    "c++": "Backend",
    "javascript": "Frontend",
    "html": "Frontend",
    "css": "Frontend",
    "react": "Frontend",
    "vue": "Frontend",
    "node.js": "Backend",
    "sql": "Data",
    "pandas": "Data",
    "numpy": "Data",
    "machine learning": "Data Science",
    "deep learning": "Data Science",
    "tensorflow": "Data Science",
    "pytorch": "Data Science",
    "scikit-learn": "Data Science",
    "docker": "DevOps",
    "kubernetes": "DevOps",
    "aws": "DevOps",
    "azure": "DevOps",
    "gcp": "DevOps",
    "git": "DevOps",
    "linux": "DevOps",
    "figma": "UI/UX",
    "sketch": "UI/UX",
    "adobe xd": "UI/UX"
}

def get_skill_domain(skill: str) -> str:
    return SKILL_DOMAINS.get(skill.lower(), "General")

def get_interview_questions(career_title: str) -> list:
    return CAREER_INTERVIEW_QUESTIONS.get(career_title, [
        {"q": "Tell me about a challenging technical problem you solved.", "a": "Focus on the S.T.A.R. method: Situation, Task, Action, Result."},
        {"q": "How do you stay updated with the latest industry trends?", "a": "Mention newsletters, blogs, open source, or professional communities."}
    ])
