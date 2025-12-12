from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# 1. 初始化基础组件
llm = ChatOpenAI(
    model="glm-4.5-flash",
    api_key=os.getenv("ZHIPU_API_KEY"),
    base_url=os.getenv("ZHIPU_BASE_URL")
)

# 2. 定义输出结构
class LCELSchema(BaseModel):
    definition: str = Field(description="LCEL的定义")
    usage_scenarios: list = Field(description="LCEL的使用场景")
    advantages: list = Field(description="LCEL的优势")

# 3. 构建提示词模板+解析器
parser = JsonOutputParser(pydantic_object=LCELSchema)
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是LangChain资深工程师，按指定格式输出JSON结果"),
    ("human", "请详细介绍LCEL\n{format_instructions}")
]).partial(format_instructions=parser.get_format_instructions())

# 4. LCEL链式组合
chain = prompt | llm | parser

# 5. 调用链并输出结果
result = chain.invoke({})
print("LCEL结构化解析结果：")
print(f"定义：{result['definition']}")
print(f"使用场景：{result['usage_scenarios']}")
print(f"优势：{result['advantages']}")

# 6. 结合记忆实现多轮对话

# 简化的对话链封装类（类似 ConversationChain 的简单用法）
class SimpleConversationChain:
    """简化的对话链，使用方式类似 ConversationChain"""
    
    def __init__(self, llm, system_message="你是对话助理，回答简洁突出要点", session_id="default"):
        self.llm = llm
        self.session_id = session_id
        self.store = {}
        
        # 创建带历史的提示模板
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", system_message),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{input}")
        ])
        
        # 构建基础链
        self.chain_base = self.prompt | llm
        
        # 包装为带历史的链
        self.chain = RunnableWithMessageHistory(
            self.chain_base,
            self._get_history,
            input_messages_key="input",
            history_messages_key="history"
        )
        
        # 会话配置
        self.config = {"configurable": {"session_id": session_id}}
    
    def _get_history(self, session_id: str) -> InMemoryChatMessageHistory:
        """内部方法：获取或创建历史记录"""
        if session_id not in self.store:
            self.store[session_id] = InMemoryChatMessageHistory()
        return self.store[session_id]
    
    def predict(self, input: str):
        """类似 ConversationChain 的 predict 方法"""
        result = self.chain.invoke({"input": input}, config=self.config)
        return result.content if hasattr(result, 'content') else result
    
    def invoke(self, input: str):
        """直接调用方法"""
        return self.predict(input)


conv_chain = SimpleConversationChain(
    llm=llm,
    system_message="你是对话助理，回答简洁突出要点",
    session_id="demo-session"
)
response = conv_chain.predict(input=f"请用通俗的语言解释{result['definition']}")
print("\n对话结果：", response)

