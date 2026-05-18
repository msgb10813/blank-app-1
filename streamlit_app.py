import streamlit as st

# 제목 설정
st.title("최댓값 찾기 앱")
st.write("세 개의 정수 중에서 가장 큰 수를 찾습니다.")

# 설명 부분 (주석 내용을 화면에 표시)
st.info("""
**비교 원리:**
1. 먼저 a와 b를 비교하여 둘 중 더 큰 값을 찾습니다. (1회 비교)
2. 그 다음, (1)에서 찾은 큰 값과 c를 비교하여 최종적으로 가장 큰 값을 찾습니다. (1회 비교)
""")

# 입력 부분: input() 대신 st.number_input() 사용
num1 = st.number_input('첫번째 정수 입력:', value=0)
num2 = st.number_input('두번째 정수 입력:', value=0)
num3 = st.number_input('세번째 정수 입력:', value=0)

# 계산 버튼
if st.button('가장 큰 수 찾기'):
    # 원본 코드의 논리 구조 유지
    if num1 > num2:
        if num1 > num3:
            st.success(f'가장 큰 수는 {num1}입니다.')
        else:
            st.success(f'가장 큰 수는 {num3}입니다.')
    else:
        if num2 > num3:
            st.success(f'가장 큰 수는 {num2}입니다.')
        else:
            st.success(f'가장 큰 수는 {num3}입니다.')