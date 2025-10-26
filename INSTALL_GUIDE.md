# 온톨로지 기반 디지털 분신 - 설치 가이드

## 1. 시스템 요구사항

- **Python**: 3.11 이상
- **Node.js**: 18 이상
- **pnpm**: 최신 버전
- **OpenAI API Key**: GPT-4.1-mini 모델 사용 가능한 키

## 2. 압축 파일 구조

본 배포 패키지는 의존성 라이브러리를 제외하고 소스 코드만 포함하여 최소화되었습니다.

```
digital_twin_slim.zip
├── digital_twin/              # 백엔드 (Flask + LangChain)
│   ├── api_server.py         # Flask API 서버
│   ├── digital_twin_agent.py # LangChain 에이전트
│   ├── ontology_creator.py   # 온톨로지 생성 스크립트
│   ├── digital_twin.owl      # 온톨로지 파일 (RDF/OWL)
│   ├── requirements.txt      # Python 의존성
│   └── README.md             # 프로젝트 설명서
└── digital-twin-ui/           # 프론트엔드 (React + Vite)
    ├── src/                  # React 소스 코드
    ├── public/               # 정적 파일
    ├── package.json          # Node.js 의존성
    └── ...
```

## 3. 설치 단계

### 3.1. 압축 해제

```bash
unzip digital_twin_slim.zip
cd digital_twin_slim
```

### 3.2. 백엔드 설정

```bash
cd digital_twin

# Python 가상 환경 생성 (권장)
python3.11 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt

# 환경 변수 설정
export OPENAI_API_KEY="your-openai-api-key-here"
```

### 3.3. 프론트엔드 설정

```bash
cd ../digital-twin-ui

# 의존성 설치
pnpm install
```

## 4. 실행 방법

### 4.1. 백엔드 서버 실행

터미널 창 1에서:

```bash
cd digital_twin
source venv/bin/activate  # 가상 환경 활성화
python3.11 api_server.py
```

서버가 `http://localhost:5000`에서 실행됩니다.

### 4.2. 프론트엔드 서버 실행

터미널 창 2에서:

```bash
cd digital-twin-ui
pnpm run dev --host
```

웹 애플리케이션이 `http://localhost:5173`에서 실행됩니다.

### 4.3. 웹 브라우저에서 접속

브라우저에서 `http://localhost:5173`을 열어 디지털 분신과 대화를 시작하세요.

## 5. 주요 기능

- **프로필 조회**: 왼쪽 패널에서 보유 기술, 지식, 관심사, 목표를 확인할 수 있습니다.
- **대화형 상호작용**: 채팅창에서 디지털 분신에게 질문하거나 새로운 지식을 추가할 수 있습니다.
- **온톨로지 기반 추론**: 디지털 분신은 온톨로지에 저장된 구조화된 지식을 바탕으로 논리적인 답변을 제공합니다.

## 6. 예제 질문

- "내가 가진 기술을 알려줘"
- "AI 관련 지식을 알려줘"
- "블록체인에 대한 지식을 추가해줘: 탈중앙화 기술"
- "내 목표를 알려줘"

## 7. 문제 해결

### 백엔드 서버가 시작되지 않는 경우

- `OPENAI_API_KEY` 환경 변수가 올바르게 설정되었는지 확인하세요.
- Python 버전이 3.11 이상인지 확인하세요.
- 모든 의존성이 설치되었는지 확인하세요: `pip list`

### 프론트엔드가 백엔드에 연결되지 않는 경우

- 백엔드 서버가 `http://localhost:5000`에서 실행 중인지 확인하세요.
- 브라우저 콘솔에서 CORS 오류가 있는지 확인하세요.

### 온톨로지 파일이 없는 경우

```bash
cd digital_twin
python3.11 ontology_creator.py
```

위 명령어를 실행하여 새로운 온톨로지 파일을 생성할 수 있습니다.

## 8. 커스터마이징

### 자신의 정보로 온톨로지 수정

`ontology_creator.py` 파일을 열어 `add_sample_knowledge()` 함수에서 자신의 기술, 지식, 관심사, 목표를 수정한 후 다시 실행하세요.

### AI 모델 변경

`api_server.py`와 `digital_twin_agent.py`에서 `model="gpt-4.1-mini"` 부분을 다른 OpenAI 모델로 변경할 수 있습니다.

## 9. 지원

프로젝트에 대한 자세한 설명은 `digital_twin/README.md` 파일을 참조하세요.
