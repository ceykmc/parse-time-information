# Parse Time Information

一个基于 JioNLP 的智能时间信息提取工具，能够从中文自然语言文本中准确提取和解析时间信息。

## 📋 项目简介

本项目旨在从用户的自然语言输入中智能提取时间信息，并将其转换为结构化的时间数据。支持多种时间表达方式，包括时间点、时间段、时间周期和时间增量等。

### 主要特性

- 🎯 **智能识别**：自动识别文本中的时间表达式
- 🕒 **多种类型**：支持时间点、时间段、时间周期、时间增量等多种时间类型
- 📅 **格式标准化**：统一输出标准的日期时间格式（YYYY-MM-DD HH:MM:SS）
- ✅ **数据验证**：基于 Pydantic 的数据模型，确保时间数据的有效性
- 🔍 **精确解析**：区分精确时间和模糊时间表达

## 🚀 快速开始

### 环境要求

- Python >= 3.12
- uv (推荐使用 uv 作为包管理器)

### 安装

1. 克隆仓库

```bash
git clone https://github.com/your-username/parse-time-information.git
cd parse-time-information
```

2. 安装依赖

使用 uv：
```bash
uv sync
```

或使用 pip：
```bash
pip install -r requirements.txt
```

### 使用示例

```python
from typing import List
from time_parse_result import TimeParseResult
from time_parser import TimeParserJioNLP as TimeParser

# 创建解析器实例
time_parser = TimeParser()

# 解析文本中的时间信息
text = "帮我预约明天3点到4点的会议"
result_list: List[TimeParseResult] = time_parser.parse_time(text)

# 输出解析结果
for result in result_list:
    print(result.model_dump_json(indent=4))
```

### 运行示例

```bash
python main.py
```

## 📖 API 文档

### TimeParser 类

主要的时间解析器类，使用 JioNLP 进行时间信息提取。

#### 方法

- `parse_time(text: str) -> List[TimeParseResult]`
  - 从文本中提取时间信息
  - **参数**：`text` - 待解析的文本字符串
  - **返回**：时间解析结果列表

### TimeParseResult 模型

解析结果的数据模型，包含以下字段：

| 字段 | 类型 | 说明 |
|------|------|------|
| `time_expression` | str | 用户输入中的原始时间描述 |
| `time_type` | str | 时间类型：`time_point`（时间点）、`time_span`（时间段）、`time_period`（时间周期）、`time_delta`（时间增量） |
| `definition` | str | 时间的自然语言定义：`accurate`（精确）或 `blur`（模糊） |
| `start_time` | str | 开始时间，格式：YYYY-MM-DD HH:MM:SS |
| `end_time` | str | 结束时间，格式：YYYY-MM-DD HH:MM:SS |

## 💡 使用场景

- 📅 **日程管理**：从用户输入中提取会议、约会等时间信息
- 🔍 **数据查询**：解析查询语句中的时间范围（如"过去1小时"、"最近7天"）
- 🤖 **智能助手**：为聊天机器人、语音助手提供时间理解能力
- 📊 **日志分析**：从文本日志中提取时间信息进行分析

## 🔧 项目结构

```
parse-time-information/
├── main.py                  # 示例入口文件
├── time_parser.py          # 时间解析器实现
├── time_parse_result.py    # 解析结果数据模型
├── pyproject.toml          # 项目配置文件
├── uv.lock                 # 依赖锁定文件
└── README.md               # 项目说明文档
```

## 📦 依赖项

- **jionlp** (>=1.5.25)：中文 NLP 工具库，提供时间信息提取功能
- **pydantic** (>=2.11.9)：数据验证和模型定义
- **loguru** (>=0.7.3)：日志记录工具

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

本项目采用 MIT 许可证。

## 🙏 致谢

- [JioNLP](https://github.com/dongrixinyu/JioNLP) - 提供强大的中文时间信息提取功能

## 📧 联系方式

如有问题或建议，欢迎通过 Issue 联系我们。
