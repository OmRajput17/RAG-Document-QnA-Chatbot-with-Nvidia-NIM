import os
from dotenv import load_dotenv

load_dotenv()

from langchain_nvidia_ai_endpoints import ChatNVIDIA

NVIDIA_API_KEY = os.getenv("NVIDIA_API")

client = ChatNVIDIA(
  model="meta/llama-3.3-70b-instruct",
  api_key=NVIDIA_API_KEY, 
  temperature=0.9,
  top_p=0.7,
  max_tokens=1024,
  stream = True
)

for chunk in client.stream([{"role":"user","content":"Provide me an Article on Machine Learning."}]): 
  print(chunk.content, end="")