import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # AWS Bedrock Configuration
    MODEL_NAME = os.getenv("MODEL_NAME", "anthropic.claude-3-5-sonnet-20241022-v2:0")
    AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
    AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
    AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")

    # GitHub Configuration
    GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
    GITHUB_REPO = os.getenv("GITHUB_REPO")

    # MCP Server Configuration
    MCP_SERVER_URL = os.getenv("MCP_SERVER_URL")

settings = Settings()