from typing import Dict, List, Tuple
from prompts import load_prompt, render_prompt
from llm import call_ollama
from config import AGENTS
import re
from tools import google_web_search, read_weppage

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

    # deep research 패턴
    conversation_history = f"분석할 아이디어 : \n{idea_for_eval}"
    prompt = render_prompt(tmpl, idea=conversation_history)
    
    print(f"\n▶ [{role_name}] 실행 중...\n")

    for _ in range(3) :
        # 1. AI에게 요청
        raw_response = call_ollama(prompt)

        # 2. Ai 패턴에서 [SEARCH [키워드]] 패턴 찾기
        search_match = re.search(r'\[SEARCH: "([^"]+)"\]', raw_response)
        read_match = re.search(r'\[READ: "([^"]+)"\]', raw_response)

        tool_used = False
        tool_result = ""

        # 3. 도구 사용이 필요하면 도구 실행
        if search_match:
            tool_used = True
            search_query = search_match.group(1)
            tool_result = google_web_search(query = search_query)
        # 4. 웹페이지 읽기 도구 사용
        elif read_match:
            tool_used = True
            url_to_read = read_match.group(1)
            tool_result = read_weppage(url = url_to_read)

        if not tool_used:
            print(f"   - [{role_name}] 도구 사용이 필요하지 않아 최종 응답을 반환합니다.")
            return raw_response
        
        # 5. 검색 결과를 포함하여 다시 AI에게 요청
        conversation_history += f"\n\nAI의 이전 응답:\n{raw_response}\n\n웹 검색 결과:\n{tool_result}"
        prompt = render_prompt(tmpl, idea=conversation_history)
    
    final_response = call_ollama(prompt)
    return final_response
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