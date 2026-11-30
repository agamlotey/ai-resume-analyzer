from pathlib import Path

import make_samples

make_samples.OUT = Path(__file__).resolve().parent.parent / "samples" / "team"

RESUMES = {
    "resume_devansh_sharma": """Devansh Sharma
devansh.sharma@example.com | github.com/devansh-sample | linkedin.com/in/devansh-sample

Summary
B.E. Computer Engineering student interested in cloud computing and backend systems. Deployed 3 projects on AWS and automated their setup with infrastructure as code.

Education
Bachelor of Engineering in Computer Engineering, Thapar Institute of Engineering and Technology, 2024 - 2028, CGPA 8.6

Experience
Cloud Intern, NimbusSoft Solutions, June 2025 - July 2025
- Wrote CloudFormation templates that created EC2, S3 and DynamoDB resources in under 10 minutes.
- Set up CloudWatch alarms and an Auto Scaling group that cut idle server cost by 30%.
- Wrote Bash scripts on Linux to automate backups to Amazon S3.

Projects
Cloud-Based AI Resume Analyzer: Flask REST API on EC2 Auto Scaling behind a load balancer, with S3, DynamoDB, Cognito and Lambda; built the whole stack with CloudFormation.
Serverless URL Shortener: AWS Lambda and API Gateway with DynamoDB; handles 1,000 requests per minute in tests.
CI/CD Pipeline: GitHub Actions that run tests and build Docker images on every push.

Skills
Python, Java, SQL, AWS, EC2, S3, Lambda, DynamoDB, CloudFormation, Terraform, CloudWatch, Docker, Kubernetes, Linux, Bash, Git, GitHub Actions, Flask, REST API, NoSQL, Teamwork, Problem Solving

Achievements
AWS Academy Cloud Foundations badge. Finalist, college cloud hackathon 2025 with a team of 4.
""",
    "resume_furmaan_kaur": """Furmaan Kaur
furmaan.kaur@example.com | github.com/furmaan-sample | linkedin.com/in/furmaan-sample

Summary
B.E. Computer Engineering student who enjoys turning data into clear decisions. Built 4 dashboards and analysis reports used by student societies.

Education
Bachelor of Engineering in Computer Engineering, Thapar Institute of Engineering and Technology, 2024 - 2028, CGPA 8.8

Experience
Data Analyst Intern, InsightGrid Analytics, May 2025 - July 2025
- Cleaned and analysed 500,000 rows of sales data with Python, Pandas and SQL.
- Built Power BI and Tableau dashboards that the sales team used for weekly reviews.
- Found a pricing pattern that raised repeat orders by 12%.

Projects
Student Placement Analysis: statistics and data visualization in Python (Matplotlib, Seaborn) on 5 years of placement data.
Cloud-Based AI Resume Analyzer: designed the skill dictionary and tested the match scoring on sample resumes.
Expense Tracker: Excel model with pivot tables and charts for a college fest budget of 2 lakh rupees.

Skills
Python, SQL, Excel, Power BI, Tableau, Pandas, NumPy, Matplotlib, Seaborn, Statistics, Data Visualization, Data Analysis, MySQL, Git, Communication

Achievements
Led the data team of the college fest with 6 members. Top 10 in an inter-college data analytics challenge 2025.
""",
    "resume_bharat": """Bharat
bharat@example.com | github.com/bharat-sample | linkedin.com/in/bharat-sample

Summary
B.E. Computer Engineering student who builds full stack web apps. Shipped 3 web projects with React frontends and Node.js backends.

Education
Bachelor of Engineering in Computer Engineering, Thapar Institute of Engineering and Technology, 2024 - 2028, CGPA 8.4

Experience
Web Development Intern, BrightLeaf Technologies, June 2025 - August 2025
- Built React and TypeScript pages for an admin dashboard used by 40 staff.
- Wrote Node.js and Express REST APIs backed by MongoDB and PostgreSQL.
- Reduced page load time by 35% with code splitting and caching.

Projects
Campus Marketplace: MERN app (MongoDB, Express, React, Node.js) with JWT login and image uploads; 200+ student users.
Cloud-Based AI Resume Analyzer: built the single-page frontend with HTML, CSS and JavaScript.
Chat App: real-time messaging with Socket.io and Redis, deployed with Docker.

Skills
JavaScript, TypeScript, React, Node.js, Express, HTML, CSS, Tailwind CSS, MongoDB, PostgreSQL, Redis, REST API, Unit Testing (Jest), Docker, AWS, Git, GitHub, Jira, Agile, Communication, Problem Solving

Achievements
Winner, college web development hackathon 2025. Maintains the website of the coding society.
""",
}

if __name__ == "__main__":
    make_samples.OUT.mkdir(parents=True, exist_ok=True)
    for name, text in RESUMES.items():
        print(make_samples.write_docx(name, text))
        print(make_samples.write_pdf(name, text))
