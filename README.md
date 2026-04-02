# STRUCTURED-OUTPUT-DEMOS

第二周练习项目，核心目标是让模型输出结构化 JSON，并由程序解析和校验。

## 当前 demo

- 情感分类器
- 工单分类器
- 信息抽取器

## 目录结构

- app/config.py：环境变量配置
- app/client.py：模型调用封装
- app/schemas.py：prompt 加载与结果校验
- app/prompts/：提示词文件
- app/demos/：demo 入口
- notes/：学习笔记

## 安装依赖

```bash
pip install -r requirements.txt

## 情感分类器
python -m app.demos.sentiment_classifier

## 工单分类器
python -m app.demos.sentiment_classifier

## 信息抽取器
python -m app.demos.info_extractor


---

# 再补 `notes/week2.md` 最终版

```md
# Week2 学习笔记

## 本周目标
- 让模型输出结构化 JSON
- 使用 Python 解析模型输出
- 对分类结果和抽取结果做基础校验

## 我学到了什么
- 模型输出“看起来像 JSON”不等于程序能直接解析
- 需要清理 markdown 代码块和 think 标签
- 需要通过 prompt 明确要求只输出 JSON
- 即使 prompt 已经约束，也仍然要做代码层校验
- 分类和信息抽取都很适合结构化输出

## 本周完成内容
- 情感分类器 demo
- 工单分类器 demo
- 信息抽取器 demo
- JSON 清洗逻辑
- JSON 结构校验逻辑
- null 值处理

## 我遇到的问题
- 模型有时会返回 ```json 代码块
- 不清洗会导致 json.loads 失败
- 不能只依赖 prompt，必须配合代码处理

## 下一步
- 学习 tool calling
- 让模型判断是否调用工具
- 做最小工具调用 demo