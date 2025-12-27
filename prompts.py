# ---------------------------
# Prompt loader / renderer
# ---------------------------
def load_prompt(filename: str) -> str:
    path = PROMPTS_DIR / filename
    return path.read_text(encoding="utf-8")


def render_prompt(template: str, **kwargs) -> str:
    # NOTE: prompt 파일에서는 {idea}, {qa} 같은 플레이스홀더만 사용
    return template.format(**kwargs)