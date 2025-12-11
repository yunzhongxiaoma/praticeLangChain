# 第 1 周第 2 天 AI 大模型应用开发学习计划

**学习主题**：LangChain 核心概念

**核心目标**：理解 LangChain 六大核心模块，熟练使用 LCEL 表达式语言

## 一、学习要求



1. **前置基础**

* 已完成第 1 周第 1 天 FastAPI 基础学习，能独立创建简单路由和处理 HTTP 请求。

* 具备 Python 基础语法能力，了解异步编程基本概念。

* 提前安装好 LangChain 相关依赖：`pip install langchain langchain-openai python-dotenv`（可根据使用的 LLM 调整依赖）。

1. **学习规范**

* 边学边敲代码，每个核心模块都要编写可运行的 Demo 并验证效果。

* 结合提供的 3 个学习资源，优先通读 LangChain 官方快速入门文档，再通过吴恩达课程加深理解。

* 用 Obsidian 或笔记工具整理核心概念、代码片段和疑问点，形成结构化笔记。

* 学习时长建议 **4\~5 小时**，分 3 个阶段完成，避免疲劳学习。

## 二、分阶段学习任务

### 阶段 1：基础认知与环境准备（30 分钟）



1. 阅读 LangChain 官方 Quickstart 文档的 **"What is LangChain?"** 章节，回答以下问题：

* LangChain 的核心定位是什么？解决了 LLM 应用开发中的哪些痛点？

* 记录 LangChain 的六大核心模块名称（LLM、Prompt Templates、Output Parsers 等）。

1. 配置 LLM 环境：

* 选择一个 LLM 提供商（如 OpenAI、智谱 AI 等），获取 API Key。

* 编写基础代码，验证 LLM 调用是否成功：



```
from langchain\_openai import ChatOpenAI

import os

from dotenv import load\_dotenv

load\_dotenv()  # 加载 .env 文件中的 API Key

llm = ChatOpenAI(

&#x20;   model="gpt-3.5-turbo",

&#x20;   api\_key=os.getenv("OPENAI\_API\_KEY")

)

\# 测试调用

response = llm.invoke("请解释 LangChain 的核心价值")

print(response.content)
```

### 阶段 2：核心模块深度学习（2.5 小时）

以 **LangChain 官方文档 + 吴恩达课程** 为核心，逐个攻克六大核心模块，每个模块编写 Demo 代码：



1. **LLM 与 Chat Models**

* 区分 LLM（文本输入→文本输出）和 Chat Models（消息列表输入→消息输出）的差异。

* 编写代码实现两种模型的调用，对比输出格式。

1. **Prompt Templates**

* 理解 Prompt 模板的作用：参数化、复用性、标准化提示词。

* 编写带变量的 Prompt 模板，实现动态传参：



```
from langchain\_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from\_messages(\[

&#x20;   ("system", "你是一个{role}专家"),

&#x20;   ("human", "请解释{topic}的核心概念")

])

\# 传入参数生成提示词

formatted\_prompt = prompt.format\_messages(role="AI开发", topic="RAG")

print(formatted\_prompt)
```



1. **Output Parsers**

* 学习如何将 LLM 输出的非结构化文本转换为结构化数据（如 JSON、列表）。

* 实现一个 JSON 格式的 Output Parser，验证解析效果。

1. **LCEL 核心学习**

* 理解 LCEL（LangChain Expression Language）的核心思想：**链式调用、组件组合、流式处理**。

* 编写第一个 LCEL 链：`Prompt Template → LLM → Output Parser`



```
from langchain\_core.output\_parsers import StrOutputParser

\# 构建 LCEL 链

chain = prompt | llm | StrOutputParser()

\# 调用链

result = chain.invoke({"role": "AI开发", "topic": "LCEL"})

print(result)
```



1. **记忆（Memory）与链（Chains）**（选学，为后续 RAG 铺垫）

* 了解 Memory 的作用：让 LLM 具备上下文记忆能力。

* 实现一个带 ConversationBufferMemory 的对话链。

### 阶段 3：课程强化与疑问解决（1 小时）



1. 观看吴恩达 **LangChain for LLM Application Development** 第 1\~3 课，重点学习：

* LLM 应用开发的典型流程。

* Prompt 工程的核心技巧。

* LangChain 链的实际应用场景。

1. 补充学习 **Building Systems with the ChatGPT API** 课程中与 Prompt 设计、链式调用相关的内容。

2. 整理学习过程中的疑问，如 LCEL 链式调用的执行逻辑、Output Parser 报错处理等，记录到笔记中。

### 阶段 4：知识巩固与总结（30 分钟）



1. 回顾当天学习内容，用思维导图梳理 **LangChain 核心模块 + LCEL 链式调用流程**。

2. 完成一个综合小任务：使用 LCEL 构建一个 “输入问题→生成结构化回答” 的完整链。

## 三、解锁技能



1. 能清晰区分 LangChain 六大核心模块的功能和使用场景。

2. 熟练使用 LCEL 表达式语言组合 Prompt Template、LLM、Output Parser 等组件，构建可复用的 LLM 链。

3. 掌握 LLM 调用的基础配置，能独立解决 API Key 配置、模型调用报错等常见问题。

4. 具备将非结构化 LLM 输出转换为结构化数据的能力。

## 四、学习资源



| 资源类型 | 资源链接                                                                                                                 | 学习优先级 |
| ---- | -------------------------------------------------------------------------------------------------------------------- | ----- |
| 官方文档 | [LangChain Quickstart](https://python.langchain.com/v0.1/docs/get_started/quickstart/)                               | ★★★★★ |
| 视频课程 | [吴恩达: LangChain for LLM Application Development](https://learn.deeplearning.ai/langchain/lesson/1/introduction)      | ★★★★☆ |
| 视频课程 | [Building Systems with the ChatGPT API](https://learn.deeplearning.ai/chatgpt-building-system/lesson/1/introduction) | ★★★☆☆ |

## 五、任务提交与复盘



1. **提交内容**：当天编写的所有 Demo 代码 + 核心概念笔记 + 疑问清单。

2. **复盘问题**：

* 哪些模块理解不透彻？是否需要补充额外资料？

* LCEL 链式调用的优势是什么？和传统函数调用相比有何不同？



***

我可以帮你整理**LangChain 六大核心模块的速记清单**，方便你快速回顾和记忆，需要吗？

> （注：文档部分内容可能由 AI 生成）