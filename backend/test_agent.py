"""간단한 에이전트 테스트"""

from owlready2 import *
from langchain_openai import ChatOpenAI
import os

# 온톨로지 로드
onto = get_ontology("file:///home/ubuntu/digital_twin/digital_twin.owl").load()
print("✓ 온톨로지 로드 완료")

# LLM 초기화 (스트리밍 없이)
llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0.7,
    streaming=False,
    api_key=os.environ.get("OPENAI_API_KEY")
)
print("✓ LLM 초기화 완료")

# 간단한 테스트
try:
    response = llm.invoke("안녕하세요")
    print(f"✓ 응답: {response.content}")
except Exception as e:
    print(f"✗ 오류: {e}")
