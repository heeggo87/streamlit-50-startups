# streamlit-50-startups

## 📊 프로젝트 소개
스타트업 기업의 다양한 지출 데이터를 기반으로 수익을 예측하는 머신러닝 앱입니다. Streamlit을 활용하여 데이터 분석(EDA)과 수익 예측 기능을 제공합니다.

## 🏷️ 주요 기능
- **홈(Home)**: 프로젝트 및 데이터셋 소개, 데이터 미리보기, 기본 통계 정보 제공
- **데이터 분석(EDA)**: 데이터 개요, 통계, 시각화(산점도, 박스플롯, 상관관계 히트맵 등)
- **머신러닝(ML)**: 수익 예측 모델 구축 및 예측 기능 (ML 기능은 app_ml.py에서 구현)

## 🗂️ 폴더 구조
```
├── app.py           # 메인 앱 파일
├── app_home.py      # 홈 화면 구성
├── app_eda.py       # 데이터 분석(EDA) 화면 구성
├── app_ml.py        # 머신러닝 예측 화면 구성
├── data/
│   └── 50_Startups.csv  # 분석 및 예측에 사용되는 데이터셋
├── model/           # 머신러닝 모델 저장 폴더
└── README.md        # 프로젝트 설명 파일
```

## ⚙️ 실행 방법
1. 필요한 라이브러리 설치
	```bash
	pip install streamlit pandas matplotlib seaborn plotly scikit-learn
	```
2. 앱 실행
	```bash
	streamlit run app.py
	```

## 📚 사용 라이브러리
- streamlit
- pandas
- matplotlib
- seaborn
- plotly
- scikit-learn

## 📈 데이터셋 설명
- **R&D Spend**: 연구 개발 지출 비용
- **Administration**: 관리 비용
- **Marketing Spend**: 마케팅 지출 비용
- **State**: 스타트업 소재 주(州)
- **Profit**: 수익 (예측 대상)

## ✨ 기여 및 문의
문의 및 피드백은 이슈로 남겨주세요.
