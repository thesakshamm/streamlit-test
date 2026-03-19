import streamlit as st

st.title("Sample Calculator")
st.header("Simple Interest Calculator ")


user = st.text_input("Enter your name: ")
col1, col2, col3, col4 = st.columns(4)



principle = col1.number_input("Enter principal amount: ", step=1000, min_value=1000)
print(principle)
col1.write(principle)

rate = col2.number_input("Enter Interest Rate: ", step = 0.1)
col2.write(rate)

time = col3.number_input("Enter time (in years): ", step = 1)
col3.write(time)

simple_interest = (principle * time * rate) / 100

button = st.button("Calcuate Interest")

if button:
    if user == null :
        st.write("enter your name")
        
    st.write(f'{user}, you will get {simple_interest}')

feedback = st.text_area("Please provide feedback.")

user_dob = st.date_input("Enter your birthday: ")