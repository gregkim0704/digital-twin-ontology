"""
온톨로지 기반 디지털 분신 - 지식 온톨로지 생성기
"""

from owlready2 import *
import os

class DigitalTwinOntologyCreator:
    """디지털 트윈 온톨로지를 생성하고 관리하는 클래스"""
    
    def __init__(self, ontology_file="digital_twin.owl"):
        """온톨로지 초기화"""
        self.ontology_file = ontology_file
        self.onto = get_ontology("http://digital-twin.ai/ontology.owl")
        
    def create_base_ontology(self):
        """기본 온톨로지 구조 생성"""
        with self.onto:
            # 1. 기본 클래스 정의
            class Person(Thing):
                """디지털 분신의 주체"""
                pass
            
            class KnowledgeItem(Thing):
                """지식의 기본 단위"""
                pass
            
            class Skill(Thing):
                """개인의 기술/능력"""
                pass
            
            class Experience(Thing):
                """개인의 경험"""
                pass
            
            class Interest(Thing):
                """개인의 관심사"""
                pass
            
            class Goal(Thing):
                """개인의 목표"""
                pass
            
            class Contact(Thing):
                """인맥 정보"""
                pass
            
            # 2. 도메인 특화 클래스 - 기업경영
            class BusinessConcept(KnowledgeItem):
                """비즈니스 관련 개념"""
                pass
            
            class Company(Thing):
                """회사/조직"""
                pass
            
            class BusinessModel(BusinessConcept):
                """비즈니스 모델"""
                pass
            
            class Strategy(BusinessConcept):
                """전략"""
                pass
            
            # 3. 도메인 특화 클래스 - 재무/세무
            class FinancialConcept(KnowledgeItem):
                """재무 관련 개념"""
                pass
            
            class Investment(FinancialConcept):
                """투자"""
                pass
            
            class Asset(FinancialConcept):
                """자산"""
                pass
            
            class Tax(FinancialConcept):
                """세금"""
                pass
            
            # 4. 도메인 특화 클래스 - 신재생에너지
            class EnergyConcept(KnowledgeItem):
                """에너지 관련 개념"""
                pass
            
            class RenewableEnergy(EnergyConcept):
                """신재생에너지"""
                pass
            
            class EnergyTechnology(EnergyConcept):
                """에너지 기술"""
                pass
            
            # 5. 도메인 특화 클래스 - 블록체인
            class BlockchainConcept(KnowledgeItem):
                """블록체인 관련 개념"""
                pass
            
            class Blockchain(BlockchainConcept):
                """블록체인"""
                pass
            
            class SmartContract(BlockchainConcept):
                """스마트 컨트랙트"""
                pass
            
            class Token(BlockchainConcept):
                """토큰"""
                pass
            
            # 6. Object Properties (관계) 정의
            class hasKnowledge(ObjectProperty):
                """개인이 보유한 지식"""
                domain = [Person]
                range = [KnowledgeItem]
            
            class hasSkill(ObjectProperty):
                """개인이 보유한 기술"""
                domain = [Person]
                range = [Skill]
            
            class hasExperience(ObjectProperty):
                """개인의 경험"""
                domain = [Person]
                range = [Experience]
            
            class hasInterest(ObjectProperty):
                """개인의 관심사"""
                domain = [Person]
                range = [Interest]
            
            class hasGoal(ObjectProperty):
                """개인의 목표"""
                domain = [Person]
                range = [Goal]
            
            class knowsPerson(ObjectProperty):
                """인맥 관계"""
                domain = [Person]
                range = [Contact]
            
            class relatedTo(ObjectProperty):
                """지식 간 연관 관계"""
                domain = [KnowledgeItem]
                range = [KnowledgeItem]
                symmetric = True
            
            class worksAt(ObjectProperty):
                """근무처"""
                domain = [Person]
                range = [Company]
            
            # 7. Data Properties (속성) 정의
            class hasName(DataProperty):
                """이름"""
                domain = [Thing]
                range = [str]
            
            class hasDescription(DataProperty):
                """설명"""
                domain = [Thing]
                range = [str]
            
            class hasLevel(DataProperty):
                """수준/레벨 (예: 기술 숙련도)"""
                domain = [Skill]
                range = [int]
            
            class hasYear(DataProperty):
                """연도"""
                domain = [Experience]
                range = [int]
            
            class hasPriority(DataProperty):
                """우선순위"""
                domain = [Goal]
                range = [int]
            
        print("✓ 기본 온톨로지 구조 생성 완료")
        
    def add_sample_knowledge(self):
        """샘플 지식 데이터 추가"""
        with self.onto:
            # 개인 인스턴스 생성
            me = self.onto.Person("user_digital_twin")
            me.hasName = ["디지털 분신"]
            me.hasDescription = ["온톨로지 기반 지능형 AI 에이전트"]
            
            # 기술 추가
            python_skill = self.onto.Skill("python_programming")
            python_skill.hasName = ["Python 프로그래밍"]
            python_skill.hasLevel = [9]
            
            ai_skill = self.onto.Skill("ai_development")
            ai_skill.hasName = ["AI 개발"]
            ai_skill.hasLevel = [8]
            
            finance_skill = self.onto.Skill("financial_analysis")
            finance_skill.hasName = ["재무 분석"]
            finance_skill.hasLevel = [7]
            
            me.hasSkill = [python_skill, ai_skill, finance_skill]
            
            # 지식 추가
            ontology_knowledge = self.onto.KnowledgeItem("ontology_engineering")
            ontology_knowledge.hasName = ["온톨로지 엔지니어링"]
            ontology_knowledge.hasDescription = ["OWL, RDF를 활용한 지식 표현 및 추론"]
            
            langchain_knowledge = self.onto.KnowledgeItem("langchain_framework")
            langchain_knowledge.hasName = ["LangChain 프레임워크"]
            langchain_knowledge.hasDescription = ["AI 에이전트 개발 프레임워크"]
            
            business_knowledge = self.onto.BusinessModel("ai_business_models")
            business_knowledge.hasName = ["AI 비즈니스 모델"]
            business_knowledge.hasDescription = ["AI를 활용한 다양한 비즈니스 모델 설계"]
            
            me.hasKnowledge = [ontology_knowledge, langchain_knowledge, business_knowledge]
            
            # 지식 간 관계 설정
            ontology_knowledge.relatedTo = [langchain_knowledge]
            
            # 관심사 추가
            ai_interest = self.onto.Interest("artificial_intelligence")
            ai_interest.hasName = ["인공지능"]
            ai_interest.hasDescription = ["AI 기술 및 응용"]
            
            blockchain_interest = self.onto.Interest("blockchain_technology")
            blockchain_interest.hasName = ["블록체인"]
            blockchain_interest.hasDescription = ["블록체인 기술 및 암호화폐"]
            
            me.hasInterest = [ai_interest, blockchain_interest]
            
            # 목표 추가
            goal1 = self.onto.Goal("create_intelligent_agent")
            goal1.hasName = ["지능형 에이전트 개발"]
            goal1.hasDescription = ["온톨로지 기반 자율 AI 에이전트 구현"]
            goal1.hasPriority = [1]
            
            me.hasGoal = [goal1]
            
        print("✓ 샘플 지식 데이터 추가 완료")
        
    def save_ontology(self):
        """온톨로지를 파일로 저장"""
        self.onto.save(file=self.ontology_file, format="rdfxml")
        print(f"✓ 온톨로지 저장 완료: {self.ontology_file}")
        
    def run_reasoning(self):
        """추론 실행"""
        print("\n추론 엔진 실행 중...")
        try:
            with self.onto:
                sync_reasoner(infer_property_values=True)
            print("✓ 추론 완료")
        except Exception as e:
            print(f"⚠ 추론 중 오류 발생: {e}")
            
    def query_knowledge(self):
        """지식 조회"""
        print("\n=== 디지털 분신 지식 베이스 ===")
        
        # 개인 정보 조회
        me = self.onto.search_one(iri="*user_digital_twin")
        if me:
            print(f"\n이름: {me.hasName[0] if me.hasName else 'N/A'}")
            print(f"설명: {me.hasDescription[0] if me.hasDescription else 'N/A'}")
            
            # 기술 조회
            if me.hasSkill:
                print(f"\n보유 기술 ({len(me.hasSkill)}개):")
                for skill in me.hasSkill:
                    name = skill.hasName[0] if skill.hasName else "Unknown"
                    level = skill.hasLevel[0] if skill.hasLevel else "N/A"
                    print(f"  - {name} (레벨: {level})")
            
            # 지식 조회
            if me.hasKnowledge:
                print(f"\n보유 지식 ({len(me.hasKnowledge)}개):")
                for knowledge in me.hasKnowledge:
                    name = knowledge.hasName[0] if knowledge.hasName else "Unknown"
                    desc = knowledge.hasDescription[0] if knowledge.hasDescription else "N/A"
                    print(f"  - {name}: {desc}")
            
            # 관심사 조회
            if me.hasInterest:
                print(f"\n관심사 ({len(me.hasInterest)}개):")
                for interest in me.hasInterest:
                    name = interest.hasName[0] if interest.hasName else "Unknown"
                    print(f"  - {name}")
            
            # 목표 조회
            if me.hasGoal:
                print(f"\n목표 ({len(me.hasGoal)}개):")
                for goal in me.hasGoal:
                    name = goal.hasName[0] if goal.hasName else "Unknown"
                    priority = goal.hasPriority[0] if goal.hasPriority else "N/A"
                    print(f"  - {name} (우선순위: {priority})")

def main():
    """메인 함수"""
    print("=" * 60)
    print("온톨로지 기반 디지털 분신 - 지식 베이스 생성")
    print("=" * 60)
    
    # 온톨로지 생성기 초기화
    creator = DigitalTwinOntologyCreator()
    
    # 온톨로지 구조 생성
    creator.create_base_ontology()
    
    # 샘플 데이터 추가
    creator.add_sample_knowledge()
    
    # 추론 실행
    creator.run_reasoning()
    
    # 지식 조회
    creator.query_knowledge()
    
    # 온톨로지 저장
    creator.save_ontology()
    
    print("\n" + "=" * 60)
    print("온톨로지 생성 완료!")
    print("=" * 60)

if __name__ == "__main__":
    main()
