from typing import List, Dict, Any

# A comprehensive mapping of skills to high-quality learning resources
# In a production app, this would be a database table
SKILL_RESOURCES = {
    "python": {
        "books": [{"title": "Python Crash Course", "author": "Eric Matthes", "url": "https://nostarch.com/pythoncrashcourse2e"}],
        "youtube": [{"name": "Programming with Mosh", "url": "https://youtu.be/_uQrJ0TkZlc"}]
    },
    "sql": {
        "books": [{"title": "SQL Queries for Mere Mortals", "author": "John Viescas", "url": "https://www.pearson.com/store/p/sql-queries-for-mere-mortals-a-hands-on-guide-to-data-manipulation-in-sql/P100001099153"}],
        "youtube": [{"name": "freeCodeCamp SQL Course", "url": "https://youtu.be/HXV3zeQKqGY"}]
    },
    "javascript": {
        "books": [{"title": "Eloquent JavaScript", "author": "Marijn Haverbeke", "url": "https://eloquentjavascript.net/"}],
        "youtube": [{"name": "Lama Dev - JS Tutorial", "url": "https://youtu.be/h33zx6FDEN0"}]
    },
    "react": {
        "books": [{"title": "The Road to React", "author": "Robin Wieruch", "url": "https://www.roadtoreact.com/"}],
        "youtube": [{"name": "Net Ninja - React Tutorial", "url": "https://youtu.be/j942wKiXFu8"}]
    },
    "machine learning": {
        "books": [{"title": "Hands-On Machine Learning", "author": "Aurélien Géron", "url": "https://www.oreilly.com/library/view/hands-on-machine-learning/9781492032632/"}],
        "youtube": [{"name": "StatQuest with Josh Starmer", "url": "https://www.youtube.com/c/joshstarmer"}]
    },
    "data structures": {
        "books": [{"title": "Grokking Algorithms", "author": "Adit Bhargava", "url": "https://www.manning.com/books/grokking-algorithms"}],
        "youtube": [{"name": "Abdul Bari - Algorithms", "url": "https://www.youtube.com/c/AbdulBari6"}]
    },
    "docker": {
        "books": [{"title": "Docker Deep Dive", "author": "Nigel Poulton", "url": "https://nigelpoulton.com/docker-deep-dive"}],
        "youtube": [{"name": "TechWorld with Nana - Docker", "url": "https://youtu.be/3c-iBn73dDE"}]
    },
    "aws": {
        "books": [{"title": "AWS Certified Solutions Architect Study Guide", "author": "Ben Piper", "url": "https://www.wiley.com/en-us/AWS+Certified+Solutions+Architect+Study+Guide-p-9781119713081"}],
        "youtube": [{"name": "AWS Cloud Practitioner Essentials", "url": "https://youtu.be/3hLmDS179YE"}]
    },
    "data visualization": {
        "books": [{"title": "Storytelling with Data", "author": "Cole Knaflic", "url": "https://www.storytellingwithdata.com/"}],
        "youtube": [{"name": "Data Visualization with Python", "url": "https://youtu.be/q7Bo_u8nZqc"}]
    },
    "statistics": {
        "books": [{"title": "Practical Statistics for Data Scientists", "author": "Peter Bruce", "url": "https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/"}],
        "youtube": [{"name": "Khan Academy - Statistics", "url": "https://www.youtube.com/user/khanacademy"}]
    },
    "java": {
        "books": [{"title": "Effective Java", "author": "Joshua Bloch", "url": "https://www.oreilly.com/library/view/effective-java/9780134686097/"}],
        "youtube": [{"name": "Java Tutorial for Beginners", "url": "https://youtu.be/eIrMbAQSU34"}]
    },
    "c++": {
        "books": [{"title": "The C++ Programming Language", "author": "Bjarne Stroustrup", "url": "https://www.stroustrup.com/4th.html"}],
        "youtube": [{"name": "C++ Tutorial for Beginners", "url": "https://youtu.be/vLnPwxZdW4Y"}]
    },
    "git": {
        "books": [{"title": "Pro Git", "author": "Scott Chacon", "url": "https://git-scm.com/book/en/v2"}],
        "youtube": [{"name": "Git & GitHub Crash Course", "url": "https://youtu.be/RGOj5yH7evk"}]
    },
    "algorithms": {
        "books": [{"title": "Introduction to Algorithms", "author": "CLRS", "url": "https://mitpress.mit.edu/9780262046305/introduction-to-algorithms/"}],
        "youtube": [{"name": "Algorithms & Data Structures", "url": "https://youtu.be/8hly31xKli0"}]
    },
    "pandas": {
        "books": [{"title": "Python for Data Analysis", "author": "Wes McKinney", "url": "https://wesmckinney.com/book/"}],
        "youtube": [{"name": "Pandas Tutorial", "url": "https://youtu.be/vmEHCJofslg"}]
    },
    "scikit-learn": {
        "books": [{"title": "Introduction to Machine Learning with Python", "author": "Andreas Müller", "url": "https://www.oreilly.com/library/view/introduction-to-machine/9781449369880/"}],
        "youtube": [{"name": "Scikit-Learn Tutorial", "url": "https://youtu.be/0Lt9w-RO8MC"}]
    },
    "tensorflow": {
        "books": [{"title": "Deep Learning with Python", "author": "François Chollet", "url": "https://www.manning.com/books/deep-learning-with-python-second-edition"}],
        "youtube": [{"name": "TensorFlow 2.0 Complete Course", "url": "https://youtu.be/tPYj3fFJGjk"}]
    },
    "kubernetes": {
        "books": [{"title": "Kubernetes Up & Running", "author": "Brendan Burns", "url": "https://www.oreilly.com/library/view/kubernetes-up-and/9781492046523/"}],
        "youtube": [{"name": "Kubernetes Tutorial for Beginners", "url": "https://youtu.be/VnvRBeJn9IE"}]
    },
    "html": {
        "books": [{"title": "HTML and CSS: Design and Build Websites", "author": "Jon Duckett", "url": "https://www.javascriptbook.com/html-and-css/"}],
        "youtube": [{"name": "HTML Full Course", "url": "https://youtu.be/pQN-pnXPaVg"}]
    },
    "css": {
        "books": [{"title": "CSS Secrets", "author": "Lea Verou", "url": "https://play.google.com/store/books/details?id=q-l_BwAAQBAJ"}],
        "youtube": [{"name": "CSS Tutorial for Beginners", "url": "https://youtu.be/1Rs2ND1ryYc"}]
    },
    "node.js": {
        "books": [{"title": "Node.js Design Patterns", "author": "Mario Casciaro", "url": "https://www.nodejsdesignpatterns.com/"}],
        "youtube": [{"name": "Node.js Tutorial for Beginners", "url": "https://youtu.be/fBNz5xF-Kx4"}]
    },
    "figma": {
        "books": [{"title": "Designing with Figma", "author": "Various", "url": "https://www.figma.com/resources/"}],
        "youtube": [{"name": "Figma Tutorial for Beginners", "url": "https://youtu.be/jk1T6baJz7A"}]
    }
}

def get_resources_for_skill(skill: str) -> List[Dict[str, str]]:
    """Returns a list of structured resource objects for a specific skill."""
    skill_lower = skill.lower()
    resources = []
    
    match_data = SKILL_RESOURCES.get(skill_lower, {})
    
    if "books" in match_data:
        for book in match_data["books"]:
            resources.append({
                "type": "book",
                "label": f"Book: {book['title']}",
                "url": book["url"]
            })
            
    if "youtube" in match_data:
        for vid in match_data["youtube"]:
            resources.append({
                "type": "video",
                "label": f"YouTube: {vid['name']}",
                "url": vid["url"]
            })
            
    # Default fallbacks if no specific mapping exists
    if not resources:
        resources = [
            {"type": "video", "label": f"Search '{skill}' on YouTube", "url": f"https://www.youtube.com/results?search_query={skill.replace(' ', '+')}"},
            {"type": "link", "label": f"{skill.title()} Documentation", "url": f"https://www.google.com/search?q={skill.replace(' ', '+')}+documentation"}
        ]
        
    return resources
