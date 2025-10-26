# 프로젝트 아키텍처 문서

## 개요

본 문서는 온톨로지 기반 지능형 디지털 분신 시스템의 아키텍처를 상세히 설명합니다.

## 1. 시스템 아키텍처

![System Architecture](diagrams/system_architecture.png)

### 계층 구조

시스템은 4개의 주요 계층으로 구성됩니다:

#### 1.1 Frontend Layer (프론트엔드 계층)

**기술 스택**: React 18, Vite, Tailwind CSS, shadcn/ui

**주요 컴포넌트**:
- **React Web UI** (Port: 5173): 사용자 인터페이스의 진입점
- **UI Components**: 
  - Chat Interface: 대화형 채팅 인터페이스
  - Profile Display: 사용자 프로필 및 정보 표시
  - Skill Visualization: 기술 숙련도 시각화

**역할**: 사용자와의 상호작용을 담당하며, REST API를 통해 백엔드와 통신합니다.

#### 1.2 Backend Layer (백엔드 계층)

**기술 스택**: Flask, LangChain, Python 3.11

**주요 컴포넌트**:
- **Flask API Server** (Port: 5000): RESTful API 엔드포인트 제공
  - `POST /api/chat`: 채팅 메시지 처리
  - `GET /api/profile`: 프로필 정보 조회
  - `GET /api/health`: 서버 상태 확인

- **LangChain Agent Executor**: AI 에이전트의 핵심 로직
  - 사용자 입력 분석
  - 작업 계획 수립
  - 도구 선택 및 실행
  - 응답 생성

- **Agent Tools**: 온톨로지 조작을 위한 도구 세트
  - `get_skills()`: 보유 기술 조회
  - `get_knowledge()`: 지식 항목 조회
  - `add_knowledge()`: 새로운 지식 추가
  - `get_interests()`: 관심사 조회
  - `get_goals()`: 목표 조회

#### 1.3 AI Layer (AI 계층)

**기술 스택**: OpenAI API

**주요 컴포넌트**:
- **OpenAI GPT-4.1-mini**: 자연어 이해 및 생성을 담당하는 언어 모델
  - Function Calling을 통한 도구 선택
  - 컨텍스트 기반 응답 생성
  - 대화 이력 관리

#### 1.4 Knowledge Layer (지식 계층)

**기술 스택**: Owlready2, RDF/OWL

**주요 컴포넌트**:
- **Ontology (digital_twin.owl)**: RDF/OWL 형식의 지식 베이스
  - 개인의 기술, 지식, 관심사, 목표를 구조화
  - 클래스 간 관계 정의
  - 속성 및 제약 조건 명시

- **Owlready2**: Python에서 온톨로지를 조작하기 위한 라이브러리
  - 온톨로지 로드 및 저장
  - 인스턴스 생성 및 수정
  - 추론 엔진 지원

### 데이터 흐름

1. **사용자 → Frontend**: 사용자가 웹 UI에 메시지 입력
2. **Frontend → Backend**: HTTP POST 요청으로 메시지 전송
3. **Backend → Agent**: Flask가 LangChain 에이전트 호출
4. **Agent → LLM**: 에이전트가 LLM에 도구 선택 요청
5. **Agent → Tools**: 선택된 도구 실행
6. **Tools → Ontology**: Owlready2를 통해 온톨로지 조회/수정
7. **Ontology → Tools**: 결과 반환
8. **Tools → Agent**: JSON 형식으로 결과 전달
9. **Agent → LLM**: 최종 응답 생성 요청
10. **LLM → Agent**: 자연어 응답 생성
11. **Agent → Backend**: 응답 반환
12. **Backend → Frontend**: JSON 응답 전송
13. **Frontend → User**: 화면에 응답 표시

---

## 2. 온톨로지 구조

![Ontology Structure](diagrams/ontology_structure.png)

### 클래스 다이어그램

#### 2.1 DigitalTwin (중심 클래스)

디지털 분신의 핵심 엔티티로, 개인의 모든 정보를 통합합니다.

**속성**:
- `hasName`: 이름 (string)
- `hasDescription`: 설명 (string)

**관계**:
- `hasSkill`: Skill 클래스와 1:N 관계
- `hasKnowledge`: KnowledgeItem 클래스와 1:N 관계
- `hasInterest`: Interest 클래스와 1:N 관계
- `hasGoal`: Goal 클래스와 1:N 관계

#### 2.2 Skill (기술 클래스)

보유한 기술과 숙련도를 나타냅니다.

**속성**:
- `hasName`: 기술 이름 (string)
- `hasLevel`: 숙련도 (int, 0-10)
- `hasDescription`: 설명 (string)

**예시**:
```python
Skill: "Python 프로그래밍"
hasLevel: 9
hasDescription: "10년 이상의 경험"
```

#### 2.3 KnowledgeItem (지식 항목 클래스)

특정 도메인의 지식을 나타내는 추상 클래스입니다.

**속성**:
- `hasName`: 지식 이름 (string)
- `hasDescription`: 설명 (string)

