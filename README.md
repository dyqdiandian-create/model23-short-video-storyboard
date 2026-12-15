# Short Video Storyboard — Model 23 短视频脚本与分镜

一句话选题生成60-90秒竖屏短视频脚本、分镜、口播、字幕与AI视频生成提示词。铁律：不编造功效销量，不用未授权人物/品牌，口语短句。

> **基座说明（重要）**：设计参考 LTX-2.5 视频生成热度方向 (HF 14k+赞/3.1M下载, 社区许可) + Qwen3.8-27B 脚本；2026-12-15 试跑实际使用天翼 Xing4.1-Preview 近似通道。本仓是提示词 + 工具原型，**不是训练好的模型权重**，不冒充设计基座已跑通。

## 为什么选这个方向
LTX-2.5是HF本周最热、视频生成关注度第一；商家/创作者缺的不是生成器而是能直接拍/生成的分镜脚本，实用可卖。

## 实测
见 [docs/grading.md](docs/grading.md) 与 docs/results.json（合成题目，5题）。

## 用法
```bash
MODEL_API_BASE=https://<openai-compatible-endpoint>/v1 MODEL_NAME=<model> MODEL_API_KEY=<key> python3 run.py "你的输入"
```
Key 只走环境变量，不进仓库。系统提示词见 [system_prompt.txt](system_prompt.txt)。

## 目标客户 / 交付形态 / 变现路径
- 目标客户：短视频创作者、本地商家、电商带货团队
- 交付形态：提示词包+单文件工具 → 脚本代写/API
- 变现路径：按条脚本包、商家月度内容包、API

## 作者与版权 / Authors & Copyright
**wdd** — 设计、试跑、实测与维护。

Copyright (c) 2026 wdd。本项目按 [MIT License](LICENSE) 授权；再分发须保留版权与许可声明并署名原作者。基座模型权重归其权利人，本仓不含权重，见 [NOTICE](NOTICE)。
## v0.2 独立升级 (2026-12-15, wdd)
参考分镜流水线硬门审核（只学方法），独立差异：`validate.py`校验总时长60-90秒与口播句长，合规五项自检，修复首跑尾部截断。
