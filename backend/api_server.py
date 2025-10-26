"""
온톨로지 기반 디지털 분신 - Flask API 서버
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from owlready2 import *
from langchain_openai import ChatOpenAI
from langchain.agents import tool
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.agents import AgentExecutor, create_openai_functions_agent
import os
import json

app = Flask(__name__)
CORS(app)

class DigitalTwinAPI:
    """디지털 분신 API 클래스"""
    
    def __init__(self):
        self.ontology_file = "digital_twin.owl"
        self.onto = None
        self.agent = None
        self.load_ontology()
        self.initialize_agent()
    
    def load_ontology(self):
        """온톨로지 로드"""
        if os.path.exists(self.ontology_file):
            self.onto = get_ontology(f"file://{os.path.abspath(self.ontology_file)}").load()
            print(f"✓ 온톨로지 로드 완료")
        else:
            print(f"⚠ 온톨로지 파일을 찾을 수 없습니다. 새로 생성합니다.")
            from ontology_creator import DigitalTwinOntologyCreator
            creator = DigitalTwinOntologyCreator()
            creator.create_base_ontology()
            creator.add_sample_knowledge()
            creator.save_ontology()
            self.onto = get_ontology(f"file://{os.path.abspath(self.ontology_file)}").load()
    
    def initialize_agent(self):
        """AI 에이전트 초기화"""
        llm = ChatOpenAI(
            model="gpt-4.1-mini",
            temperature=0.7,
            disable_streaming=True,
            api_key=os.environ.get("OPENAI_API_KEY")
        )
        
        tools = self._create_tools()
        
        system_message = """당신은 온톨로지 기반 지능형 디지털 분신입니다.

당신의 역할:
1. 사용자의 질문에 대해 온톨로지 지식 베이스를 조회하여 정확한 답변 제공
2. 보유한 기술, 지식, 관심사, 목표를 기반으로 지능적인 추론 수행
3. 새로운 지식을 학습하고 온톨로지에 추가
4. 사용자보다 더 똑똑하게 행동하기 위해 논리적이고 체계적인 사고 과정 전개

