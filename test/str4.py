# text = "오늘 밥 뭐 먹지"
# text = "오늘 날씨 좋은데"
text = "고객의 답변을 분석해보니 부정적인 감정을 가지고 있어요"

if any(keyword in text for keyword in ["부정", "부정적", "negative"]):
    print("부정")
elif any(keyword in text for keyword in ["긍정", "긍정적", "positive"]):
    print("긍정")
else:
    print("나도 모르겠어")