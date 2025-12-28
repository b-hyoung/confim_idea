from typing import Dict, Optional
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
        

if __name__ == "__main__":
    main()
