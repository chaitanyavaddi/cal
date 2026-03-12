import streamlit as st


st.title('addition application')
a = st.number_input('Enter A Num:', min_value=0)
b = st.number_input('Enter B Num:', min_value=0)
is_clicked = st.button('Add', type='primary', use_container_width=True)
if is_clicked:
    st.write(int(a) + int(b))