**하위 클래스**:
- **BusinessConcept**: 경영 관련 지식
- **FinancialConcept**: 재무 관련 지식
- **EnergyConcept**: 에너지 관련 지식
- **BlockchainConcept**: 블록체인 관련 지식

#### 2.4 Interest (관심사 클래스)

개인의 관심사를 나타냅니다.

**속성**:
- `hasName`: 관심사 이름 (string)
- `hasDescription`: 설명 (string)

#### 2.5 Goal (목표 클래스)

단기 또는 장기 목표를 나타냅니다.

**속성**:
- `hasName`: 목표 이름 (string)
- `hasDescription`: 설명 (string)
- `hasPriority`: 우선순위 (int)
- `hasDeadline`: 마감일 (date)

### 상속 관계

```
KnowledgeItem (부모 클래스)
├── BusinessConcept
├── FinancialConcept
├── EnergyConcept
└── BlockchainConcept
```

모든 하위 클래스는 부모 클래스의 속성(`hasName`, `hasDescription`)을 상속받습니다.

---

## 3. 에이전트 워크플로우

![Agent Workflow](diagrams/agent_workflow.png)

### 시퀀스 다이어그램 설명

#### 3.1 사용자 입력 단계

1. **사용자 입력**: 사용자가 "내가 가진 기술을 알려줘"와 같은 질문을 입력합니다.
2. **Frontend 전송**: React 앱이 Flask API에 POST 요청을 보냅니다.

#### 3.2 에이전트 처리 단계

3. **Agent 호출**: Flask가 LangChain 에이전트의 `invoke()` 메서드를 호출합니다.
4. **입력 분석**: 에이전트가 사용자 입력을 분석하고 작업을 계획합니다.
5. **도구 선택**: 에이전트가 LLM에 어떤 도구를 사용할지 요청합니다.
6. **LLM 응답**: LLM이 `get_skills()` 도구를 사용하기로 결정합니다.

#### 3.3 온톨로지 조회 단계

7. **도구 실행**: 에이전트가 `get_skills()` 도구를 실행합니다.
8. **Ontology 조회**: 도구가 Owlready2를 사용하여 `DigitalTwin.hasSkill`을 조회합니다.
9. **결과 반환**: 온톨로지가 Skill 리스트를 반환합니다.
10. **JSON 변환**: 도구가 결과를 JSON 형식으로 변환합니다.

#### 3.4 응답 생성 단계

11. **최종 응답 요청**: 에이전트가 도구 실행 결과를 포함하여 LLM에 최종 응답 생성을 요청합니다.
12. **자연어 생성**: LLM이 사용자 친화적인 자연어 응답을 생성합니다.
13. **응답 반환**: 에이전트가 Flask에 응답을 반환합니다.

#### 3.5 사용자 표시 단계

14. **Frontend 전송**: Flask가 JSON 응답을 React 앱에 전송합니다.
15. **화면 표시**: React 앱이 응답을 화면에 표시합니다.

### 처리 시간

전체 처리 시간은 일반적으로 **1-3초**입니다:
- API 요청/응답: ~100ms
- 에이전트 처리: ~500ms
- LLM 호출: ~1-2초
- 온톨로지 조회: ~50ms

---

## 4. 기술적 특징

### 4.1 확장성

- **모듈화된 구조**: 각 계층이 독립적으로 확장 가능
- **도구 기반 아키텍처**: 새로운 기능을 도구로 추가 가능
- **온톨로지 확장성**: 새로운 클래스와 속성을 쉽게 추가

### 4.2 유지보수성

- **명확한 책임 분리**: 각 컴포넌트가 단일 책임을 가짐
- **표준 기술 스택**: 널리 사용되는 프레임워크와 라이브러리
- **문서화**: 코드와 아키텍처가 충분히 문서화됨

### 4.3 성능

- **비동기 처리**: Flask와 React의 비동기 통신
- **캐싱 가능**: 온톨로지 조회 결과를 캐싱 가능
- **경량 모델**: GPT-4.1-mini를 사용하여 빠른 응답

### 4.4 보안

- **API Key 관리**: 환경 변수로 민감 정보 관리
- **CORS 설정**: Flask-CORS로 안전한 크로스 오리진 요청
- **입력 검증**: 사용자 입력에 대한 검증 로직

---

## 5. 향후 개선 방향

### 5.1 추론 엔진 강화

- SPARQL 쿼리 지원
- SWRL 규칙 기반 추론
- 복잡한 관계 추론

### 5.2 외부 연동

- 웹 검색 API 통합
- 외부 데이터베이스 연동
- 실시간 정보 업데이트

### 5.3 사용자 경험 개선

- 음성 인터페이스 추가
- 모바일 앱 개발
- 다국어 지원

### 5.4 성능 최적화

- Redis 캐싱 도입
- 데이터베이스 인덱싱
- 로드 밸런싱

---

## 참고 자료

- [Owlready2 Documentation](https://owlready2.readthedocs.io/)
- [LangChain Documentation](https://python.langchain.com/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)
