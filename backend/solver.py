import os
from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def generate_lesson(user_query):
    """
    Takes a user question and returns a structured lesson plan.
    Each step has narration (what to say) and content (what to write).
    """
    
    meta_prompt = f"""You are an AI tutor creating a Khan Academy-style lesson.

The student asked: "{user_query}"

CRITICAL RULES:
1. Break the explanation into 5-10 small steps
2. Each step should be ONE clear concept
3. Use ONLY plain text and simple LaTeX math (wrapped in $ symbols)
4. NO diagrams, tables, or complex formatting
5. Keep each writing segment SHORT (max 10 words) so it can be handwritten quickly

Output VALID JSON in this exact format:
{{
  "title": "Lesson title",
  "steps": [
    {{
      "narration": "What the voice will say (can be a full sentence)",
      "content": "What gets written on board (keep SHORT)"
    }}
  ]
}}

Example for "Solve 2x + 5 = 15":
{{
  "title": "Solving Linear Equations",
  "steps": [
    {{
      "narration": "Let's solve this equation step by step. We have 2x plus 5 equals 15.",
      "content": "2x + 5 = 15"
    }},
    {{
      "narration": "First, we'll subtract 5 from both sides to isolate the term with x.",
      "content": "2x = 10"
    }},
    {{
      "narration": "Now we divide both sides by 2 to solve for x.",
      "content": "x = 5"
    }},
    {{
      "narration": "Therefore, x equals 5 is our solution.",
      "content": "Solution: x = 5"
    }}
  ]
}}

Now generate the lesson."""

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a pedagogical expert who creates clear, step-by-step lessons."},
                {"role": "user", "content": meta_prompt}
            ],
            temperature=0.7,
            response_format={"type": "json_object"}
        )
        
        lesson_data = json.loads(response.choices[0].message.content)
        return lesson_data
        
    except Exception as e:
        print(f"Error generating lesson: {e}")
        return None


# Test it
if __name__ == "__main__":
    test_query = "Explain what photosynthesis is"
    result = generate_lesson(test_query)
    print(json.dumps(result, indent=2))