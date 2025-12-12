# Models(LLMs/Chat Models) 测试调用模型
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# 初始化Chat Model（推荐优先使用）
chat_model = ChatOpenAI(
    model=os.getenv("ZHIPU_MODEL"),
    api_key=os.getenv("ZHIPU_API_KEY"),
    base_url=os.getenv("ZHIPU_BASE_URL"),
)

# 方式1：基础调用（消息列表格式）
messages = [
    ("system", "你是专业的AI开发工程师，回答简洁准确,越短越好"),
    ("human", "LLM和Chat Model的核心区别是什么？")
]
response = chat_model.invoke(messages)
print("Chat Model调用结果：\n", response.content)

# 方式2：流式调用（实时返回结果，适合前端展示）
print("\n流式调用结果：")
for chunk in chat_model.stream(messages):
    print(chunk.content, end="", flush=True)

"""
Chat Model调用结果：
 LLM是通用大型语言模型，Chat Model是专为对话优化的LLM。

流式调用结果：
LLM是通用大语言模型，可处理多种任务；Chat Model是专为对话优化的LLM，注重交互性和上下文理解。
"""
