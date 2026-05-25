/**
 * BlueEagle AI Gateway - Node.js 调用示例
 * 蓝鹰AI网关 Node.js 示例代码
 *
 * 支持模型：GPT-4o, Claude 4 Sonnet, Gemini 2.5 Pro 等
 * Base URL: https://ahg.codes/v1
 */

import OpenAI from 'openai';

// ============================================
// 配置 / Configuration
// ============================================
const API_KEY = 'YOUR_API_KEY'; // 替换为你的API密钥 / Replace with your API key
const BASE_URL = 'https://ahg.codes/v1';

// 初始化客户端 / Initialize client
const client = new OpenAI({ apiKey: API_KEY, baseURL: BASE_URL });


// ============================================
// 示例1：基础对话 / Basic Chat
// ============================================
async function basicChat() {
  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: '你好，请介绍一下蓝鹰AI网关的核心优势。' }
    ]
  });
  console.log('回复 / Response:', response.choices[0].message.content);
  console.log('Token消耗 / Token usage:', response.usage);
}


// ============================================
// 示例2：流式输出 / Streaming
// ============================================
async function streamingChat() {
  process.stdout.write('流式输出 / Streaming: ');
  const stream = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'user', content: '用一句话描述蓝鹰AI网关。' }
    ],
    stream: true
  });
  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content || '';
    process.stdout.write(content);
  }
  console.log();
}


// ============================================
// 示例3：Claude 模型调用 / Claude Model
// ============================================
async function claudeChat() {
  const response = await client.chat.completions.create({
    model: 'claude-4-sonnet',
    messages: [
      { role: 'user', content: 'What is the advantage of using an AI gateway?' }
    ]
  });
  console.log('Claude回复 / Claude Response:', response.choices[0].message.content);
}


// ============================================
// 示例4：Gemini 模型调用 / Gemini Model
// ============================================
async function geminiChat() {
  const response = await client.chat.completions.create({
    model: 'gemini-2.5-pro',
    messages: [
      { role: 'user', content: 'Explain quantum computing in simple terms.' }
    ]
  });
  console.log('Gemini回复 / Gemini Response:', response.choices[0].message.content);
}


// ============================================
// 运行示例 / Run examples
// ============================================
console.log('='.repeat(50));
console.log('🦅 BlueEagle AI Gateway - Node.js Examples');
console.log('='.repeat(50));

(async () => {
  await basicChat();
  console.log('-'.repeat(50));
  await streamingChat();
})();
