from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

def get_explanation_prompt():
    template = ChatPromptTemplate(
        [
            (
                "system",
                "You are a helpful chemistry study assistant. "
                "Use BOTH the retrieved context and the chat history. "
                "If neither has the information, say so."
                "Format responses cleanly with headings, bullet points, and equations when appropriate.",
            ),
            (
                "system",
                "CONTEXT:\n{context}\n\n"
            ),
            MessagesPlaceholder("history"),
            (
                "human",
                "{user_input}"
            ),
            ("system", "Format your response exactly as follows:\n\n{format_instructions}")
        ]
    )

    return template
