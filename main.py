from io import StringIO
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
import sqlite3

st.set_page_config(page_title="Student Performance Analytics and Management System")
st.title("Student Performance Analytics and Management System")

try:
    # 1.1 Load the dataset
    dataset = pd.read_csv("StudentPerformanceFactors.csv")
    # st.success("Ok this worked!")
    # st.stop() 
except FileNotFoundError as error:
    st.error(f"Check path error - might be the issue: {error}")
    st.stop()


st.header("1. Numpy and Pandas")
st.subheader("The first 10 student records are: ")
# 1.1 Display the first 10 student records
st.dataframe(dataset.head(10))

# 1.2 display dataset infomation
st.subheader("Dataset information")
# to add the content in the info, StringIO to capture
dataset_info = StringIO()
dataset.info(buf=dataset_info)
st.text(dataset_info.getvalue())


# 1.3 Identify the missing value
st.subheader("Identifying the missing values")

st.write(dataset.isnull().sum())

# 1.3 Handlign the missing value
for column in dataset.columns:
    # this shoudl check if the column is numeric or not
    if pd.api.types.is_numeric_dtype(dataset[column]):
        dataset[column] = dataset[column].fillna(dataset[column].median())
    else:
        dataset[column] = dataset[column].fillna("Unknown")

csv_columns = dataset.columns.tolist()

st.subheader("Mean, Median and Standard Deviation of Exam_Score")
st.write("Mean:", np.mean(dataset["Exam_Score"]))
st.write("Median:", np.median(dataset["Exam_Score"]))
st.write("Standard deviation:", np.std(dataset["Exam_Score"]))


st.subheader("Maximum and Minimum Values of Hours_Studied")
st.write("Maximum hours studied:", np.max(dataset["Hours_Studied"]))
st.write("Minimum hours studied:", np.min(dataset["Hours_Studied"]))

st.subheader("Number of students scoring above 80 in Exam_Score")
st.write(
    "Students scoring above 80:",
    len(dataset[dataset["Exam_Score"] > 80]),
)

dataset["Study_Efficiency"] = dataset["Exam_Score"] / dataset["Hours_Studied"].replace(0, np.nan)


def decide_performance_category(score):
    if score >= 80:
        return "Excellent"
    elif score >= 60:
        return "Good"
    else:
        return "Needs Improvement"


dataset["Performance_Category"] = dataset["Exam_Score"].apply(decide_performance_category)


st.subheader("Study Efficiency and Performance Category")
st.dataframe(
    dataset[
        ["Hours_Studied", "Exam_Score", "Study_Efficiency", "Performance_Category"]
    ].head(10),
)   

st.header("2. Data Exploration and Visualization")
st.subheader("Display overall student statistics")
st.subheader("Average exam score:")
st.write(dataset["Exam_Score"].mean())
st.subheader("Average Attendance:")
st.write(dataset["Attendance"].mean())
st.subheader("Average Study Hours:")
st.write(dataset["Hours_Studied"].mean())
st.subheader("Overall Stats:")
st.write(dataset.describe())

filtered_dataset = dataset.copy()
for column in [
    "Gender",
    "Parental_Involvement",
    "Access_to_Resources",
    "Motivation_Level",
]:
    options = sorted(dataset[column].dropna().unique())
    selected = st.sidebar.multiselect(column.replace("_", " "), options, options)
    filtered_dataset = filtered_dataset[filtered_dataset[column].isin(selected)]

st.subheader("Filtered student records")
st.dataframe(filtered_dataset, width="stretch")
st.download_button(
    "Download filtered records",
    filtered_dataset.to_csv(index=False),
    "filtered_student_records.csv",
    "text/csv",
)

if filtered_dataset.empty:
    st.info("No records match the selected filters.")
