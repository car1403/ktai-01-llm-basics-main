from gemini_api import call_gemini


def app():
    "사용자 입력을 받아 Gemini 모델에 전달하고 응답을 출력하는 간단한 애플리케이션입니다."
    while True:
        user_input = input("질문을 입력하세요: ")
        if user_input.lower() in ["exit", "quit"]:
            print("프로그램을 종료합니다.")
            break
        response = call_gemini(user_input)
        print("사용자  질문:", user_input)
        print("Gemini 응답:", response)

if __name__ == "__main__":
    app()