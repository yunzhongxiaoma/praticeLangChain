学习 langchain demo

## 项目文件结构分析

### 核心功能文件

#### testAPIKey.py - API 调用 Demo

- **功能**: LangChain 基础 API 调用演示
- **用途**: 验证智谱 AI API 密钥配置和模型连接
- **核心技术**:
  - 使用`ChatOpenAI`类连接智谱 AI 的`glm-4.5-flash`模型
  - 通过`.env`文件加载 API 密钥
  - 调用 LLM 解释 LangChain 核心价值

#### testCallModule.py - 模型调用模块测试

- **功能**: LLM/Chat Models 模块测试
- **用途**: 展示不同方式调用语言模型
- **核心技术**:
  - 基础消息列表格式调用
  - 流式调用实现实时结果返回

#### testPromptTemplates.py - 提示词模板测试

- **功能**: Prompt Templates 模块演示
- **用途**: 展示如何使用参数化提示词模板
- **核心技术**:
  - `ChatPromptTemplate`创建带变量的提示词模板
  - 动态传参生成个性化提示词
  - 不同领域和风格的概念解释

#### testChains.py - 链式调用测试

- **功能**: Chains/LCEL 模块演示
- **用途**: 展示 LangChain Expression Language 链式调用
- **核心技术**:
  - 使用`|`操作符组合`PromptTemplate`、`LLM`、`OutputParser`
  - 批量处理多个输入
  - 复用链组件处理不同参数

#### testOutputParsers.py - 输出解析器测试

- **功能**: Output Parsers 模块演示
- **用途**: 展示如何将 LLM 输出转换为结构化数据
- **核心技术**:
  - `StrOutputParser`字符串解析
  - `JsonOutputParser`JSON 结构化解析
  - 使用 Pydantic 定义输出模式

#### testMemory.py - 记忆模块测试

- **功能**: Memory 模块演示
- **用途**: 展示对话历史记忆功能
- **核心技术**:
  - `ConversationBufferMemory`保存对话历史
  - `ConversationChain`实现多轮对话
  - 上下文连续性的维护

#### testIndexes.py - 索引模块测试

- **功能**: Indexes/RAG 数据处理演示
- **用途**: 展示文档加载和文本分割
- **核心技术**:
  - `CharacterTextSplitter`文本分割
  - 文档分块处理保持上下文连续性

#### 配置文件

#### `.env` - 环境变量配置

- 存储智谱 AI 的 API 密钥和模型配置信息
- 包含`ZHIPU_MODEL`、`ZHIPU_API_KEY`、`ZHIPU_BASE_URL`等配置项

#### `LangChain 核心模块学习.md` - 学习笔记

- 详细的 LangChain 学习计划和核心概念说明
- 包含六大核心模块的学习路径和实践指导
