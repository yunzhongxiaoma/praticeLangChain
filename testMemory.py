from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()
llm = ChatOpenAI(
    model=os.getenv("ZHIPU_MODEL"),
    api_key=os.getenv("ZHIPU_API_KEY"),
    base_url=os.getenv("ZHIPU_BASE_URL")
)

# 1. 初始化记忆组件
memory = ConversationBufferMemory()

# 2. 创建带记忆的对话链
conversation_chain = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=True  # 开启详细日志，可查看链执行过程
)

# 3. 多轮对话（模型会记住历史）
print("第一轮对话：")
conversation_chain.predict(input="什么是Naive RAG？")

print("\n第二轮对话：")
conversation_chain.predict(input="它和进阶RAG的核心区别是什么？")

# 4. 查看记忆中的对话历史
print("\n对话记忆内容：")
print(memory.load_memory_variables({}))