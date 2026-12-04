import os
from dotenv import load_dotenv

load_dotenv()

project_name = os.getenv("PROJECT_NAME")
api_limit = int(os.getenv("API_LIMIT"))
api_timeout = int(os.getenv("API_TIMEOUT"))

print(f"Project Name: {project_name}")
print(f"API Limit: {api_limit}")
print(f"API Timeout: {api_timeout}")
