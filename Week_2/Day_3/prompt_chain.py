import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from time import sleep



load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
JD="""
Do you want to solve real customer problems through innovative technology? Do you enjoy working on scalable services in a collaborative team environment? Do you want to see your code directly impact millions of customers worldwide?

At Amazon, we hire the best minds in technology to innovate and build on behalf of our customers. Customer obsession is part of our company DNA, which has made us one of the world's most beloved brands.

Our Software Development Engineers (SDEs) use modern technology to solve complex problems while seeing their work's impact first-hand. The challenges SDEs solve at Amazon are meaningful and influence millions of customers, sellers, and products globally. We seek individuals passionate about creating new products, features, and services while managing ambiguity in an environment where development cycles are measured in weeks, not years.

At Amazon, we believe in ownership at every level. As an SDE-I, you'll own the entire lifecycle of your code - from design through deployment and ongoing operations. This ownership mindset, combined with our commitment to operational excellence, ensures we deliver the highest quality solutions for our customers.

We're looking for curious minds who think big and want to define tomorrow's technology. At Amazon, you'll grow into the high-impact engineer you know you can be, supported by a culture of learning and mentorship. Every day brings exciting new challenges and opportunities for personal growth.
Key job responsibilities
• Collaborate and communicate effectively with experienced cross-disciplinary Amazonians to design, build, and operate innovative products and services that delight our customers, while participating in technical discussions to drive solutions forward.
• Design and develop scalable solutions using cloud-native architectures and microservices in a large distributed computing environment.
• Participate in code reviews and contribute to technical documentation.
• Build and maintain resilient distributed systems that are scalable, fault-tolerant, and cost-effective.
• Leverage and contribute to the development of GenAI and AI-powered tools to enhance development productivity while staying current with emerging technologies.
• Write clean, maintainable code following best practices and design patterns.
• Work in an agile environment practicing CI/CD principles while participating in operational responsibilities including on-call duties.
• Demonstrate operational excellence through monitoring, troubleshooting, and resolving production issues.
Basic Qualifications
- Experience with at least one general-purpose programming language such as Java, Python, C++, C#, Go, Rust, or TypeScript
- Experience with data structure implementation, basic algorithm development, and/or object-oriented design principles
- Currently has, or is in the process of obtaining a bachelor’s degree in Computer Science, Computer Engineering, Data Science, Information Systems, or related STEM fields
- Must be 18 years of age of older
Preferred Qualifications
- Experience from previous technical internship(s) or demonstrated project experience
- Experience with one or more of the following: AI tools for development productivity, Cloud platforms (preferably AWS), Database systems (SQL and NoSQL), Contributing to open-source projects, Version control systems, Debugging and troubleshooting complex systems
- Demonstrated ability to learn and adapt to new technologies quickly
- Basic understanding of software development lifecycle (SDLC)
- Strong problem-solving and analytical skills
- Excellent written and verbal communication skills
"""
RESUME="""
PARI RAJ
Phone: +91 9470266404 | Email: pariraj18092006@gmail.com
GitHub: github.com/pariraj18 | LinkedIn: https://www.linkedin.com/in/pari-raj-996854324

PROFESSIONAL SUMMARY
Aspiring Software Development Engineer with strong foundation in Java, Python, JavaScript, React.js, Data Structures & Algorithms, and OOPS. Solved 200+ LeetCode problems. Experienced in building responsive web applications using REST APIs and version control with Git/GitHub. AWS Cloud Foundations certified. Seeking SDE Intern role to build scalable software solutions.
EDUCATION
B.Tech in CSE (AI & ML) | GL Bajaj Institute of Technology and Management
(2024-2028)
CGPA: 8.74/10
TECHNICAL SKILLS
Programming Languages: Java, Python, JavaScript
Web Development: React.js, Vite, HTML5, CSS3, REST APIs, Responsive Design
Databases: MySQL
Tools & Platforms: Git, GitHub, VS Code, AWS Cloud Foundations
Core: Data Structures & Algorithms, OOPS, Operating Systems, Problem Solving
PROJECTS
News App | React.js, Vite, NewsAPI, REST APIs
-Developed a responsive news application fetching live data from NewsAPI with category-wise browsing and infinite scrolling.
-Implemented reusable components, loading spinner, and secure API key management using environment variables.
-Improved user engagement with fast load times and mobile-first design.
TextUtils App | React.js, Vite, JavaScript
-Built a text utility tool with features: uppercase/lowercase conversion, remove extra spaces, copy to clipboard, word/character count.
-Added dark/light mode toggle and reading time estimation using React Hooks.

ACHIEVEMENTS
Solved 200+ Data Structure & Algorithm's problems on LeetCode.
Advanced to Round 2 - Myntra WeForShe Hackathon.
Advanced to Round 2 - Flipkart Grid 8.0 (Software Development Track).

CERTIFICATIONS
AWS Cloud Foundations | 2026 | Score: 90%
30-Day AI Masterclass with Live Projects | 2025
"""
def ask_llm(system_prompt,user_prompt):
    sys_msg={
        "role":"system",
        "content":system_prompt
    }
    user_msg={
        "role":"user",
        "content":user_prompt
    }


    messages=[sys_msg, user_msg]
    response=client.chat.completions.create(model=model, messages=messages)
    answer=response.choices[0].message.content
    return answer


def step1_res_extract(RESUME):
    print("STEP 1")
    system_prompt="""
    You are a professional HR assistant. Extract the skills from the candidates resume provided.
    Only return the skills no other information. Do not invent any skillsby yourself.
    Output Format:
    Skills should be separated by commas. Just return comma separated skills do not return any other filler information
    """
    user_prompt=f"""
    Extract the skills from this resume
    {RESUME}
    """
    return ask_llm(system_prompt, user_prompt)

def step2_JD_extract(JD):
    print("step2")
    system_prompt="""
    You are a professional HR assistant. Extract the skills from the Job description  provided.
    Only return the skills no other information. Do not invent any skills by yourself.
    Output Format:
    Skills should be separated by commas. Just return comma separated skills do not return any other filler information
    """
    user_prompt=f"""
    Extract the skills from this JD
    {JD}
    """
    return ask_llm(system_prompt, user_prompt)

def step3_match(candidate,jd):
    print("step3")
    system_prompt="""
    You are a professional HR assistant. compare the skills of candidate and the skills required in the JD and produce a final score between
    1 and 100. also produce a short verdict whther the candidate is a good fit for the role.
    """
    user_prompt=f"""
    Compare and matc h the skills
    JD:
    {jd}
    Candidate:
    {candidate}
    """
    return ask_llm(system_prompt, user_prompt)

candidate=step1_res_extract(RESUME)
print(candidate)
sleep(2)
jd=step2_JD_extract(JD)
print(jd)
sleep(2)
score=step3_match(candidate,jd)
print(score)