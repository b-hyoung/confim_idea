import requests
from config import OLLAMA_URL , MODEL, TIMEOUT_SEC, PROMPTS_DIR, AGENTS

def call_ollama(prompt: str) -> str:
    try:
        res = requests.post(
            OLLAMA_URL,
            json={"model": MODEL, "prompt": prompt, "stream": False},
            timeout=TIMEOUT_SEC,
        )
        res.raise_for_status()
        data = res.json()
        if "response" not in data:
            return f"[오류] 응답에 'response' 키가 없습니다: {data}"
        return data["response"]
    except requests.exceptions.ConnectionError:
        return "[오류] Ollama 서버에 연결할 수 없습니다. Ollama가 실행 중인지 확인하세요. (기본: http://localhost:11434)"
    except requests.exceptions.Timeout:
        return "[오류] 요청이 시간 초과되었습니다. 모델이 무겁거나 PC가 바쁠 수 있습니다."
    except Exception as e:
        return f"[오류] 알 수 없는 오류: {e}"