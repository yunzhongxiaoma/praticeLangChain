# testMemory.py的ConversationChain有些将来会弃用，cursor在之前的基础上改用 RunnableWithMessageHistory
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory
from dotenv import load_dotenv
import os

load_dotenv()
llm = ChatOpenAI(
    model=os.getenv("ZHIPU_MODEL"),
    api_key=os.getenv("ZHIPU_API_KEY"),
    base_url=os.getenv("ZHIPU_BASE_URL")
)

# 1. 定义带历史的提示
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是对话助理，回答简洁突出要点"),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])

# 2. 基础链
chain = prompt | llm

# 3. 用 RunnableWithMessageHistory 管理多轮对话
store = {}


def get_history(session_id: str) -> InMemoryChatMessageHistory:
    # 简单内存存储，可替换为持久化存储
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]


chain_with_history = RunnableWithMessageHistory(
    chain,
    get_history,
    input_messages_key="input",
    history_messages_key="history"
)

# 4. 多轮对话（传入 session_id 区分会话）
session_config = {"configurable": {"session_id": "demo-session"}}

print("第一轮对话：")
chain_with_history.invoke(
    {"input": "什么是Naive RAG？"},
    config=session_config
)

print("\n第二轮对话：")
chain_with_history.invoke(
    {"input": "它和进阶RAG的核心区别是什么？"},
    config=session_config
)

# 5. 查看记忆中的对话历史
print("\n对话记忆内容：")
history = get_history("demo-session")
print(history.messages)