import streamlit as st
import pandas as pd
from student import Student
from database import insert_student, get_students, update_student

st.title("🎓 Smart Student Academic & Attendance System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Student", "View Students", "Mark Attendance", "Undo Attendance", "Friendship"]
)

# ---------------- Add Student ----------------
if menu == "Add Student":

    name = st.text_input("Name")
    roll = st.text_input("Roll Number")
    marks = st.text_input("Marks (comma separated)")

    if st.button("Add"):
        marks_list = list(map(int, marks.split(",")))
        student = Student(name, roll, marks_list)
        insert_student(student.to_dict())
        st.success("Student Added Successfully")

# ---------------- View Students ----------------
elif menu == "View Students":

    students = get_students()
    if students:
        df = pd.DataFrame(students)
        st.dataframe(df)
        st.metric("Total Students", len(df))
    else:
        st.warning("No Data Found")

# ---------------- Mark Attendance ----------------
elif menu == "Mark Attendance":

    students = get_students()
    rolls = [s["roll"] for s in students]

    roll = st.selectbox("Select Roll", rolls)
    status = st.radio("Status", ["Present", "Absent"])

    if st.button("Mark"):
        student = next(s for s in students if s["roll"] == roll)
        student["attendance"].append(status)
        update_student(student["_id"], {"attendance": student["attendance"]})

        st.success("Attendance Marked")

# ---------------- Undo Attendance ----------------
elif menu == "Undo Attendance":

    students = get_students()
    rolls = [s["roll"] for s in students]

    roll = st.selectbox("Select Roll", rolls)

    if st.button("Undo"):
        student = next(s for s in students if s["roll"] == roll)

        if student["attendance"]:
            student["attendance"].pop()
            update_student(roll, {"attendance": student["attendance"]})
            st.success("Last Attendance Removed")
        else:
            st.warning("No Attendance Records")

# ---------------- Friendship ----------------
elif menu == "Friendship":

    students = get_students()
    names = [s["name"] for s in students]

    s1 = st.selectbox("Student 1", names)
    s2 = st.selectbox("Student 2", names, index=1)

    if st.button("Add Friendship"):
        st.success(f"{s1} and {s2} are now friends!")