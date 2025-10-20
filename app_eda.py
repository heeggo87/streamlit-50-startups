import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

def run_eda():
    st.subheader('데이터 분석')

    # 데이터 로드
    df = pd.read_csv('data/50_Startups.csv')

    # 사이드바에 분석 메뉴 추가
    analysis_menu = ['데이터 개요', '데이터 통계', '데이터 시각화']
    choice = st.sidebar.selectbox('분석 메뉴', analysis_menu)

    if choice == '데이터 개요':
        st.write('### 데이터 샘플')
        st.dataframe(df.head())

        st.write('### 데이터 크기')
        st.write(f'행: {df.shape[0]}, 열: {df.shape[1]}')

        st.write('### 컬럼 정보')
        st.dataframe(pd.DataFrame({
            '데이터 타입': df.dtypes,
            '결측치 수': df.isnull().sum()
        }))

    elif choice == '데이터 통계':
        st.write('### 수치형 데이터 통계')
        st.dataframe(df.describe())

        st.write('### 주별 기업 수')
        state_counts = df['State'].value_counts()
        st.bar_chart(state_counts)

        st.write('### 상관관계 분석')
        numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
        corr = df[numeric_cols].corr()
        
        # 히트맵 생성
        fig, ax = plt.subplots(figsize=(10, 8))
        sns.heatmap(corr, annot=True, cmap='coolwarm', ax=ax)
        st.pyplot(fig)

    else:  # 데이터 시각화
        st.write('### 시각화 차트')
        
        # 수익과 다른 변수들과의 관계 시각화
        chart_type = st.selectbox('차트 종류 선택', 
                                ['산점도 - R&D와 수익', 
                                 '산점도 - 마케팅과 수익', 
                                 '산점도 - 관리비용과 수익',
                                 '주별 평균 수익',
                                 '지출 분포'])

        if chart_type == '산점도 - R&D와 수익':
            fig = px.scatter(df, x='R&D Spend', y='Profit', 
                           title='R&D 지출과 수익의 관계',
                           trendline="ols")
            st.plotly_chart(fig)

        elif chart_type == '산점도 - 마케팅과 수익':
            fig = px.scatter(df, x='Marketing Spend', y='Profit',
                           title='마케팅 지출과 수익의 관계',
                           trendline="ols")
            st.plotly_chart(fig)

        elif chart_type == '산점도 - 관리비용과 수익':
            fig = px.scatter(df, x='Administration', y='Profit',
                           title='관리비용과 수익의 관계',
                           trendline="ols")
            st.plotly_chart(fig)

        elif chart_type == '주별 평균 수익':
            state_profit = df.groupby('State')['Profit'].mean().reset_index()
            fig = px.bar(state_profit, x='State', y='Profit',
                        title='주별 평균 수익')
            st.plotly_chart(fig)

        else:  # 지출 분포
            # 박스플롯으로 지출 분포 시각화
            spend_data = pd.melt(df, 
                               value_vars=['R&D Spend', 'Administration', 'Marketing Spend'],
                               var_name='지출 항목', value_name='금액')
            fig = px.box(spend_data, x='지출 항목', y='금액',
                        title='지출 항목별 분포')
            st.plotly_chart(fig)

        # 추가 분석 정보
        st.write('### 주요 인사이트')
        st.markdown("""
        - R&D 지출과 수익은 강한 양의 상관관계를 보입니다.
        - 마케팅 지출도 수익과 유의미한 관계가 있습니다.
        - 관리비용은 다른 지출에 비해 수익과의 관계가 상대적으로 약합니다.
        - 주별로 평균 수익의 차이가 있으며, 이는 지역적 특성을 반영합니다.
        """)

if __name__ == '__main__':
    run_eda()