#!/bin/bash
# ============================================
# BlueEagle AI Gateway - curl 调用示例
# 蓝鹰AI网关 curl 示例代码
#
# 使用前请替换 YOUR_API_KEY 为你的实际API密钥
# Please replace YOUR_API_KEY with your actual API key
# ============================================

API_KEY="YOUR_API_KEY"
BASE_URL="https://ahg.codes/v1"

echo "🦅 BlueEagle AI Gateway - curl Examples"
echo "========================================"

# ============================================
# 示例1：基础对话 / Basic Chat (GPT-4o)
# ============================================
echo -e "\n📋 示例1：GPT-4o 基础对话"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Hello, BlueEagle!"}
    ]
  }' | python3 -m json.tool 2>/dev/null || echo "(请安装jq或python3以格式化输出)"

# ============================================
# 示例2：流式输出 / Streaming
# ============================================
echo -e "\n📋 示例2：GPT-4o 流式输出"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "用一句话描述蓝鹰AI网关。"}
    ],
    "stream": true
  }'

# ============================================
# 示例3：Claude 4 Sonnet
# ============================================
echo -e "\n\n📋 示例3：Claude 4 Sonnet 对话"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "claude-4-sonnet",
    "messages": [
      {"role": "user", "content": "What is the advantage of using an AI gateway?"}
    ]
  }' | python3 -m json.tool 2>/dev/null

# ============================================
# 示例4：Gemini 2.5 Pro
# ============================================
echo -e "\n📋 示例4：Gemini 2.5 Pro 对话"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gemini-2.5-pro",
    "messages": [
      {"role": "user", "content": "Explain quantum computing in simple terms."}
    ]
  }' | python3 -m json.tool 2>/dev/null

# ============================================
# 示例5：查看模型列表 / List Models
# ============================================
echo -e "\n📋 示例5：查看可用模型列表"
curl -s "${BASE_URL}/models" \
  -H "Authorization: Bearer ${API_KEY}" | python3 -m json.tool 2>/dev/null

echo -e "\n✅ 所有示例执行完毕 / All examples completed"