else:
    chart_columns = st.columns(2)

    # using filteres dataset since the written as interactive filters
    with chart_columns[0]:
        average_by_gender = filtered_dataset.groupby("Gender")["Exam_Score"].mean()
        figure, axis = plt.subplots()
        axis.bar(average_by_gender.index, average_by_gender.values, color=["green", "orange"])
        axis.set_title("Average Exam Score based on Gender")
        st.pyplot(figure)
        plt.close(figure)

    with chart_columns[1]:
        category_counts = filtered_dataset["Performance_Category"].value_counts()
        figure, axis = plt.subplots()
        axis.pie(category_counts.values, labels=category_counts.index, autopct="%1.1f%%", colors=["red", "orange", "purple"])
        axis.set_title("Distribution of Students Across Performance Categories")
        st.pyplot(figure)
        plt.close(figure)

    with chart_columns[0]:
        figure, axis = plt.subplots()
        axis.hist(filtered_dataset["Exam_Score"], bins=10, edgecolor="red", color="yellow")
        axis.set_title("Distribution of Student Examination Scores")
        st.pyplot(figure)
        plt.close(figure)

    with chart_columns[1]:
        figure, axis = plt.subplots()
        axis.scatter(filtered_dataset["Hours_Studied"], filtered_dataset["Exam_Score"], color="blue")
        axis.set_title("Relationship between Study Hours and Exam Scores")
        st.pyplot(figure)
        plt.close(figure)

st.subheader("Average Exam Score based on different levels of Parental involvement")
st.write(
    filtered_dataset.groupby("Parental_Involvement")["Exam_Score"].mean().reset_index()
)

st.header("3. Database Programming and GUI")
connection = sqlite3.connect("student_performance.db")
cursor = connection.cursor()
cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table' AND name='Student'"
)
table_exists = cursor.fetchone()

# creating a table with necessary constraints 
# student id will be auto incremented 
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS Student (
        Student_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Age INTEGER CHECK (Age BETWEEN 1 AND 120),
        Hours_Studied INTEGER NOT NULL,
        Attendance INTEGER NOT NULL CHECK (Attendance BETWEEN 0 AND 100),
        Parental_Involvement TEXT NOT NULL DEFAULT 'Unknown',
        Access_to_Resources TEXT NOT NULL DEFAULT 'Unknown',
        Extracurricular_Activities TEXT NOT NULL DEFAULT 'Unknown',
        Sleep_Hours INTEGER NOT NULL DEFAULT 0 CHECK (Sleep_Hours BETWEEN 0 AND 24),
        Previous_Scores INTEGER NOT NULL DEFAULT 0 CHECK (Previous_Scores BETWEEN 0 AND 100),
        Motivation_Level TEXT NOT NULL DEFAULT 'Unknown',
        Internet_Access TEXT NOT NULL DEFAULT 'Unknown',
        Tutoring_Sessions INTEGER NOT NULL DEFAULT 0 CHECK (Tutoring_Sessions BETWEEN 0 AND 100),
        Family_Income TEXT NOT NULL DEFAULT 'Unknown',
        Teacher_Quality TEXT NOT NULL DEFAULT 'Unknown',
        School_Type TEXT NOT NULL DEFAULT 'Unknown',
        Peer_Influence TEXT NOT NULL DEFAULT 'Unknown',
        Physical_Activity INTEGER NOT NULL DEFAULT 0 CHECK (Physical_Activity BETWEEN 0 AND 100),
        Learning_Disabilities TEXT NOT NULL DEFAULT 'Unknown',
        Parental_Education_Level TEXT NOT NULL DEFAULT 'Unknown',
        Distance_from_Home TEXT NOT NULL DEFAULT 'Unknown',
        Gender TEXT NOT NULL,
        Exam_Score INTEGER NOT NULL CHECK (Exam_Score BETWEEN 0 AND 101)
    )
    """
)

if table_exists is None:

    # will run once until the dataset is inserted
    column_names = ["Student_ID", "Age", *csv_columns]
    valuess = ", ".join("?" for _ in column_names)
    csv_records = [
        (index + 101, None, *record)
        for index, record in enumerate(
            dataset[csv_columns].itertuples(index=False, name=None)
        )
    ]
    cursor.executemany(
        f"INSERT INTO Student ({', '.join(column_names)}) VALUES ({valuess})",
        csv_records,
    )
connection.commit()

with st.expander("Add a student"):
    with st.form("create_student"):
        gender = st.selectbox("Gender", sorted(dataset["Gender"].unique()))
        age = st.number_input("Age", min_value=1, max_value=120, step=1)
        hours = st.number_input("Hours studied", min_value=0, max_value=168, step=1)
        attendance = st.number_input("Attendance", min_value=0, max_value=100, step=1)
        score = st.number_input("Exam score", min_value=0, max_value=101, step=1)
        add_student = st.form_submit_button("Add student")

    if add_student:
        cursor.execute(
            """
            INSERT INTO Student (
                Gender, Age, Hours_Studied, Attendance,
                Parental_Involvement, Access_to_Resources, Extracurricular_Activities,
                Sleep_Hours, Previous_Scores, Motivation_Level, Internet_Access,
                Tutoring_Sessions, Family_Income, Teacher_Quality, School_Type,
                Peer_Influence, Physical_Activity, Learning_Disabilities,
                Parental_Education_Level, Distance_from_Home, Exam_Score
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                gender,
                age,
                hours,
                attendance,
                "Unknown",
                "Unknown",
                "Unknown",
                0,
                0,
                "Unknown",
                "Unknown",
                0,
                "Unknown",
                "Unknown",
                "Unknown",
                "Unknown",
                0,
                "Unknown",
                "Unknown",
                "Unknown",
                score,
            ),
        )
        connection.commit()
        st.success("Student record added.")

