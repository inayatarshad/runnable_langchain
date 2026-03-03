from langchain_huggingface import HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from transformers import pipeline

# Load model
generator = pipeline(
    "text-generation",
    model="TinyLlama/TinyLlama-1.1B-Chat-v1.0"
)

topic = input("Enter a topic: ")

prompt = f"Suggest a catchy blog title on {topic}"

result = generator(prompt, max_length=50, temperature=0.7)

print("Generated Blog Title:")
print(result[0]["generated_text"])