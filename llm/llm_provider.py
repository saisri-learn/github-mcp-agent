from langchain_aws import ChatBedrock
from config.settings import settings


def get_llm():
    """
    Initialize and return AWS Bedrock LLM with Claude model.

    Supported models:
    - anthropic.claude-3-5-sonnet-20241022-v2:0 (default)
    - anthropic.claude-3-5-haiku-20241022-v1:0
    - anthropic.claude-3-opus-20240229-v1:0
    - anthropic.claude-3-sonnet-20240229-v1:0
    """
    return ChatBedrock(
        model_id=settings.MODEL_NAME,
        region_name=settings.AWS_REGION,
        model_kwargs={
            "temperature": 0,
            "max_tokens": 4096
        },
        credentials_profile_name=None  # Uses AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY from env
    )