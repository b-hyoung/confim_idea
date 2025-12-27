from typing import Dict, List, Tuple
from prompts import load_prompt, render_prompt
from llm import call_ollama
from config import AGENTS

# ---------------------------
# 사용자가 입력한 아이디어에서 명확한 답변을 위한 추가 질문 요청
def run_clarifier(raw_idea: str) -> str:
    tmpl = load_prompt("clarifier.txt")
    prompt = render_prompt(tmpl, idea=raw_idea)
    return call_ollama(prompt)

# ---------------------------
# 사용자의 입력 아이디어를 정리해 평가하기 좋게 만들어놓은 요약본
def run_refiner(raw_idea: str, clarifier_output: str, qa_text: str) -> str:
    tmpl = load_prompt("refiner.txt")
    prompt = render_prompt(tmpl, idea=raw_idea, clarifier=clarifier_output, qa=qa_text)
    return call_ollama(prompt)

# ---------------------------
# "비판가", "현실가", "창의가", "비즈니스 모델러" 등 선택한 에이전트 실행
def run_single_agent(agent_key: str, idea_for_eval: str) -> str:
    role_name, prompt_file = AGENTS[agent_key]
    tmpl = load_prompt(prompt_file)
    prompt = render_prompt(tmpl, idea=idea_for_eval)
    print(f"\n▶ [{role_name}] 실행 중...\n")
    return call_ollama(prompt)
# ---------------------------
# 앞서 실행된 에이전트들의 평가를 종합하여 판단
def run_judge(idea_for_eval: str, agent_outputs: List[Tuple[str, str]]) -> str:
    # agent_outputs: [(role_name, output), ...]
    blocks = []
    for role, out in agent_outputs:
        blocks.append(f"[{role}]\n{out.strip()}")
    joined = "\n\n".join(blocks)

    tmpl = load_prompt("judge.txt")
    prompt = render_prompt(tmpl, idea=idea_for_eval, analyses=joined)
    print("\n▶ [심판] 종합 판단 중...\n")
    return call_ollama(prompt)