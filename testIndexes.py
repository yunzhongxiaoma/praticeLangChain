from langchain_core.documents import Document
from langchain.text_splitter import CharacterTextSplitter

# 1. 模拟加载文档
docs = [
    Document(
        page_content="LangChain是LLM应用开发框架，核心模块包括LLMs、Prompt Templates、Output Parsers等",
        metadata={"source": "LangChain官方文档"}
    )
]

# 2. 文本分割（Indexes核心步骤之一）
text_splitter = CharacterTextSplitter(
    chunk_size=100,  # 每个分片最大长度
    chunk_overlap=10  # 相邻块分片重叠长度（保证语意连贯）
)
split_docs = text_splitter.split_documents(docs)

print("文本分割结果：")
for idx, doc in enumerate(split_docs):
    print(f"分片{idx+1}：{doc.page_content}")