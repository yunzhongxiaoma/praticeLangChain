from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()
llm = ChatOpenAI(
    model=os.getenv("ZHIPU_MODEL"),
    api_key=os.getenv("ZHIPU_API_KEY"),
    base_url=os.getenv("ZHIPU_BASE_URL")
)

# # 示例1：字符串解析（基础款，直接提取文本）
# str_parser = StrOutputParser()
# simple_prompt = ChatPromptTemplate.from_messages([
#     ("human", "请用一句话总结RAG的核心流程")
# ])
# # 组合调用链
# simple_chain = simple_prompt | llm | str_parser
# str_result = simple_chain.invoke({})
# print("字符串解析结果：\n", str_result)


# 示例2：JSON解析（进阶款，结构化输出）
# 定义JSON结构（用Pydantic约束）
class RAGSchema(BaseModel):
    core_steps: list = Field(description="RAG的核心步骤列表")
    core_value: str = Field(description="RAG的核心价值")

# 创建JSON解析器
# 把RAGSchema插头插入JsonOutputParser里面的插槽pydantic_object
json_parser = JsonOutputParser(pydantic_object=RAGSchema)

# 提示词中加入格式说明（让模型按指定结构输出）
json_prompt = ChatPromptTemplate.from_messages([
    ("human", "请详细说明RAG的核心步骤和价值\n{format_instructions}")
]).partial(format_instructions=json_parser.get_format_instructions())

# 组合JSON解析链
json_chain = json_prompt | llm | json_parser
json_result = json_chain.invoke({})

print("\nJSON解析结果（结构化）：")
print("核心步骤：", json_result["core_steps"])
print("核心价值：", json_result["core_value"])