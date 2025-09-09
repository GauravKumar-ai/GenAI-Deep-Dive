from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(override=True)

client = OpenAI(api_key = "sk-proj-DN58mgedo1w65vAwqhKQgyBKthXmVMwl0beHYrK0jil2s-6jnwT0T1M53H0ZccEl1g7S5CN7nxT3BlbkFJbfu6v6Pgh4rLh_ge4pJSAZ0HijGd8Rri41tSZNZJx9BI_mVeZGsURrFgt7WEb7McWoTfMhEUA")

response = client.responses.create(
    model = "gpt-4o",
    input = "Write a one sentence bedtime story about a unicorn."
)

print(response. output_text)