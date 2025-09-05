import os
import json

from openai import OpenAI
from typing import Dict, Any
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def generate_challenge_with_ai(difficulty: str) -> Dict[str, Any]:
    system_prompt = """You are an expert coding challenge creator.
    Your task is to generate a coding question with multiple choice answers.
    The question should be appropriate for the specified difficulty level. 
    
    For easy questions: Focus on basic syntax, simple operations, or common programming concepts. 
    For medium questions: Cover intermediate concepts like data structures, algorithms, or language features. 
    For hard questions: Include advanced topics, design patterns, optimization techniques, or complex algorithms.
    Return ONLY valid JSON in the following format:
    {
        "title": "The question title",
        "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
        "correct_answer_id": 0,
        "explanation": "Detailed explanation of why the correct answer is right"
    }
    """

    try:
        response = client.chat.completions.create(
            model="deepseek/deepseek-chat-v3.1:free",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Generate a {difficulty} difficulty coding challenge."}
            ],
            temperature=0.7
        )

        content = response.choices[0].message.content.strip()

        # Try direct JSON parsing
        try:
            challenge_data = json.loads(content)
        except json.JSONDecodeError:
            # Try to extract JSON substring from text response
            start = content.find("{")
            end = content.rfind("}")
            if start != -1 and end != -1:
                challenge_data = json.loads(content[start:end+1])
            else:
                raise

        # Validate required fields
        required_fields = ["title", "options", "correct_answer_id", "explanation"]
        for field in required_fields:
            if field not in challenge_data:
                raise ValueError(f"Missing required field: {field}")

        return challenge_data

    except Exception as e:
        print(f"AI generation failed, using fallback: {e}")
        return {
            "title": "Basic Python List Operation",
            "options": [
                "my_list.append(5)",
                "my_list.add(5)",
                "my_list.push(5)",
                "my_list.insert(5)",
            ],
            "correct_answer_id": 0,
            "explanation": "In Python, append() is the correct method to add an element to the end of a list."
        }
