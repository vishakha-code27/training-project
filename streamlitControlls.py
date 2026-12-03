import streamlit as st
import pandas as pd 

st.title("Hello,streamlit!")
st.write(":streamlit:this is your first streamlit app")
st.text("Lets get started")

name = st.text_input("Enter your name")
if st.button("Greet"):
    st.success(f"hello, {name}!")

upload_file = st.file_uploader("upload a csv", type="csv")
if upload_file:
    df = pd.read_csv(upload_file)
    st.dataframe(df)

st.header("this is a header")
st.subheader("this is a subheader")
st.markdown("**Bold**,*Italic*,'code',[Link](https://streamlit.io)")
st.code("for in range(5):print(i)",language="Python")

st.text_input("what is your name?")
st.text_area("what something...")
st.number_input("Pick a number,min_value=0,max_valur=100")
st.slider("choose a range",0,100)
st.selectbox("select a fruit",["Apple","Banna","Mango"])
st.multiselect("choose toppings",["cheese","Tomato","Olives"])
st.radio("pick one",["Option A","Option B"])
st.checkbox("I agree to the terms")
option=st.radio("choose view",["Show Chart","Show Table"])

if option=="show Chart":
    st.write("Chart would appear here")
else:
    st.write("Table would appear here")

    with st.form("login_form"):
        usermane= st.text_input("username")
        Password=st.text_input("Password",type="password")
        submitted=st.form_submit_button("login")

        if submitted:
            st.success(f"Welcome,{username}!")
