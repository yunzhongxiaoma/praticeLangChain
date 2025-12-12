from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()
llm = ChatOpenAI(
    model=os.getenv("ZHIPU_MODEL"),
    api_key=os.getenv("ZHIPU_API_KEY"),
    base_url=os.getenv("ZHIPU_BASE_URL")
)

# 1. 创建带变量的提示词模板
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "你是{field}领域的专家，擅长用{style}风格解释概念"),
    ("human", "请解释{concept}的核心原理")
])

# 2. 动态传入参数生成提示词
formatted_prompt = prompt_template.format_messages(
    field="大模型应用开发",
    style="通俗易懂",
    concept="Prompt Engineering"
)

# 3. 结合模型调用
# response = llm.invoke(formatted_prompt)
# print("模板化调用结果：\n", response.content)
print("流式调用结果：")
for chunk in llm.stream(formatted_prompt):
    print(chunk.content, end="", flush=True)