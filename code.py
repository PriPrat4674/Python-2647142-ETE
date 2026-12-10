import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

import sqlite3


conn = sqlite3.connect('student_performance.db')

cursor = conn.cursor()
# load the dataset using pandas
# single interactive streamlit application titles, Student performance analytics and Management System ysing Numpy, Pandas, Matplotlib, Sqlite and Streamlit

# module1 - 
# 1. Load the dataset using poandas and display the first 10 student records
# 2.Display the dataset information
# 3. Identify and handle the missing values appropriately
# 4a. using numpy to calculate -> mean, median, standard deviation of Exam Score
# 4b. numpy to calculate -> Maximum and minimmum calues of Hours Studies
# 4c. numpy to calcualte -> number of students scoring above 80 in exam_score
# 5. Create new columns:
# 5a. Study Efficiency = Exam_Score / Hours_Studied
# 5b. Performance Category: Excellent (if Exam_Score greater than or equal to 80), Good if the Exam Score between 60 and 79
# 5c. Needs Improvement if the Exam Score below 60


dataset = pd.read_csv("StudentPerformanceFactors.csv")

# first 10 student records
print("First 10 student records are: ")
# print(dataset.head(10))

# print(dataset)

print("Information of the dataset is: ")
print(dataset.info())


print("The number of missing values is: ")
# print(dataset.isnull().sum())

# checking if the column has any missing valuess
# print("Exam Score")
# print(dataset['Exam_Score'].isnull().sum())

print("Statistics of the Exam Score: ")
print("Mean of the Exam Score: ", np.mean(dataset['Exam_Score']))
print("Median of the Exam Score: ", np.median(dataset['Exam_Score']))
print("Mode of the Exam Score: ", dataset['Exam_Score'].mode()[0])

print("Maximum Hours Studies  = ", np.max(dataset['Hours_Studied']))
print("Minimum Hours Studies  = ", np.min(dataset['Hours_Studied']))

print("Number of Students Scored above 80 in Exam Score is: ", dataset[dataset['Exam_Score'] > 80].shape[0])

# create two new columns
# study efficiency = dataset['Exam_Score'] / dataset['Hours_Studied']
dataset['Study_Efficiency'] = dataset['Exam_Score'] / dataset['Hours_Studied']

print("Study Efficiency: ")
print(dataset['Study_Efficiency'])

# performance category
# Excellent - Exam_Score greater than or equal to 80.
# Good: Exam_Score between 60 and 79
# Needs Improvement: Exam_Score below 60
def performance_category(score):
    if score >= 80:
        return 'Excellent'
    elif score >= 60 and score < 80:
        return 'Good'
    else:
        return 'Needs Improvement'

dataset['Performance_Category'] = dataset['Exam_Score'].apply(performance_category)

print("Performance Category: ")
# checking if all the categories are created correctly
# print(dataset[dataset['Performance_Category'] == 'Excellent'])
# print(dataset[dataset['Performance_Category'] == 'Good'])
print(dataset[dataset['Performance_Category'] == 'Needs Improvement'])

# display overall student statistics, including average exam score, average attendance, average study hours

import pandas as pd


print("Overall student statistics: ")
print(dataset.describe())
print()

print("Average Exam Score: ", dataset['Exam_Score'].mean())
print()

print("Average attendance Score: ", dataset['Attendance'].mean())
print()

print("Average Study Hours: ", dataset['Hours_Studied'].mean())


# Module 2 - Develop an interactive dashboard
# 1. Dispkay overall student statistics, including average exam score, average attendance, and average study hours
# 2. Provide interative filters based on: Gender, Parental Involvement, Access to Resources, Motivation Level
# 3. Generate the following visualization:
# 3a. Bar Chart: Average Exam Score based on Gender
# 3b. Pie Chart: Distribution of Student Across Performance Categories
# 3c. Histogram: Distribution of Student Examination Scores
# 3d. Scatter Plot: Relationship between Study Hours and Exam Scores
# 4. Display a comparative summary table showing average exam scoresbased on different levels of parental involvement.
# 5. Provide an option to download the filtered student records as a CSV file.


# bar chart based on average exam score based on gender
plt.bar(dataset.groupby('Gender')['Exam_Score'].mean().index, dataset.groupby('Gender')['Exam_Score'].mean().values)
plt.xlabel('Gender')
plt.ylabel('Average Exam Score')
plt.title('Average Exam Score based on Gender')
plt.show()

plt.pie(dataset['Performance_Category'].value_counts(), labels=dataset['Performance_Category'].value_counts().index, autopct='%1.1f%%')
plt.title('Distribution of Student Across Performance Categories')
plt.show()

plt.hist(dataset['Exam_Score'], bins=10, edgecolor='black')
plt.xlabel('Exam Score')
plt.ylabel('Number of Students')
plt.title('Distribution of Student Examination Scores')
plt.show()


plt.plot(dataset['Hours_Studied'], dataset['Exam_Score'], 'o')
plt.xlabel('Study Hours')
plt.ylabel('Exam Score')
plt.title('Relationship between Study Hours and Exam Scores')
plt.show()


# Module 3
# 1. integrate SQLite database functionality into the same streamlit applicaatio
# 2. create a student table with appropriate fileds from the given dataset
# 3. insert the student records from the CSV file into the dataset
# 4. implement the following CRUD operations through the streamlit GUI
# 4a. Create: Add new student records with details such as gender, age, hours studied, attendance, exam score
# 4b. Read: Display student records retrived from the SQLite.
# 4c. Update: Modify student details using Student ID
# 4d. Delete a Student Records using Student ID
# 5. Implement a search facility to retriebe student details using student id. Dispkay the updated student records in the streamlit application/

# Note - The original dataset does not contain a unique student id. Generate a unique student id for each student during database insertion. Use parameterised SQL queries for database oeprations.

cursor.execute('''CREATE TABLE IF NOT EXISTS Student 
( Student_ID INT PRIMARY KEY AUTO INCREMENT 101,
Hours_Studied INT NOT NULL,
Attendance INT NOT NULL CHECK (Attendance BETWEEN 0 and 100),
Parental_Involvement varchar2 NOT NULL,
Access_To_Resources varchar2 NOT NULL,
Extracurricular_Activities varchar2 NOT NULL,
Sleep_Hours INT NOT NULL CHECK (Sleep_Hours BETWEEN 0 and 24),
Previous_Scores INT NOT NULL CHECK (Previous_Scores BETWEEN 0 and 100),
Motivation_Level VARCHAR2 NOT NULL,
Internet_Access VARCHAR2 NOT NULL,
Tutoring_Session INT NOT NULL CHECK (Tutoring_Session BETWEEN 0 and100),
Family_Income VARCHAR2 NOT NULL,
Teacher_Quality VARCHAR2 NOT NULL,
School_Type VARCHAR2 NOT NULL,
Peer_Influence VARCHAR2 NOT NULL,
Physical_Activity INT NOT NULL CHECK (Physical_Activity BETWEEN 0 and 100),
Learning_Disabilities VARCHAR2 NOT NULL,
Parental_Education_Level VARCHAR2 NOT NULL,
Distance_From_Home VARCHAR2 NOT NULL,
Gender VARCHAR2 NOT NULL,
Exam_Score INT NOT NULL CHECK (Exam_Score BETWEEN 0 and 100);
''')

cursor.execute("")