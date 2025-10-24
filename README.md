# Complexity-Analyzer-Big-O-and-Recurrence-Relation-Evaluation

3.1 Objective:
This project consists of developing a tool that analyzes algorithms’ time complexity by creating microservices
for big-O notation determination, recurrence relation analysis, and result presentation, each running in its
own Docker container. The system will accept source code files, analyze the time complexity and recurrence
relations, and output the corresponding big-O notation(s), providing a detailed explanation of the analysis.
Docker will be used to containerize each service, allowing insight into automated performance analysis tools
for algorithmic complexity in a scalable, microservice-based architecture.

3.2 Functional Requirements:
1. All microservice Docker containers must communicate using network sockets and TCP.
2. Each microservice must run in its own Docker container and communicate with other containers via
defined API endpoints.
3. The system must accept algorithm descriptions in the form of code snippets to analyze their time
complexity.
4. The time complexity analysis microservice must correctly identify and model recurrence relations from
the provided source code and compute the corresponding big-O notation.

5. The recurrence relation analysis service must support standard recurrence forms, including divide-and-
conquer recurrences like T(n)=aT(n/b)+f(n).

6. The result presentation microservice must output the computed time complexity (big-O notation)
along with an explanation of the analysis, including step-by-step recurrence expansion or reasoning.

3.3 Non-Functional Requirements:
1. The entire project should be deployable on any operating system with Docker installed, using at least
three Docker containers, ensuring platform independence.

2. The results must be presented in a clear and structured format, with big-O notation displayed promi-
nently, followed by detailed explanations and recurrence breakdowns to ensure readability and under-
standing.

3. Error messages should be clear and concise, helping users identify and correct any issues.
4. Input code files should range from 50 to 500 lines and should complete the commenting process within
five seconds.
5. The deployment of the Algorithm Complexity Analyzer microservice containers must be automated
using Infrastructure as Code (IaC) such as Ansible, Terraform, Compose, Swarm, etc. to ensure
consistent, reproducible container orchestration,

CONTINUED
