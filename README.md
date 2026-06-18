# 🎓 사내교육 관리 시스템 (Streamlit 교육 관리 프로그램)

이 프로그램은 Streamlit을 사용하여 사내 직원의 인사 정보, 교육 수료 이력 및 과정별 입과 기준을 관리하고, 새로운 교육 과정 입과 자격을 실시간으로 검증해주는 웹 애플리케이션입니다.

---

## 🛠️ 주요 기능

1. **교육 입과 자격 실시간 검증 (누구나 접근 가능)**
   - 사번과 신청 과정명을 입력하면 해당 사원의 **이름, 부서명**이 자동으로 매핑되어 화면에 표시됩니다.
   - 과정별 지정된 **선이수 과목 수료 여부**를 이력에서 대조하여 자동으로 **입과 가능(Pass) / 입과 불가(Fail)** 판별 및 결과를 시각화합니다.
2. **관리자 메뉴 (비밀번호 인증 필요)**
   - **인사 정보 관리**: 기존에 보유 중인 사원 명단 엑셀(`.xlsx`) 또는 `.csv` 파일을 업로드하여 일괄 등록 및 갱신합니다. (필수 열: `사번`, `성명`, `부서명`)
   - **교육 수료 이력 관리**: 사원별 수료 이력을 날짜와 함께 개별 등록하여 데이터베이스(CSV)에 누적 저장합니다.
   - **과정별 입과 기준 설정**: 특정 과정을 수강하기 위한 선이수 과목 기준을 등록하고 해제합니다.

---

## ⚙️ 로컬 실행 방법 (초보자 가이드)

프로그램을 본인의 컴퓨터(로컬)에서 실행하려면 파이썬(Python)이 설치되어 있어야 합니다.

### 1. 명령어 창(Command Prompt 또는 Terminal) 열기
- **Windows**: 시작 메뉴에서 `cmd` 또는 `PowerShell`을 검색하여 실행합니다.
- 프로젝트가 저장된 폴더(`anti_firstapp`)로 이동합니다.
  ```bash
  cd Desktop\anti_firstapp
  ```

### 2. 가상환경 생성 및 활성화 (선택 사항이나 권장)
프로젝트 독립적인 환경을 만들기 위해 아래 명령을 순서대로 실행합니다.
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. 필요한 라이브러리 설치
`requirements.txt`에 기록된 라이브러리(streamlit, pandas, openpyxl)를 설치합니다.
```bash
pip install -r requirements.txt
```

### 4. 프로그램 실행
아래 명령어를 입력하여 프로그램을 구동합니다.
```bash
streamlit run app.py
```
- 실행 후 브라우저 창이 자동으로 열리며 `http://localhost:8501` 주소로 접속됩니다.

---

## 🔒 관리자 비밀번호
- 기본 관리자 비밀번호는 **`admin1234`** 입니다.
- 관리자 메뉴 탭에 들어가 이 비밀번호를 입력하면 관련 설정 화면이 활성화됩니다.
- 소스 코드(`app.py` 214라인 부근)에서 비밀번호를 다른 것으로 변경하여 배포하실 수 있습니다.

---

## 🚀 깃허브(GitHub) 업로드 및 Streamlit Cloud 배포 방법

이 시스템은 경량 데이터베이스 역할을 하는 CSV 파일들이 프로젝트 폴더 내부 `data/` 경로에 자동 생성되어 관리되는 구조입니다.

### 1. 깃허브 리포지토리(GitHub Repository) 생성 및 푸시(Push)
1. [GitHub](https://github.com)에 로그인하고 새로운 Repository를 생성합니다 (예: `company-education-management`).
2. 로컬 프로젝트 폴더 전체를 GitHub에 업로드(Push)합니다.
   > **주의**: 로컬에서 생성된 데이터 파일(`data/employees.csv`, `data/education_history.csv` 등)에 개인정보나 민감한 정보가 포함되어 있다면, GitHub 리포지토리를 반드시 **Private(비공개)** 상태로 생성하여 관리하셔야 정보 유출을 막을 수 있습니다.

### 2. Streamlit Community Cloud에 배포하기
1. [Streamlit Community Cloud](https://share.streamlit.io/)에 접속하여 로그인합니다.
2. **"New app"** 버튼을 클릭합니다.
3. GitHub 계정을 연동한 후, 생성해 둔 리포지토리(`company-education-management`)를 선택합니다.
4. **Main file path**에 `app.py`를 지정하고 **"Deploy!"** 버튼을 누릅니다.
5. 잠시 빌드 과정을 거치면 고유한 URL을 통해 전 세계 어디서나 웹 브라우저로 시스템에 접근할 수 있게 됩니다.

---

## 📂 파일 구조 및 데이터 백업
- 프로그램이 처음 실행되면 폴더 내에 `data/` 폴더가 자동으로 생성되고 그 아래 3개의 CSV 데이터 파일들이 만들어집니다.
- 데이터를 백업하고 싶으시다면 `data` 폴더 내부의 세 파일(`employees.csv`, `education_history.csv`, `course_requirements.csv`)을 복사하여 PC 안전한 곳에 저장하시면 됩니다.
