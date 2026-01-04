import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

st.title("📊 Online Course Completion Analysis")

st.markdown("""
### 📌 Dataset Disclaimer
This dataset is a **sample / simulated dataset** created for analytical purposes.  
It is **not collected from any specific platform** such as Udemy, Coursera, or edX.

The goal of this analysis is to **understand learner behavior patterns** and provide  
**data-driven insights** that can help improve course completion rates on  
*any* online learning platform.
""")

st.subheader("Why This Analysis Matters")

st.markdown("""
Online learning platforms earn revenue when learners **stay engaged, complete courses, and enroll in more courses**.

This analysis helps platforms understand **why learners drop out**, such as:
- Low login activity  
- Poor video engagement  
- Skipped assignments  
- Courses being too difficult for beginners  

By identifying these patterns, platforms can:
- Improve course design  
- Support struggling learners early  
- Reduce dropouts and refunds  
- Increase course completion and learner satisfaction  

📈 **Result:** More completed courses → happier learners → higher repeat enrollments and revenue.
""")


df = pd.read_csv("data/Course_Completion_Prediction.csv")

st.subheader("First 5 Rows of Dataset")
st.write(df.head())

st.subheader("Completion Counts")
completion_counts = df['Completed'].value_counts()
completion_percent = df['Completed'].value_counts(normalize=True) * 100

st.write(completion_counts)
st.write(completion_percent)

st.subheader("Pie Chart: Completed vs Not Completed")
fig, ax = plt.subplots()
completion_counts.plot(
    kind='pie',
    autopct='%1.1f%%',
    colors=['#5cb85c', '#d9534f'],
    ax=ax
)
ax.set_ylabel("")
st.pyplot(fig)

st.subheader("Analysis: Course Completion Overview")
if completion_counts.get(1, 0) > completion_counts.get(0, 0):
    st.write("✅ Most learners complete the course, indicating strong engagement.")
else:
    st.write("⚠️ A significant number of learners do not complete the course.")

st.markdown("""
**Possible reasons for non-completion:**
- Low engagement or irregular logins  
- Difficulty understanding course content  
- Lack of motivation or time commitment  
- Skipped videos or assignments  
""")

st.subheader("Completion by Course Level")
fig, ax = plt.subplots()
sns.countplot(x='Course_Level', hue='Completed', data=df, palette='Set2', ax=ax)
st.pyplot(fig)

st.write("💡 Beginners may require additional guidance and structured support.")

st.subheader("Completion by Gender")
st.write(df['Gender'].value_counts())

fig, ax = plt.subplots()
sns.countplot(x='Gender', hue='Completed', data=df, palette='Set1', ax=ax)
st.pyplot(fig)

st.write("💡 Completion differences are minimal, suggesting equal learning potential.")

st.subheader("Login Frequency by Completion Status")
login_avg = df.groupby('Completed')['Login_Frequency'].mean()
st.write(login_avg)

fig, ax = plt.subplots()
sns.boxplot(x='Completed', y='Login_Frequency', data=df, palette='Set3', ax=ax)
st.pyplot(fig)

st.write(
    f"Learners who completed the course logged in more frequently "
    f"({login_avg[1]:.2f}) than non-completers ({login_avg[0]:.2f})."
)

st.subheader("Video Completion Rate by Completion Status")
video_avg = df.groupby('Completed')['Video_Completion_Rate'].mean()
st.write(video_avg)

fig, ax = plt.subplots()
sns.boxplot(x='Completed', y='Video_Completion_Rate', data=df, palette='Set2', ax=ax)
st.pyplot(fig)

st.write(
    f"Course completers watched a higher percentage of videos "
    f"({video_avg[1]:.2f}%) than non-completers ({video_avg[0]:.2f}%)."
)

st.subheader("Assignments Submitted by Completion Status")
assign_avg = df.groupby('Completed')['Assignments_Submitted'].mean()
st.write(assign_avg)

fig, ax = plt.subplots()
sns.boxplot(x='Completed', y='Assignments_Submitted', data=df, palette='Set1', ax=ax)
st.pyplot(fig)

st.write(
    f"Completers submitted more assignments "
    f"({assign_avg[1]:.2f}) compared to non-completers ({assign_avg[0]:.2f})."
)

st.subheader("Progress Percentage by Completion Status")
fig, ax = plt.subplots()
sns.histplot(
    df,
    x='Progress_Percentage',
    hue='Completed',
    bins=20,
    kde=True,
    palette='Set2',
    ax=ax
)
st.pyplot(fig)

st.write("Higher progress visibility strongly correlates with course completion.")

st.subheader("Recommendations to Improve Course Completion")
st.markdown("""
**Key recommendations applicable to any online learning platform:**

- Break long courses into smaller, milestone-based modules  
- Increase engagement with reminders, quizzes, and gamification  
- Provide mentorship, discussion forums, or live doubt sessions  
- Show clear progress indicators and achievements  
- Encourage assignment submissions with feedback and rewards  
""")
