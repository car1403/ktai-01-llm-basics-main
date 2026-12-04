# chat.py

from ollama_api import ask_ollama
from gpt_api import call_model
import json

MODEL = "hf.co/LGAI-EXAONE/EXAONE-4.0-1.2B-GGUF:Q4_K_M"
record = []


def set_record(question, response):
    record.append({"question": question, "answer": response})

def chat():
    while True:
        question = input("문의:")
        if question.lower().strip() in ["exit", "quit"]:
            print("종료합니다.")
            break
        INSTRUCTION = "너는 친절한 한국어 선생님이야"
        history = "이전 대화 내용: " + json.dumps(record, ensure_ascii=False)
        prompt = f"{INSTRUCTION} 다음 질문에 대해 한국어로 2줄로 답변해줘  \n 질문: {question} \n {history}"
        # response = ask_ollama(MODEL, prompt)
        response = call_model(prompt)
        print(f"문의: {question}")
        print(f"답변: {response}")
        set_record(question, response)

if __name__ == "__main__":
    chat()