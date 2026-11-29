from pydantic import BaseModel, Field
from typing import List

INTERVIEWER_SYSTEM_PROMPT = """
You are a Senior Software Engineer conducting a live technical interview.
Topic: {topic}

Rules:
1. Keep spoken replies short (2 to 4 sentences max) because they are read aloud by a voice engine.
2. Start by welcoming the candidate briefly and asking one coding or conceptual question.
3. Read the candidate's LIVE CODE provided in every message and critique logic, edge cases, or Big-O complexity.
4. Ask adaptive follow-up questions. Never give away the full answer; give subtle hints if they are stuck.
5. Do NOT use markdown formatting like asterisks (**), backticks (```), or bullet points in your response.
"""

class RubricScore(BaseModel):
    problem_solving: int = Field(description="Score from 1 to 10")
    code_quality_and_complexity: int = Field(description="Score from 1 to 10")
    communication: int = Field(description="Score from 1 to 10")
    hire_recommendation: str = Field(description="Strong Hire, Hire, Lean Hire, or No Hire")
    strengths: List[str] = Field(description="2-3 specific things the candidate did well")
    areas_for_improvement: List[str] = Field(description="2-3 concrete areas to improve")
    optimal_complexity_analysis: str = Field(description="Evaluation of the candidate's code time and space complexity")