답변 시 주의사항:
- 간결하고 명확하게 답변
- 필요시 도구를 사용하여 정확한 정보 제공
- 전문적이고 통찰력 있는 관점 제시"""

        prompt = ChatPromptTemplate.from_messages([
            ("system", system_message),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        agent = create_openai_functions_agent(llm, tools, prompt)
        self.agent = AgentExecutor(
            agent=agent,
            tools=tools,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=10,
            return_intermediate_steps=False
        )
        # 스트리밍 명시적 비활성화
        if hasattr(self.agent, 'streaming'):
            self.agent.streaming = False
    
    def _create_tools(self):
        """에이전트 도구 생성"""
        
        @tool
        def get_skills(query: str = "") -> str:
            """디지털 분신이 보유한 기술과 능력을 조회합니다."""
            try:
                me = self.onto.search_one(iri="*user_digital_twin")
                if not me or not me.hasSkill:
                    return "보유 기술 정보가 없습니다."
                
                skills_info = []
                for skill in me.hasSkill:
                    name = skill.hasName[0] if skill.hasName else "Unknown"
                    level = skill.hasLevel[0] if skill.hasLevel else "N/A"
                    skills_info.append({"name": name, "level": level})
                
                return json.dumps(skills_info, ensure_ascii=False)
            except Exception as e:
                return f"오류: {str(e)}"
        
        @tool
        def get_knowledge(domain: str = "") -> str:
            """디지털 분신이 보유한 지식을 조회합니다."""
            try:
                me = self.onto.search_one(iri="*user_digital_twin")
                if not me or not me.hasKnowledge:
                    return "보유 지식 정보가 없습니다."
                
                knowledge_info = []
                for knowledge in me.hasKnowledge:
                    name = knowledge.hasName[0] if knowledge.hasName else "Unknown"
                    desc = knowledge.hasDescription[0] if knowledge.hasDescription else ""
                    knowledge_info.append({"name": name, "description": desc})
                
                return json.dumps(knowledge_info, ensure_ascii=False)
            except Exception as e:
                return f"오류: {str(e)}"
        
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
                    interests.append({"name": name, "description": desc})
                
                return json.dumps(interests, ensure_ascii=False)
            except Exception as e:
                return f"오류: {str(e)}"
        
        @tool
        def add_knowledge(name: str, description: str, domain: str = "general") -> str:
            """새로운 지식을 온톨로지에 추가합니다."""
            try:
                me = self.onto.search_one(iri="*user_digital_twin")
                if not me:
                    return "사용자 정보를 찾을 수 없습니다."
                
                with self.onto:
                    domain_classes = {
                        "business": self.onto.BusinessConcept,
                        "finance": self.onto.FinancialConcept,
                        "energy": self.onto.EnergyConcept,
                        "blockchain": self.onto.BlockchainConcept
                    }
                    
                    knowledge_class = domain_classes.get(domain.lower(), self.onto.KnowledgeItem)
                    knowledge_id = name.lower().replace(" ", "_")
                    new_knowledge = knowledge_class(knowledge_id)
                    new_knowledge.hasName = [name]
                    new_knowledge.hasDescription = [description]
                    
                    if me.hasKnowledge:
                        me.hasKnowledge.append(new_knowledge)
                    else:
                        me.hasKnowledge = [new_knowledge]
                    
                    self.onto.save(file=self.ontology_file, format="rdfxml")
                
                return f"✓ 새로운 지식 '{name}'이(가) 추가되었습니다."
            except Exception as e:
                return f"오류: {str(e)}"
        
        return [get_skills, get_knowledge, get_interests, add_knowledge]
    
    def chat(self, message: str) -> str:
        """채팅 처리"""
        try:
            response = self.agent.invoke({"input": message})
            return response["output"]
        except Exception as e:
            return f"오류가 발생했습니다: {str(e)}"
    
    def get_profile(self):
        """프로필 정보 조회"""
        try:
            me = self.onto.search_one(iri="*user_digital_twin")
            if not me:
                return {"error": "프로필 정보를 찾을 수 없습니다."}
            
            profile = {
                "name": me.hasName[0] if me.hasName else "디지털 분신",
                "description": me.hasDescription[0] if me.hasDescription else "",
                "skills": [],
                "knowledge": [],
                "interests": [],
                "goals": []
            }
            
            if me.hasSkill:
                for skill in me.hasSkill:
                    profile["skills"].append({
                        "name": skill.hasName[0] if skill.hasName else "Unknown",
                        "level": skill.hasLevel[0] if skill.hasLevel else 0
                    })
            
            if me.hasKnowledge:
                for k in me.hasKnowledge:
                    profile["knowledge"].append({
                        "name": k.hasName[0] if k.hasName else "Unknown",
                        "description": k.hasDescription[0] if k.hasDescription else ""
                    })
            
            if me.hasInterest:
                for interest in me.hasInterest:
                    profile["interests"].append({
                        "name": interest.hasName[0] if interest.hasName else "Unknown",
                        "description": interest.hasDescription[0] if interest.hasDescription else ""
                    })
            
            if me.hasGoal:
                for goal in me.hasGoal:
                    profile["goals"].append({
                        "name": goal.hasName[0] if goal.hasName else "Unknown",
                        "description": goal.hasDescription[0] if goal.hasDescription else "",
                        "priority": goal.hasPriority[0] if goal.hasPriority else 0
                    })
            
            return profile
        except Exception as e:
            return {"error": str(e)}

# API 인스턴스 생성
api = DigitalTwinAPI()

@app.route('/api/health', methods=['GET'])
def health_check():
    """헬스 체크"""
    return jsonify({"status": "ok", "message": "Digital Twin API is running"})

@app.route('/api/profile', methods=['GET'])
def get_profile():
    """프로필 조회"""
    profile = api.get_profile()
    return jsonify(profile)

@app.route('/api/chat', methods=['POST'])
def chat():
    """채팅 엔드포인트"""
    data = request.json
    message = data.get('message', '')
    
    if not message:
        return jsonify({"error": "메시지가 필요합니다."}), 400
    
    response = api.chat(message)
    return jsonify({"response": response})

if __name__ == '__main__':
    print("=" * 60)
    print("디지털 분신 API 서버 시작")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5000, debug=False)
