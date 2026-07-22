# 🧪 QA Automation Portfolio

> **Selenium 기반 웹 UI 테스트 자동화 포트폴리오**
>
> 사이트별로 폴더를 분리하고, 기능(로그인/장바구니/로그아웃 등) 단위로 테스트 케이스를 작성하는 구조로 구성한 개인 QA 자동화 학습 프로젝트입니다.

## ⚙️ Tech Stack

- **Language**: Python 3.x
- **Automation Tool**: Selenium (Selenium Manager 내장, 4.6+)
- **Target**: Chrome (WebDriver)
- **Version Control**: Git, GitHub

## 📁 폴더 구조

사이트별로 폴더를 나누고, 그 안에서 기능별로 테스트 파일을 분리합니다.

```
qa-automation-portfolio/
├── saucedemo/
│   ├── test_login.py       # 로그인 테스트
│   ├── test_cart.py        # 장바구니 테스트
│   └── test_logout.py      # 로그아웃 테스트
├── (자체 제작 사이트)/
│   └── ...
├── .gitignore
└── README.md
```

- 새로운 사이트를 테스트할 때마다 사이트 이름의 폴더를 새로 만들고, 그 안에 기능별 테스트 파일을 추가합니다.
- 가상환경(`venv`)과 `__pycache__`는 `.gitignore`로 제외합니다.

## 📋 포함된 테스트 시나리오

| 사이트 | TC ID | 테스트 시나리오 | 예상 결과 |
| --- | --- | --- | --- |
| saucedemo | TC_001 | 로그인 (정상 계정) | 로그인 성공 후 상품 목록 페이지로 이동 |

## 🚀 실행 방법

### 1. 가상환경 생성 및 활성화

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. 의존성 설치

```powershell
pip install selenium
```

### 3. 테스트 실행

```powershell
python saucedemo/test_login.py
```

## 🗒️ 학습 노트

- Chrome 자동화 감지(`navigator.webdriver`) 이슈로 구글 대신 saucedemo.com 같은 테스트 전용 사이트에서 연습
- Chrome 비밀번호 유출 감지 팝업이 로그아웃 클릭을 막는 이슈를 `credentials_enable_service`, `profile.password_manager_enabled` 옵션으로 해결
