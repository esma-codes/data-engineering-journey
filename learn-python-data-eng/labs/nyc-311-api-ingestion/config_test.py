import os

try:
    api_limit = int(os.getenv("API_LIMIT", "10000"))

    if api_limit <= 0:
        raise ValueError("API_LIMIT must be positive.")

except ValueError as e:
    print(f"Configuration error: {e}")
    raise

print(f"API Limit: {api_limit}")
