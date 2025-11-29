from src.retrieval.retriever import Retriever
from src.prompts.retrieve_prompt import get_prompt
from src.llm.model import get_model
from src.llm.answer_format import AnswerFormat
from dotenv import load_dotenv
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from langchain_core.runnables import RunnableWithMessageHistory
from .redis_chat_memory import get_memory
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()
vector_retriever = Retriever()
async def get_answer(chat_id:str, user_name: str, question: str, mode: str):
    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    
    get_query = RunnableLambda(lambda x: x["user_input"])
    parser = PydanticOutputParser(pydantic_object = AnswerFormat)
    prompt_template = get_prompt(mode)
    
    prompt_template = prompt_template.partial(
        format_instructions=parser.get_format_instructions()
    )
    
    model = get_model()
    structured_model = model | parser

    rag_chain = (
        RunnablePassthrough()
        .assign(
            context = get_query | vector_retriever | RunnableLambda(format_docs),
        )
        | prompt_template
        | structured_model
        | RunnableLambda(lambda x: x.answer)
    )

    with_history = RunnableWithMessageHistory(
        rag_chain,
        get_memory,
        input_messages_key="user_input",
        history_messages_key="history",
    )
    

    session_id = f"{user_name}-{chat_id}"

    response = await with_history.ainvoke(
        {"user_input": question},
        config={"configurable": {"session_id": session_id}}
    )

    return response