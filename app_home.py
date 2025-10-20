import streamlit as st
import pandas as pd

def run_home():
    st.subheader('스타트업 수익 예측 프로젝트')
    
    # 앱 소개
    st.markdown("""
    ### 📊 프로젝트 소개
    이 앱은 스타트업 기업의 다양한 지출 데이터를 기반으로 수익을 예측하는 머신러닝 애플리케이션입니다.

    ### 💡 주요 기능
    1. **데이터 분석 (EDA)**
        - 스타트업 데이터 통계 분석
        - 데이터 시각화
        - 변수 간의 상관관계 분석
    
    2. **머신러닝 (ML)**
        - 수익 예측 모델 구축
        - 새로운 데이터 기반 수익 예측
    """)

    # 데이터셋 미리보기
    st.markdown("### 📈 데이터셋 미리보기")
    df = pd.read_csv('data/50_Startups.csv')
    st.dataframe(df.head())

    # 데이터셋 설명
    st.markdown("""
    ### 📋 데이터셋 설명
    - **R&D Spend**: 연구 개발 지출 비용
    - **Administration**: 관리 비용
    - **Marketing Spend**: 마케팅 지출 비용
    - **State**: 스타트업 소재 주(州)
    - **Profit**: 수익 (예측 대상)
    """)

    # 기본 통계 정보
    st.markdown("### 📊 기본 통계 정보")
    st.dataframe(df.describe())

if __name__ == '__main__':
    run_home()