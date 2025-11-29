from langchain_openai import ChatOpenAI

def get_model():
    model = ChatOpenAI(
        model = "gpt-4.1-nano",
        temperature = 0.1,
        max_tokens = 1000,
        max_retries = 2,
    )
    return model