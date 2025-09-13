from dotenv import load_dotenv
import os

load_dotenv()

print("AGENT_ID:", os.getenv("AGENT_ID"))
print("API_KEY:", os.getenv("API_KEY"))

#Before running the full assistant, 
#test environment variables by creating a small test script