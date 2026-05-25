<div align="center">

# 🦅 蓝鹰AI网关 | BlueEagle AI Gateway

**One Gateway, All Models — 一个网关，接入全球顶尖AI**

[![Official Price 0.09x](https://img.shields.io/badge/消耗倍率-0.09x-brightgreen)](https://ahg.codes)
[![1:1 Recharge](https://img.shields.io/badge/充值比例-1%3A1-blue)](https://ahg.codes)
[![100% Official Pool](https://img.shields.io/badge/号池-100%25原生官方-orange)](https://ahg.codes)
[![Free Trial](https://img.shields.io/badge/免费测试-注册即送-success)](https://ahg.codes)
[![OpenAI Compatible](https://img.shields.io/badge/接口兼容-OpenAI规范-9cf)](https://ahg.codes)

[🌐 官方网站](https://ahg.codes) · [📝 快速开始](#-快速开始) · [💰 充值说明](#-充值与计费说明) · [⚔️ 竞品对比](#-竞品对比表)

</div>

---

## 📖 项目简介 / Introduction

**蓝鹰AI网关**是一个全球顶尖大模型统一API网关，提供一站式接入所有主流AI模型的能力。

**BlueEagle AI Gateway** is a unified API gateway for the world's leading AI models, providing one-stop access to all mainstream AI models.

> 💡 **核心亮点**：充值比例 **1:1**（充1元 = 1美元官方额度），消耗倍率仅 **0.09x**（官方价格的9%），使用100%原生官方号池，零代码迁移。

> 💡 **Key Highlight**: **1:1** recharge ratio (¥1 = $1 official credit), only **0.09x** consumption rate (9% of official pricing), 100% native official account pool, zero-code migration.

---

## ✨ 核心优势 / Core Advantages

| 优势 / Advantage | 详情 / Details |
|:---|:---|
| 💰 **0.09x 超低倍率** | 仅为官方定价的 **9%**，极致性价比。GPT-4o 每百万Token仅需约 $0.36 / Only **9%** of official pricing. GPT-4o ~$0.36 per 1M tokens |
| 💎 **1:1 充值比例** | 充1元人民币 = 1美元官方额度，无汇率损耗 / ¥1 CNY = $1 USD official credit, no exchange loss |
| 🏆 **100% 原生官方号池** | 无掺假、无共享、无二次中转，品质有保障 / No fake accounts, no sharing, no relay. Pure official quality |
| 🎁 **免费测试** | 注册即送测试额度，零风险体验 / Free trial credits on registration, risk-free experience |
| ⚡ **智能负载均衡** | 多账号智能调度 + 毫秒级自动故障切换 / Multi-account load balancing + millisecond-level failover |
| 🔌 **零代码迁移** | 完全兼容 OpenAI 接口规范，改一行 base_url 即可 / Fully OpenAI-compatible, just change one `base_url` |
| ♾️ **额度永久有效** | 按量计费，用多少付多少，余额永不清零 / Pay-as-you-go, credits never expire |

---

## 📋 支持模型列表 / Supported Models

| 模型系列 / Model Family | 支持模型 / Supported Models | 状态 / Status |
|:---|:---|:---:|
| **OpenAI GPT** | GPT-4o, GPT-4o-mini, GPT-4-Turbo, GPT-4, GPT-3.5-Turbo, o1, o1-mini, o3-mini | ✅ 已支持 |
| **Anthropic Claude** | Claude 4 Sonnet, Claude 4 Opus, Claude 3.5 Sonnet, Claude 3.5 Haiku, Claude 3 Opus, Claude 3 Sonnet | ✅ 已支持 |
| **Google Gemini** | Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 2.0 Flash, Gemini 1.5 Pro, Gemini 1.5 Flash | ✅ 已支持 |
| **Antigravity** | Antigravity 全系列 | ✅ 已支持 |
| **DeepSeek** | DeepSeek-V3, DeepSeek-R1 | 🔜 即将支持 |
| **通义千问 Qwen** | Qwen-Max, Qwen-Plus | 🔜 即将支持 |
| **Meta Llama** | Llama 3, Llama 3.1 | 🔜 即将支持 |

> 📌 持续更新中，更多模型即将上线！/ More models coming soon!

---

## 🚀 快速开始 / Quick Start

### 方式一：curl 调用 / Using curl

```bash
curl https://ahg.codes/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Hello, BlueEagle!"}
    ],
    "stream": true
  }'
```

### 方式二：Python 调用 / Using Python

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello, BlueEagle!"}
    ],
    stream=True
)

for chunk in response:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
```

### 方式三：Node.js 调用 / Using Node.js

```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'YOUR_API_KEY',
  baseURL: 'https://ahg.codes/v1'
});

const stream = await client.chat.completions.create({
  model: 'gpt-4o',
  messages: [
    { role: 'system', content: 'You are a helpful assistant.' },
    { role: 'user', content: 'Hello, BlueEagle!' }
  ],
  stream: true
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content || '');
}
```

> 📖 更多示例请查看 [`examples/`](./examples) 目录 / More examples in [`examples/`](./examples)

---

## 💰 充值与计费说明 / Pricing & Billing

### 计费规则 / Billing Rules

| 项目 / Item | 说明 / Description |
|:---|:---|
| **充值比例** | 1元人民币 = 1美元官方额度 (¥1 CNY = $1 USD) |
| **消耗倍率** | 0.09x（官方价格的9%） |
| **计费方式** | 按量计费 / Pay-as-you-go |
| **额度有效期** | **永久有效，永不清零** / **Never expires** |

### 💡 费用对比示例 / Cost Comparison Example

以 **GPT-4o** 为例（官方定价：输入 $2.5/1M tokens，输出 $10/1M tokens）：

| 使用场景 / Scenario | 官方价格 / Official | 蓝鹰价格 / BlueEagle | 节省 / Savings |
|:---|:---:|:---:|:---:|
| 输入 1M tokens | $2.50 | **$0.225** | **91%** |
| 输出 1M tokens | $10.00 | **$0.90** | **91%** |
| 日常对话 1000次 | ~$5.00 | **~$0.45** | **91%** |

> 🎯 实际消耗 = 官方Token单价 × 0.09 × Token数量 / Actual cost = Official token price × 0.09 × Token count

---

## ⚔️ 竞品对比表 / Competitive Comparison

| 对比维度 / Feature | **蓝鹰AI网关** | 官方直连 | 其他中转站 |
|:---|:---:|:---:|:---:|
| 💰 消耗倍率 | **0.09x** | 1.0x | 0.3x ~ 1.5x |
| 💎 充值比例 | **1:1** | 1:7.2 | 1:5 ~ 1:8 |
| 🏆 号池质量 | **100%原生官方** | 官方 | 参差不齐 |
| ⚡ 故障切换 | **毫秒级自动** | 无 | 多数手动 |
| 🔌 接口兼容 | **OpenAI规范** | 各自不同 | 部分兼容 |
| 🎁 免费测试 | ✅ 注册即送 | ❌ | 部分支持 |
| ♾️ 额度有效期 | **永久** | 按月 | 30~90天 |
| 🌐 支持模型数 | **20+** | 各自独立 | 5~15 |

---

## 📞 联系与支持 / Contact & Support

- 🌐 **官方网站 / Official Website**: [https://ahg.codes](https://ahg.codes)
- 📧 **邮箱 / Email**: support@ahg.codes
- 💬 **注册即送测试额度 / Free trial on registration**: [立即注册 / Sign Up Now](https://ahg.codes)

---

## ⚠️ 免责声明 / Disclaimer

本项目仅提供AI模型API统一接入网关服务。用户需遵守相关AI模型的使用条款和当地法律法规。使用者应自行承担使用本服务所产生的所有风险和责任。

This project provides a unified API gateway service for AI models. Users must comply with the terms of service of the respective AI models and local laws and regulations. Users assume all risks and responsibilities associated with the use of this service.

---

<div align="center">

**Made with ❤️ by BlueEagle Team**

[⭐ Star this repo if you find it helpful!](https://github.com/your-username/BlueEagle-AI-Gateway)

</div>
