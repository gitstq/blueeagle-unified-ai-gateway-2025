"""
BlueEagle AI Gateway - Python 调用示例
蓝鹰AI网关 Python 示例代码

支持模型：GPT-4o, Claude 4 Sonnet, Gemini 2.5 Pro 等
Base URL: https://ahg.codes/v1
"""

from openai import OpenAI

# ============================================
# 配置 / Configuration
# ============================================
API_KEY = "YOUR_API_KEY"  # 替换为你的API密钥 / Replace with your API key
BASE_URL = "https://ahg.codes/v1"

# 初始化客户端 / Initialize client
client = OpenAI(api_key=API_KEY, base_url=BASE_URL)


# ============================================
# 示例1：基础对话 / Basic Chat
# ============================================
def basic_chat():
    """基础对话示例"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "你好，请介绍一下蓝鹰AI网关的核心优势。"}
        ]
    )
    print("回复 / Response:", response.choices[0].message.content)
    print("Token消耗 / Token usage:", response.usage)


# ============================================
# 示例2：流式输出 / Streaming
# ============================================
def streaming_chat():
    """流式输出示例"""
    print("流式输出 / Streaming: ", end="", flush=True)
    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": "用一句话描述蓝鹰AI网关。"}
        ],
        stream=True
    )
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()


# ============================================
# 示例3：Claude 模型调用 / Claude Model
# ============================================
def claude_chat():
    """Claude模型调用示例"""
    response = client.chat.completions.create(
        model="claude-4-sonnet",
        messages=[
            {"role": "user", "content": "What is the advantage of using an AI gateway?"}
        ]
    )
    print("Claude回复 / Claude Response:", response.choices[0].message.content)


# ============================================
# 示例4：Gemini 模型调用 / Gemini Model
# ============================================
def gemini_chat():
    """Gemini模型调用示例"""
    response = client.chat.completions.create(
        model="gemini-2.5-pro",
        messages=[
            {"role": "user", "content": "Explain quantum computing in simple terms."}
        ]
    )
    print("Gemini回复 / Gemini Response:", response.choices[0].message.content)


# ============================================
# 示例5：多轮对话 / Multi-turn Conversation
# ============================================
def multi_turn_chat():
    """多轮对话示例"""
    messages = [
        {"role": "system", "content": "你是一个专业的AI技术顾问。"},
        {"role": "user", "content": "我想了解API网关的工作原理。"},
        {"role": "assistant", "content": "API网关是一个服务器，作为API请求的入口点..."},
        {"role": "user", "content": "那蓝鹰AI网关有什么特别之处？"}
    ]
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages
    )
    print("多轮对话回复 / Multi-turn Response:", response.choices[0].message.content)


if __name__ == "__main__":
    print("=" * 50)
    print("🦅 BlueEagle AI Gateway - Python Examples")
    print("=" * 50)

    # 运行示例 / Run examples
    basic_chat()
    print("-" * 50)
    streaming_chat()
