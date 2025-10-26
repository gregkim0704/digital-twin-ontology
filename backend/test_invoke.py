"""Agent invoke 테스트"""

from owlready2 import *
from langchain_openai import ChatOpenAI
from langchain.agents import tool, AgentExecutor, create_openai_functions_agent
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
import os

# 온톨로지 로드
onto = get_ontology("file:///home/ubuntu/digital_twin/digital_twin.owl").load()
print("✓ 온톨로지 로드 완료")

# 간단한 도구 정의
@tool
def test_tool(query: str = "") -> str:
    """테스트 도구"""
    return "테스트 응답입니다"

# LLM 초기화
llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0.7,
    streaming=False,
    api_key=os.environ.get("OPENAI_API_KEY")
)
print("✓ LLM 초기화 완료")

# 프롬프트 생성
prompt = ChatPromptTemplate.from_messages([
    ("system", "당신은 도움이 되는 AI 어시스턴트입니다."),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

# 에이전트 생성
tools = [test_tool]
agent = create_openai_functions_agent(llm, tools, prompt)
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=5,
    return_intermediate_steps=False
)
print("✓ 에이전트 생성 완료")

# 테스트
try:
    print("\n=== 테스트 시작 ===")
    response = agent_executor.invoke({"input": "안녕"})
    print(f"\n✓ 응답: {response['output']}")
except Exception as e:
    print(f"\n✗ 오류: {e}")
    import traceback
    traceback.print_exc()
