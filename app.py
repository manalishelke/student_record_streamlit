import streamlit as st

st.title("Student Record Management System")

marks = []
for i in range(1, 6):
    mark = st.number_input(f"Enter marks for subject {i}", min_value=0.0, max_value=100.0)
    marks.append(mark)

if st.button("Calculate Result"):
    total = sum(marks)
    average = total / 5

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 50:
        grade = "C"
    else:
        grade = "Fail"

    st.success("Result Calculated!")
    st.write("Total:", total)
    st.write("Average:", average)
    st.write("Grade:", grade)