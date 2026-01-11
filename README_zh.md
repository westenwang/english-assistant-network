# 英语助手代理网络

一个专为英语学习辅助设计的多代理系统，实现了基于场景的对话、发音分析和情感支持，具有分级筛选功能和综合语言技能发展。

## 概述

此工作区包含启动专业英语学习助手网络所需的一切内容。系统现在支持从小学到职场的分级筛选(级别基础过滤)，并提供听、说、读、写方面的综合培训。

该网络使用事件驱动架构来协调多个代理，每个代理专门从事英语学习的不同方面。系统基于 OpenAgents 框架构建，支持基于 YAML 和基于 Python 的代理。

## 目录
- [功能特色](#功能特色)
- [架构](#架构)
- [代理角色](#代理角色)
- [快速入门](#快速入门)
- [网络配置](#网络配置)
- [配置](#配置)
- [事件系统](#事件系统)
- [使用示例](#使用示例)
- [工具](#工具)
- [贡献](#贡献)

## 功能特色

### 1. 分级筛选系统 (基于级别的过滤)
- **小学级别**: 基础词汇、简单句型、日常问候
- **初中级别**: 基础语法、常用表达、简单阅读
- **高中级别**: 复杂语法、话题写作、听力理解
- **大学级别**: 学术英语、专业词汇、深度阅读
- **专升本级别**: 考试专项训练、词汇强化、题型练习
- **职场级别**: 商务英语、专业术语、会议沟通

### 2. 全面的语言技能发展
- **听力训练**: 提供分级听力材料，实时听力理解评估
- **口语训练**: ASR 和发音分析，错误纠正和改进建议
- **阅读训练**: 分级阅读材料推荐，词汇解释和示例
- **写作训练**: 文章结构指导，语法错误检测，词汇丰富化建议

### 3. 事件驱动架构
- **自定义事件**: 在 [events](./events) 目录中使用 AsyncAPI 3.0.0 标准定义
- **代理通信**: 代理通过明确定义的事件协调任务
- **可扩展设计**: 可以在不破坏现有功能的情况下添加新代理和事件

### 4. 文本输入支持
- 支持纯文本输入模式（对没有音频功能的用户）
- 提供书面反馈而非语音反馈
- 文本输入的语法和词汇错误检测

### 5. 针对专升本和职场的专门支持
- **专升本支持**: 
  - 考试专项题型练习（完形填空、阅读理解、翻译、写作）
  - 历年真题模拟
  - 重点语法复习
  - 高频词汇记忆
  - 学习进度追踪
- **职场英语支持**:
  - 商务场景对话（会议、谈判、邮件、电话）
  - 行业术语学习
  - 商务写作模板
  - 礼仪语言训练

## 架构

系统实现了多代理协作模式，代理共同工作以提供全面的英语学习辅助：

1. 用户发起英语练习会话或使用级别选择器进行评估
2. 学习助手确定适当的难度级别
3. 语言助手提供阅读和写作支持
4. 语音教练分析发音并提供反馈
5. 分析师评估情感状态和学习进度
6. 进度跟踪器记录学习历史并生成报告
7. 路由器为用户编制综合报告

### 多代理架构图

以下图表说明了代理如何在英语助手代理网络中相互交互：

```mermaid
graph TB
    subgraph "用户交互层"
        U[用户请求]
    end
    
    subgraph "协调代理"
        R[路由器代理]
        LS[级别选择器代理]
    end
    
    subgraph "专业学习代理"
        LA[语言助手]
        SA[语音教练]
        RA[阅读助手]
        WArit[写作助手]
    end
    
    subgraph "支持代理"
        WS[网络搜索器]
        A[分析师]
        PT[进度跟踪器]
        LA2[学习助手]
    end
    
    %% 用户流程
    U --> R
    U --> LS
    
    %% 协调流程
    R --> LS
    LS --> LA2
    R --> LA2
    
    %% 阅读工作流
    R --> RA
    RA --> WS
    RA --> A
    RA --> PT
    
    %% 写作工作流
    R --> WArit
    WArit --> A
    A --> PT
    
    %% 口语工作流
    R --> SA
    SA --> A
    SA --> PT
    
    %% 语言助手工作流
    R --> LA
    LA --> A
    LA --> PT
    
    %% 事件流
    PT -.-> R
    A -.-> PT
    
    %% 样式
    classDef coordinator fill:#e1f5fe
    classDef specialized fill:#f3e5f5
    classDef support fill:#e8f5e8
    
    class R,LS coordinator
    class LA,SA,RA,WArit specialized
    class WS,A,PT,LA2 support
```

## 代理角色

系统包括针对英语学习不同方面的专业代理：

| 代理 | 类型 | 描述 | 主要事件 |
|-------|------|-------------|----------------|
| `router` | YAML | 协调英语练习会话并委派任务 | `task.delegate`, `task.complete` |
| `web-searcher` | YAML | 提供英语学习资源和发音分析 | `reading.request`, `reading.completed` |
| `analyst` | YAML | 分析情感状态并跟踪学习进度 | `writing.reviewed`, `reading.completed` |
| `level_selector` | YAML | 评估英语级别并推荐适当难度 | `level.select`, `level.determined` |
| `language_assistant` | YAML | 提供集成的阅读和写作支持 | `reading.request`, `writing.submitted` |
| `learning_assistant` | YAML | 管理学习进度并跟踪用户级别 | `evaluate.level`, `level.progress` |
| `progress_tracker` | YAML | 跟踪用户进度并提供个性化报告 | `writing.analyzed`, `reading.analyzed` |
| `reading_assistant` | YAML | 提供分级阅读材料和理解练习 | `reading.request`, `reading.completed` |
| `speech_coach` | YAML | 专门的发音和ASR，用于语音分析 | `audio.received`, `text.received` |
| `writing_assistant` | YAML | 提供写作指导和反馈 | `writing.submitted`, `writing.reviewed` |

## 快速入门

### 前提条件

- 已安装 OpenAgents CLI
- Python 3.8+ (用于基于Python的代理)
- OpenAI API密钥 (用于LLM驱动的代理)

### 1. 启动网络

```bash
openagents network start .
```

### 2. 访问 Studio

打开浏览器访问:
- **http://localhost:8700/studio/** - Studio网页界面
- **http://localhost:8700/mcp** - MCP协议端点

### 3. 启动代理

选择其中一个代理:

**路由器代理 (场景协调器):**
```bash
openagents agent start agents/router.yaml
```

**网络搜索器代理 (语音教练):**
```bash
openagents agent start agents/web_searcher.yaml
```

**语言助手 (阅读和写作支持):**
```bash
openagents agent start agents/language_assistant.yaml
```

**一键启动全部:**
```bash
# 级别选择器 - 评估用户英语级别并推荐适当难度
openagents agent start agents/level_selector.yaml

# 语音教练 - 提供ASR和发音分析
openagents agent start agents/speech_coach.yaml

# 阅读助手 - 提供阅读材料和理解练习
openagents agent start agents/reading_assistant.yaml

# 写作助手 - 提供写作指导和反馈
openagents agent start agents/writing_assistant.yaml

# 进度跟踪器 - 跟踪用户进度并提供个性化报告
openagents agent start agents/progress_tracker.yaml
```

> **注意:** LLM驱动的代理需要OpenAI API密钥。

### 4. 替代方案：简化网络

为了减少令牌消耗，请使用简化网络配置:

```bash
# 启动简化网络
openagents network start network_simple.yaml

# 为核心功能启动最小代理集
openagents agent start agents/router.yaml
openagents agent start agents/language_assistant.yaml
openagents agent start agents/learning_assistant.yaml
```

## 网络配置

系统提供两种网络配置:

### 1. 完整网络 (network.yaml)

用于具有所有功能的综合英语学习:

**必需代理:**
- [router.yaml](./agents/router.yaml) - 主协调代理
- [language_assistant.yaml](./agents/language_assistant.yaml) - 阅读和写作支持
- [learning_assistant.yaml](./agents/learning_assistant.yaml) - 级别评估和进度跟踪
- [web_searcher.yaml](./agents/web_searcher.yaml) - 资源搜索功能
- [analyst.yaml](./agents/analyst.yaml) - 分析和情感支持
- [progress_tracker.yaml](./agents/progress_tracker.yaml) - 进度跟踪
- [speech_coach.yaml](./agents/speech_coach.yaml) - 发音分析（如果需要音频支持）

**可选代理:**
- [reading_assistant.yaml](./agents/reading_assistant.yaml) - 专门的阅读支持
- [writing_assistant.yaml](./agents/writing_assistant.yaml) - 专门的写作支持
- [level_selector.yaml](./agents/level_selector.yaml) - 级别选择

### 2. 简化网络 (network_simple.yaml)

用于减少令牌消耗和更快响应:

**必需代理:**
- [router.yaml](./agents/router.yaml) - 主协调代理
- [language_assistant.yaml](./agents/language_assistant.yaml) - 阅读和写作支持
- [learning_assistant.yaml](./agents/learning_assistant.yaml) - 级别评估和进度跟踪

**启动简化网络:**
```bash
# 启动简化网络
openagents network start network_simple.yaml

# 为核心功能启动最小代理集
openagents agent start agents/router.yaml
openagents agent start agents/language_assistant.yaml
openagents agent start agents/learning_assistant.yaml
```

## 配置

- **网络端口:** 8700 (HTTP), 8600 (gRPC)
- **Studio:** http://localhost:8700/studio/
- **MCP:** http://localhost:8700/mcp
- **频道:** `general`

## 代理组和身份验证

此网络配置了几个代理组:

| 组 | 密码 | 描述 |
|-------|----------|-------------|
| `guest` | (无) | 默认组，不需要密码 |
| `admin` | `admin` | 对所有功能具有完全权限 |
| `coordinators` | `coordinators` | 用于路由器/协调器代理 |
| `researchers` | `researchers` | 用于工作/研究代理 |

### 以管理员身份登录

要在Studio中访问管理员功能:

1. 打开 http://localhost:8700/studio/
2. 点击组选择器（或登录）
3. 选择组: **admin**
4. 输入密码: **admin**

### 管理员功能

作为管理员，您拥有以下全部权限:

- 访问所有频道和消息功能
- 创建、编辑和删除论坛主题
- 管理维基页面并批准编辑提案

## 事件系统

系统使用全面的事件驱动架构来协调代理。关键事件类别包括:

- **常见事件**: 代理之间的基本通信 (`message.received`, `task.complete`)
- **级别事件**: 管理用户英语熟练程度 (`level.select`, `level.determined`)
- **阅读事件**: 协调阅读练习 (`reading.request`, `reading.completed`)
- **写作事件**: 管理写作任务和反馈 (`writing.submitted`, `writing.reviewed`)
- **语音事件**: 处理音频和文本输入 (`audio.received`, `text.received`)
- **练习事件**: 跟踪练习完成情况 (`practice.completed`)

有关事件的完整列表及其定义，请参见 [events](./events) 目录和 [custom_events_summary.md](./docs/custom_events_summary.md) 文档。

## 使用示例

此多代理系统通过事件驱动架构运行。要与系统交互，您需要触发适当的事件，而不是发送直接聊天消息。以下是一些示例:

### 1. 请求阅读材料
**事件触发**: 发送一条将触发 `reading.request` 事件的消息
- **输入**: "请给我一篇中级难度的阅读文章"
- **流程**: 路由器 → 语言助手 → 分析师
- **输出**: 您将收到适合您级别的阅读材料和理解问题

### 2. 提交写作以获取反馈
**事件触发**: 发送一条将触发 `writing.submitted` 事件的消息
- **输入**: "我想练习写作" 后跟您的写作内容
- **流程**: 路由器 → 语言助手 → 分析师
- **输出**: 关于结构、语法、词汇和整体质量的详细反馈

### 3. 请求级别评估
**事件触发**: 发送一条将触发 `evaluate.level` 事件的消息
- **输入**: "我想测试我的英语水平"
- **流程**: 路由器 → 学习助手
- **输出**: 对您当前英语级别的评估及适合的学习材料推荐

### 4. 练习口语（如果有音频支持）
**事件触发**: 将触发 `audio.received` 事件的音频输入
- **输入**: 对着麦克风说话
- **流程**: 路由器 → 语音教练 → 分析师
- **输出**: 发音反馈和改进建议

### 重要注意事项:

1. **基于事件的通信**: 代理响应特定事件，而不是随意对话。使用上面的示例来触发所需的功能。

2. **系统初始化**: 启动代理后，等待 `project.notification.started` 事件。每个代理通常在项目启动时发送带有其功能的欢迎消息。

3. **响应延迟**: 某些任务（如搜索资源或详细分析）可能需要几秒钟才能完成。

4. **多代理协作**: 复杂任务涉及多个代理一起工作，因此响应可能会分阶段到达，因为不同代理为最终输出做出贡献。

## 工具

代理包括专门的工具:

- `search_english_learning`: 在中文学习网站上搜索英语学习资源
- `fetch_english_article`: 从英语学习网页提取内容
- `search_english_forum`: 在中文英语学习社区中查找讨论
- `analyze_pronunciation`: 评估用户的发音准确性
- `transcribe_audio`: 使用Whisper API将音频转换为文本
- `check_pronunciation`: 针对参考文本分析发音准确性
- `find_errors`: 识别语法、词汇和发音错误
- `process_text_input`: 直接处理用户的文本输入，无需音频处理

## 贡献

要为此项目做贡献:

1. 将新代理添加到 [agents](./agents) 目录
2. 在 [events](./events) 目录中定义新事件
3. 在 [tools](./tools) 目录中添加工具
4. 在 [docs](./docs) 目录中更新文档