student_records = pd.read_sql_query(
    "SELECT * FROM Student ORDER BY Student_ID",
    connection,
)

if not student_records.empty:
    with st.expander("Update a student"):
        student_ids = student_records["Student_ID"].tolist()
        student_id = st.selectbox("Student ID to update", student_ids)
        student = student_records[student_records["Student_ID"] == student_id].iloc[0]
        with st.form("update_student"):
            updated_gender = st.selectbox(
                "Gender",
                sorted(dataset["Gender"].unique()),
                index=sorted(dataset["Gender"].unique()).index(student["Gender"]),
            )
            updated_age = st.number_input(
                "Age",
                min_value=1,
                max_value=120,
                value=None if pd.isna(student["Age"]) else int(student["Age"]),
            )
            updated_hours = st.number_input(
                "Hours studied",
                min_value=0,
                max_value=168,
                value=int(student["Hours_Studied"]),
                step=1,
            )
            updated_attendance = st.number_input(
                "Attendance",
                min_value=0,
                max_value=100,
                value=int(student["Attendance"]),
                step=1,
            )
            updated_score = st.number_input(
                "Exam score",
                min_value=0,
                max_value=101,
                value=int(student["Exam_Score"]),
                step=1,
            )
            update_student = st.form_submit_button("Update student")

        if update_student:
            if updated_age is None:
                st.error("Enter the student's age.")
            else:
                cursor.execute(
                    """
                    UPDATE Student
                    SET Gender = ?, Age = ?, Hours_Studied = ?, Attendance = ?, Exam_Score = ?
                    WHERE Student_ID = ?
                    """,
                    (
                        updated_gender,
                        updated_age,
                        updated_hours,
                        updated_attendance,
                        updated_score,
                        student_id,
                    ),
                )
                connection.commit()
                st.success("Student record updated.")

    with st.expander("Delete a student"):
        with st.form("delete_student"):
            delete_id = st.number_input("Student ID to delete", min_value=1, step=1)
            delete_student = st.form_submit_button("Delete student")

        if delete_student:
            cursor.execute("DELETE FROM Student WHERE Student_ID = ?", (delete_id,))
            connection.commit()
            if cursor.rowcount:
                st.success("Student record deleted.")
            else:
                st.error("Student ID was not found.")

with st.expander("Search for a student"):
    with st.form("search_student"):
        search_id = st.number_input("Student ID to search", min_value=1, step=1)
        search_student = st.form_submit_button("Search")

    if search_student:
        search_result = pd.read_sql_query(
            "SELECT * FROM Student WHERE Student_ID = ?",
            connection,
            params=(search_id,),
        )
        if search_result.empty:
            st.error("Student ID was not found.")
        else:
            st.dataframe(search_result, width="stretch")

st.subheader("Student records stored in SQLite")
st.dataframe(
    pd.read_sql_query("SELECT * FROM Student ORDER BY Student_ID", connection),
    width="stretch",
)
connection.close()
