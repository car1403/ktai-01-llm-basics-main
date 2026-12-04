# chat.py

from ollama_api import ask_ollama

MODEL = "hf.co/LGAI-EXAONE/EXAONE-4.0-1.2B-GGUF:Q4_K_M"

def chat():
    while True:
        question = input("문의:")
        if question.lower().strip() in ["exit", "quit"]:
            print("종료합니다.")
            break
        INSTRUCTION = "너는 친절한 한국 상담사야"
        prompt = f"{INSTRUCTION} 다음 질문에 대해 한국어도 답변해줘  \n 질문: {question}"
        response = ask_ollama(MODEL, prompt)
        print(f"문의: {question}")
        print(f"답변: {response}")

if __name__ == "__main__":
    chat()