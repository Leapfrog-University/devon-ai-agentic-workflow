from langchain_core.language_models.chat_models import BaseChatModel

from app.config import settings


def build_llm() -> BaseChatModel:
    provider = settings.llm_provider

    if provider == "bedrock":
        import boto3
        from langchain_aws import ChatBedrock
        client = boto3.client("bedrock-runtime", region_name=settings.aws_region)
        return ChatBedrock(
            client=client,
            model_id="anthropic.claude-3-haiku-20240307-v1:0",
            model_kwargs={"temperature": 0.5, "max_tokens": 1024},
        )

    if provider == "gemini":
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=settings.gemini_model,
            temperature=0.5,
            google_api_key=settings.google_api_key,
        )

    if provider == "openai":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.5,
            api_key=settings.openai_api_key,
        )

    if provider == "ollama":
        from langchain_ollama import ChatOllama
        return ChatOllama(
            model=settings.ollama_model,
            base_url=settings.ollama_url,
            temperature=0.5,
        )

    # Fallback: mock — no external dependencies, always works (CI / unit tests)
    from langchain_core.language_models.fake_chat_models import FakeChatModel
    return FakeChatModel(responses=[
        "Based on your preferences, I recommend the **Spicy Basil Chicken** ($12.99). "
        "It is high-protein and dairy-free, matching your dietary profile perfectly!"
    ])
