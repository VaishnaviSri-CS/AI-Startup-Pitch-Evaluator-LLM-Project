import ollama

def evaluate_startup(startup_name, industry, problem, solution):

    prompt = f"""
You are a startup investment analyst.

Evaluate this startup:

Startup Name: {startup_name}
Industry: {industry}

Problem:
{problem}

Solution:
{solution}

Give your response EXACTLY in the following format.

Market Opportunity: X/10

Innovation: X/10

Scalability: X/10

Revenue Potential: X/10

Competitive Advantage: X/10

Investment Readiness: X/10

Strengths:
- point 1
- point 2

Weaknesses:
- point 1
- point 2

Investor Questions:
1. question
2. question
3. question
4. question
5. question
"""
    
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]