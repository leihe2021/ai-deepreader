import requests
from config import MINIMAX_API_KEY, MINIMAX_BASE_URL, MODEL_NAME


def minimax_chat(prompt: str, temperature: float = 0.3, max_tokens: int = 1500) -> str:
    """
    调用 MiniMax-M2 模型进行对话

    Args:
        prompt: 用户输入的提示词
        temperature: 温度参数，控制输出随机性 (默认 0.3)
        max_tokens: 最大生成token数 (默认 1500)

    Returns:
        模型生成的回复内容

    Raises:
        ValueError: 当 API Key 未配置时
        requests.RequestException: 当 API 请求失败时
    """
    if not MINIMAX_API_KEY:
        raise ValueError("未设置 MINIMAX_API_KEY 环境变量")

    headers = {
        "Authorization": f"Bearer {MINIMAX_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": temperature,
        "max_tokens": max_tokens
    }

    try:
        resp = requests.post(
            MINIMAX_BASE_URL,
            headers=headers,
            json=payload,
            timeout=120
        )
        resp.raise_for_status()
        data = resp.json()
        return data["choices"][0]["message"]["content"]
    except requests.RequestException as e:
        raise requests.RequestException(f"API 请求失败: {e}")
    except KeyError as e:
        raise ValueError(f"API 响应格式错误: {e}")


if __name__ == "__main__":
    print(minimax_chat("请用一句话解释肿瘤免疫代谢研究的临床转化意义？"))