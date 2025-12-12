from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()
llm = ChatOpenAI(
    model=os.getenv("ZHIPU_MODEL"),
    api_key=os.getenv("ZHIPU_API_KEY"),
    base_url=os.getenv("ZHIPU_BASE_URL")
)

# 1. 定义组件
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是LangChain专家，回答简洁且突出重点"),
    ("human", "请解释{component}的核心用法")
])
parser = StrOutputParser()

# 2. LCEL链式组合（核心语法：|）
chain = prompt | llm | parser

# 3. 调用链（支持多参数复用）
result1 = chain.invoke({"component": "Chains"})
result2 = chain.invoke({"component": "LCEL"})

print("Chains解释：\n", result1)
print("\nLCEL解释：\n", result2)

# 4. 批量调用（一次处理多个输入）
batch_inputs = [
    {"component": "Prompt Templates"},
    {"component": "Output Parsers"}
]
batch_results = chain.batch(batch_inputs)
print("\n批量调用结果：")
for idx, res in enumerate(batch_results):
    print(f"{batch_inputs[idx]['component']}：{res}")