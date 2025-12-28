from pathlib import Path

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "gpt-oss:20b"
TIMEOUT_SEC = 300

BASE_DIR = Path(__file__).resolve().parent
PROMPTS_DIR = BASE_DIR / "prompt"

# ---------------------------
# Agents
# ---------------------------
AGENTS = {
    "1": ("비판가", "agent_critic.txt"),
    "2": ("현실가", "agent_realist.txt"),
    "3": ("창의가", "agent_creative.txt"),
    "4": ("비즈니스 모델러", "agent_business.txt"),
}

# ---------------------------
# 기타 설정값들
