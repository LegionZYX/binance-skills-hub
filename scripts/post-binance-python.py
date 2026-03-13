# -*- coding: utf-8 -*-
"""
Binance Square Post Script - Python Version
Ensures UTF-8 encoding for Chinese character support.
"""

import requests
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Configuration - Replace with your API key
API_KEY = "YOUR_API_KEY_HERE"
API_ENDPOINT = "https://www.binance.com/bapi/composite/v1/public/pgc/openApi/content/add"

CONTENT = """AI 快讯：GPT-5 发布，性能提升 30%

核心：OpenAI 发布新一代模型

变化：
推理能力显著增强
多模态处理更快
API 价格下调 20%

Web3 影响：
AI 项目可能会有一波炒作，但别追高

个人分析：
说句大实话，30% 的提升听着挺多，但实际用起来可能感觉没那么明显。

投资风险提示：
这是真突破还是炒作？常规升级，别太兴奋
我的建议：相关 AI 代币可能会炒作，但别追高

原文链接：https://openai.com/blog/...
"""

def post_to_square(content):
    headers = {
        "Content-Type": "application/json; charset=utf-8",
        "X-Square-OpenAPI-Key": API_KEY,
        "clienttype": "binanceSkill"
    }
    body = {"bodyTextOnly": content}
    try:
        response = requests.post(API_ENDPOINT, json=body, headers=headers)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"success": False, "error": str(e)}

if __name__ == "__main__":
    print("Posting to Binance Square...")
    result = post_to_square(CONTENT)
    if result.get("success") or result.get("code") == "000000":
        post_id = result["data"]["id"]
        print(f"[SUCCESS] Post ID: {post_id}")
        print(f"URL: https://www.binance.com/square/post/{post_id}")
    else:
        print(f"[FAILED] {result}")