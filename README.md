# 온톨로지 기반 지능형 디지털 분신 (Ontology-based Intelligent Digital Twin)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![React](https://img.shields.io/badge/React-18+-61DAFB.svg)](https://reactjs.org/)

온톨로지(Ontology)와 거대 언어 모델(LLM)을 결합하여 사용자를 모델링하고 지능적으로 상호작용하는 디지털 분신 시스템입니다.

![Digital Twin Screenshot](https://via.placeholder.com/800x400?text=Digital+Twin+Interface)

## 🌟 주요 특징

- **🧠 온톨로지 기반 지식 관리**: RDF/OWL 온톨로지로 개인의 기술, 지식, 관심사, 목표를 구조화
- **🤖 지능형 AI 에이전트**: LangChain과 OpenAI GPT-4.1을 활용한 자연어 이해 및 추론
- **💬 인터랙티브 웹 인터페이스**: React 기반의 직관적인 채팅 UI
- **📚 동적 학습**: 대화를 통해 새로운 지식을 학습하고 온톨로지를 확장
- **🔍 논리적 추론**: 구조화된 지식 베이스를 기반으로 한 체계적인 답변 생성

## 🏗️ 시스템 아키텍처

```
┌─────────────────────────────────────────────────────────┐
│                    Frontend (React)                      │
│              http://localhost:5173                       │
└─────────────────┬───────────────────────────────────────┘
                  │ REST API
┌─────────────────▼───────────────────────────────────────┐
│              Backend (Flask + LangChain)                 │
│              http://localhost:5000                       │
│  ┌──────────────────────────────────────────────────┐   │
│  │         LangChain Agent Executor                 │   │
│  │  ┌────────────┐  ┌─────────────────────────┐    │   │
│  │  │   Tools    │  │   OpenAI GPT-4.1-mini   │    │   │
│  │  └────────────┘  └─────────────────────────┘    │   │
│  └──────────────────────────────────────────────────┘   │
└─────────────────┬───────────────────────────────────────┘
                  │ Owlready2
┌─────────────────▼───────────────────────────────────────┐
│           Knowledge Base (digital_twin.owl)              │
│                   RDF/OWL Ontology                       │
└─────────────────────────────────────────────────────────┘
```

## 📁 프로젝트 구조

```
digital-twin-ontology/
├── backend/                    # Flask 백엔드
│   ├── api_server.py          # Flask API 서버
│   ├── digital_twin_agent.py  # LangChain 에이전트
│   ├── ontology_creator.py    # 온톨로지 생성 스크립트
│   ├── digital_twin.owl       # 온톨로지 파일 (RDF/OWL)
│   ├── requirements.txt       # Python 의존성
│   └── README.md              # 백엔드 상세 문서
├── frontend/                   # React 프론트엔드
│   ├── src/                   # React 소스 코드
│   ├── public/                # 정적 파일
│   └── package.json           # Node.js 의존성
├── INSTALL_GUIDE.md           # 상세 설치 가이드
└── README.md                  # 프로젝트 개요 (이 파일)
```

## 🚀 빠른 시작

### 사전 요구사항

- Python 3.11+
- Node.js 18+
- pnpm
- OpenAI API Key

### 설치 및 실행

1. **리포지토리 클론**

```bash
git clone https://github.com/gregkim0704/digital-twin-ontology.git
cd digital-twin-ontology
```

2. **백엔드 설정 및 실행**

```bash
cd backend
pip install -r requirements.txt
export OPENAI_API_KEY="your-openai-api-key"
python3.11 api_server.py
```

3. **프론트엔드 설정 및 실행** (새 터미널)

```bash
cd frontend
pnpm install
pnpm run dev --host
```

4. **브라우저에서 접속**: http://localhost:5173

상세한 설치 가이드는 [INSTALL_GUIDE.md](INSTALL_GUIDE.md)를 참조하세요.

## 💡 사용 예시

### 기본 질문

```
사용자: "내가 가진 기술을 알려줘"
분신: "보유 기술:
- Python 프로그래밍 (숙련도: 9/10)
- AI 개발 (숙련도: 8/10)
- 재무 분석 (숙련도: 7/10)"
```

### 지식 추가

```
사용자: "블록체인에 대한 지식을 추가해줘: 탈중앙화 분산 원장 기술"
분신: "✓ 새로운 지식 '블록체인'이(가) blockchain 도메인에 추가되었습니다."
```

### 복합 질문

```
사용자: "AI와 재무 분석을 결합한 프로젝트를 시작하려면 어떤 준비가 필요할까?"
분신: "보유하신 AI 개발 (8/10)과 재무 분석 (7/10) 기술을 활용하면 좋은 시너지를 낼 수 있습니다..."
```

## 🔧 기술 스택

### 백엔드
- **Flask**: 경량 웹 프레임워크
- **Owlready2**: Python 온톨로지 라이브러리
- **LangChain**: LLM 에이전트 프레임워크
- **OpenAI API**: GPT-4.1-mini 모델

### 프론트엔드
- **React**: UI 라이브러리
- **Vite**: 빌드 도구
- **Tailwind CSS**: 스타일링
- **shadcn/ui**: UI 컴포넌트

## 📚 온톨로지 설계

디지털 분신의 지식은 다음과 같은 클래스로 구조화됩니다:

- **DigitalTwin**: 디지털 분신 엔티티
- **Skill**: 보유 기술 (hasLevel 속성)
- **KnowledgeItem**: 지식 항목
  - BusinessConcept
  - FinancialConcept
  - EnergyConcept
  - BlockchainConcept
- **Interest**: 관심사
- **Goal**: 목표 (hasPriority 속성)

## 🛣️ 로드맵

- [ ] SPARQL 쿼리 지원
- [ ] 다중 사용자 지원
- [ ] 외부 API 연동 (웹 검색, 뉴스 등)
- [ ] 음성 인터페이스
- [ ] 모바일 앱

## 🤝 기여하기

기여를 환영합니다! Pull Request를 보내주세요.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.

## 👤 작성자

**Greg Kim**

- GitHub: [@gregkim0704](https://github.com/gregkim0704)

## 🙏 감사의 말

- [Owlready2](https://owlready2.readthedocs.io/) - Python 온톨로지 라이브러리
- [LangChain](https://www.langchain.com/) - LLM 애플리케이션 프레임워크
- [OpenAI](https://openai.com/) - GPT 모델 제공

---

⭐ 이 프로젝트가 유용하다면 Star를 눌러주세요!
