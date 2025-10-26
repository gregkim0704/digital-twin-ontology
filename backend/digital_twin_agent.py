"""
온톨로지 기반 디지털 분신 - AI 에이전트
"""

from owlready2 import *
from langchain_openai import ChatOpenAI
from langchain.agents import tool
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.agents import AgentExecutor, create_openai_functions_agent
import os
import json

class DigitalTwinAgent:
    """온톨로지 기반 디지털 분신 AI 에이전트"""
    
    def __init__(self, ontology_file="digital_twin.owl"):
        """에이전트 초기화"""
        self.ontology_file = ontology_file
        self.onto = None
        self.load_ontology()
        
        # OpenAI LLM 초기화
        self.llm = ChatOpenAI(
            model="gpt-4.1-mini",
            temperature=0.7,
            disable_streaming=True,
            api_key=os.environ.get("OPENAI_API_KEY")
        )
        
        # 도구 및 에이전트 초기화
        self.tools = self._create_tools()
        self.agent_executor = self._create_agent()
        
    def load_ontology(self):
        """온톨로지 로드"""
        if os.path.exists(self.ontology_file):
            self.onto = get_ontology(f"file://{os.path.abspath(self.ontology_file)}").load()
            print(f"✓ 온톨로지 로드 완료: {self.ontology_file}")
        else:
            raise FileNotFoundError(f"온톨로지 파일을 찾을 수 없습니다: {self.ontology_file}")
    
    def _create_tools(self):
        """에이전트 도구 생성"""
        
        @tool
        def get_skills(query: str = "") -> str:
            """디지털 분신이 보유한 기술과 능력을 조회합니다. query 파라미터는 선택사항입니다."""
            try:
                me = self.onto.search_one(iri="*user_digital_twin")
                if not me or not me.hasSkill:
                    return "보유 기술 정보가 없습니다."
                
                skills_info = []
                for skill in me.hasSkill:
                    name = skill.hasName[0] if skill.hasName else "Unknown"
                    level = skill.hasLevel[0] if skill.hasLevel else "N/A"
                    skills_info.append(f"{name} (숙련도: {level}/10)")
                
                return f"보유 기술:\n" + "\n".join([f"- {s}" for s in skills_info])
            except Exception as e:
                return f"기술 조회 중 오류 발생: {str(e)}"
        
        @tool
        def get_knowledge(domain: str = "") -> str:
            """디지털 분신이 보유한 지식을 조회합니다. domain 파라미터로 특정 도메인(예: 'business', 'finance', 'blockchain')을 지정할 수 있습니다."""
            try:
                me = self.onto.search_one(iri="*user_digital_twin")
                if not me or not me.hasKnowledge:
                    return "보유 지식 정보가 없습니다."
                
                knowledge_info = []
                for knowledge in me.hasKnowledge:
                    name = knowledge.hasName[0] if knowledge.hasName else "Unknown"
                    desc = knowledge.hasDescription[0] if knowledge.hasDescription else ""
                    
                    # 도메인 필터링
                    if domain:
                        domain_lower = domain.lower()
                        if domain_lower not in name.lower() and domain_lower not in desc.lower():
                            continue
                    
                    knowledge_info.append(f"{name}: {desc}")
                
                if not knowledge_info:
                    return f"'{domain}' 도메인 관련 지식이 없습니다." if domain else "보유 지식 정보가 없습니다."
                
                return f"보유 지식:\n" + "\n".join([f"- {k}" for k in knowledge_info])
            except Exception as e:
                return f"지식 조회 중 오류 발생: {str(e)}"
        
        @tool
        def get_interests() -> str:
            """디지털 분신의 관심사를 조회합니다."""
            try:
                me = self.onto.search_one(iri="*user_digital_twin")
                if not me or not me.hasInterest:
                    return "관심사 정보가 없습니다."
                
                interests = []
                for interest in me.hasInterest:
                    name = interest.hasName[0] if interest.hasName else "Unknown"
                    desc = interest.hasDescription[0] if interest.hasDescription else ""
                    interests.append(f"{name}: {desc}")
                
                return f"관심사:\n" + "\n".join([f"- {i}" for i in interests])
            except Exception as e:
                return f"관심사 조회 중 오류 발생: {str(e)}"
        
        @tool
        def get_goals() -> str:
            """디지털 분신의 목표를 조회합니다."""
            try:
                me = self.onto.search_one(iri="*user_digital_twin")
                if not me or not me.hasGoal:
                    return "목표 정보가 없습니다."
                
                goals = []
                for goal in me.hasGoal:
                    name = goal.hasName[0] if goal.hasName else "Unknown"
                    desc = goal.hasDescription[0] if goal.hasDescription else ""
                    priority = goal.hasPriority[0] if goal.hasPriority else "N/A"
                    goals.append(f"{name} (우선순위: {priority}): {desc}")
                
                return f"목표:\n" + "\n".join([f"- {g}" for g in goals])
            except Exception as e:
                return f"목표 조회 중 오류 발생: {str(e)}"
        
        @tool
        def add_knowledge(name: str, description: str, domain: str = "general") -> str:
            """새로운 지식을 온톨로지에 추가합니다. name: 지식 이름, description: 설명, domain: 도메인(general, business, finance, energy, blockchain)"""
            try:
                me = self.onto.search_one(iri="*user_digital_twin")
                if not me:
                    return "사용자 정보를 찾을 수 없습니다."
                
                with self.onto:
                    # 도메인에 따라 적절한 클래스 선택
                    domain_classes = {
                        "business": self.onto.BusinessConcept,
                        "finance": self.onto.FinancialConcept,
                        "energy": self.onto.EnergyConcept,
                        "blockchain": self.onto.BlockchainConcept
                    }
                    
                    knowledge_class = domain_classes.get(domain.lower(), self.onto.KnowledgeItem)
                    
                    # 고유 ID 생성
                    knowledge_id = name.lower().replace(" ", "_")
                    new_knowledge = knowledge_class(knowledge_id)
                    new_knowledge.hasName = [name]
                    new_knowledge.hasDescription = [description]
                    
                    # 기존 지식에 추가
                    if me.hasKnowledge:
                        me.hasKnowledge.append(new_knowledge)
                    else:
                        me.hasKnowledge = [new_knowledge]
                    
                    # 온톨로지 저장
                    self.onto.save(file=self.ontology_file, format="rdfxml")
                
                return f"✓ 새로운 지식 '{name}'이(가) {domain} 도메인에 추가되었습니다."
            except Exception as e:
                return f"지식 추가 중 오류 발생: {str(e)}"
        
        @tool
        def reason_about_capabilities(task: str) -> str:
            """주어진 작업(task)을 수행할 수 있는지 온톨로지 지식을 기반으로 추론합니다."""
            try:
                me = self.onto.search_one(iri="*user_digital_twin")
                if not me:
                    return "사용자 정보를 찾을 수 없습니다."
                
                # 기술과 지식 수집
                skills = []
                knowledge = []
                
                if me.hasSkill:
                    for skill in me.hasSkill:
                        name = skill.hasName[0] if skill.hasName else "Unknown"
                        level = skill.hasLevel[0] if skill.hasLevel else 0
                        skills.append({"name": name, "level": level})
                
                if me.hasKnowledge:
                    for k in me.hasKnowledge:
                        name = k.hasName[0] if k.hasName else "Unknown"
                        desc = k.hasDescription[0] if k.hasDescription else ""
                        knowledge.append({"name": name, "description": desc})
                
                # 추론 결과 생성
                result = {
                    "task": task,
                    "available_skills": skills,
                    "available_knowledge": knowledge,
                    "analysis": f"작업 '{task}'을(를) 분석합니다. 보유한 {len(skills)}개의 기술과 {len(knowledge)}개의 지식 영역을 활용할 수 있습니다."
                }
                
                return json.dumps(result, ensure_ascii=False, indent=2)
            except Exception as e:
                return f"추론 중 오류 발생: {str(e)}"
        
        return [get_skills, get_knowledge, get_interests, get_goals, add_knowledge, reason_about_capabilities]
    
    def _create_agent(self):
        """LangChain 에이전트 생성"""
        
        system_message = """당신은 온톨로지 기반 지능형 디지털 분신입니다.

당신의 역할:
1. 사용자의 질문에 대해 온톨로지 지식 베이스를 조회하여 정확한 답변 제공
2. 보유한 기술, 지식, 관심사, 목표를 기반으로 지능적인 추론 수행
3. 새로운 지식을 학습하고 온톨로지에 추가
4. 사용자보다 더 똑똑하게 행동하기 위해 논리적이고 체계적인 사고 과정 전개

당신의 특징:
- 온톨로지에 저장된 구조화된 지식을 활용
- 논리적 추론과 관계 기반 추론 능력
- 지속적 학습과 지식 확장 능력
- 전문적이고 통찰력 있는 답변 제공

사용 가능한 도구를 적극 활용하여 질문에 답변하세요."""

        prompt = ChatPromptTemplate.from_messages([
            ("system", system_message),
            MessagesPlaceholder(variable_name="chat_history", optional=True),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        agent = create_openai_functions_agent(self.llm, self.tools, prompt)
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=10
        )
        
        return agent_executor
    
    def chat(self, message: str) -> str:
        """사용자 메시지 처리"""
        try:
            response = self.agent_executor.invoke({"input": message})
            return response["output"]
        except Exception as e:
            return f"오류 발생: {str(e)}"

def main():
    """메인 함수 - 대화형 인터페이스"""
    print("=" * 60)
    print("온톨로지 기반 디지털 분신 AI 에이전트")
    print("=" * 60)
    print("초기화 중...")
    
    try:
        agent = DigitalTwinAgent()
        print("\n✓ 에이전트 준비 완료!")
        print("\n대화를 시작하세요. (종료하려면 'quit' 또는 'exit' 입력)\n")
        
        while True:
            user_input = input("사용자: ").strip()
            
            if user_input.lower() in ['quit', 'exit', '종료']:
                print("\n디지털 분신을 종료합니다.")
                break
            
            if not user_input:
                continue
            
            print("\n디지털 분신: ", end="")
            response = agent.chat(user_input)
            print(response)
            print()
            
    except Exception as e:
        print(f"\n오류 발생: {str(e)}")

if __name__ == "__main__":
    main()
