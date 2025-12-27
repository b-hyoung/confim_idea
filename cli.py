from typing import Dict, List, Optional
from config import MODEL
from cli import (
    print_menu,
    handle_idea_input,
    handle_clarifier,
    handle_refiner,
    handle_single_agent,
    handle_full_evaluation,
    handle_show_status
)

def main():
    # state
    state: Dict[str, Optional[str]] = {
        "raw_idea": None,
        "clarifier_output": None,
        "refined_idea": None,
        "qa_text": None,
    }

    print("=== 아이디어 AtoA (Ollama 기반) ===")
    print(f"- 모델: {MODEL}")
    print("- Ollama가 실행 중이어야 합니다. (예: ollama run gpt-oss:20b)\n")

    while True:
        print_menu(state)
        choice = input("메뉴 선택: ").strip()

        if choice == "1":
            handle_idea_input(state)
        elif choice == "2":
            handle_clarifier(state)
        elif choice == "3":
            handle_refiner(state)
        elif choice == "4":
            handle_single_agent(state)
        elif choice == "5":
            handle_full_evaluation(state)
        elif choice == "9":
            handle_show_status(state)
        elif choice == "0":
            print("프로그램을 종료합니다.")
            break
        else:
            print("잘못된 선택입니다. 다시 시도하세요.")

def input_multiline(prompt_msg: str, end_token: str = "END" ) -> str:
    print(prompt_msg)
    print(f"(여러 줄 입력 가능. 끝내려면 마지막 줄에 '{end_token}'만 입력)")
    lines: List[str] = []
    while True:
        line = input()
        if line.strip() == end_token:
            break
        lines.append(line)
    return "\n".join(lines).strip()
def extract_questions(clarifier_output: str, max_q: int = 12) -> List[str]:
    # Clarifier 출력에서 Q 라인을 뽑아냄
    # 허용 예: "- Q1. ...", "Q1. ...", "-Q1. ..."
    qs: List[str] = []
    for raw in clarifier_output.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("-"):
            line = line[1:].strip()

        if line.startswith("Q") and "." in line[:6]:
            # 예: Q1. ~
            qs.append(line)
        if len(qs) >= max_q:
            break
    return qs
def print_menu(state: Dict):
    print("\n==============================")
    print(" 아이디어 AtoA (CLI 메뉴)")
    print("==============================")
    print("1. 아이디어 입력/수정 (자유서술)")
    print("2. 아이디어 정제(Clarifier) 실행: 요약 + 부족정보 + 질문")
    print("3. 질문 답변 후 정리본 생성(Refiner): 평가용 요약본 만들기")
    print("4. 단일 에이전트 실행 (비판/현실/창의/비즈니스)")
    print("5. 전체 평가 (4에이전트 + 심판)")
    print("9. 현재 상태 보기")
    print("0. 종료")
    print("==============================")
    print(f"현재 아이디어: {'있음' if state.get('raw_idea') else '없음'} | "
          f"정제 결과: {'있음' if state.get('clarifier_output') else '없음'} | "
          f"정리본: {'있음' if state.get('refined_idea') else '없음'}")
    print("==============================\n")