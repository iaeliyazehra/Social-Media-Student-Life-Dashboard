import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

st.set_page_config(
    page_title="Beyond the Scroll",
    page_icon="📱",
    layout="wide"
)

# ---------------------------------------------------------------
# Load the data
# ---------------------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv("Social_media_impact_on_life.csv")

df = load_data()


# ---------------------------------------------------------------
# Page Title
# ---------------------------------------------------------------

st.markdown(":primary[**SOCIAL MEDIA & STUDENT LIFE**]")
st.title(":primary[Beyond the Scroll]")
st.write("Exploring how digital habits relate to students' sleep, stress, and academic performance.")
st.write("")
st.write("")

# ---------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------

st.sidebar.header("Explore the Data")
st.sidebar.write("Customize your analysis using the filters below.")
st.sidebar.divider()

academic_level = st.sidebar.multiselect(
    "Academic Level",
    df["Academic_Level"].unique(),
)

platform = st.sidebar.multiselect(
    "Social Media Platform",
    df["Primary_Platform"].unique()
)

min_hours = int(df["Daily_Usage_Hours"].min())
max_hours = int(df["Daily_Usage_Hours"].max())

usage = st.sidebar.slider(
    "Daily Usage Hours",
    min_hours,
    max_hours,
    (min_hours, max_hours)
)

filtered_df = df.copy()

if academic_level:
    filtered_df = filtered_df[filtered_df["Academic_Level"].isin(academic_level)]

if platform:
    filtered_df = filtered_df[filtered_df["Primary_Platform"].isin(platform)]

filtered_df = filtered_df[
    filtered_df["Daily_Usage_Hours"].between(usage[0], usage[1])
]

tab1, tab2 = st.tabs(["Data Analysis", "Findings & Solutions"])

with tab1:
    # ---------------------------------------------------------------
    # KPI Cards
    # ---------------------------------------------------------------

    st.header(":primary[Student Overview]")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Students", len(filtered_df), border=True)
    col2.metric("Average Daily Usage", round(filtered_df["Daily_Usage_Hours"].mean(), 2), border=True)
    col3.metric("Average Stress Score", round(filtered_df["Perceived_Stress_Score"].mean(), 2), border=True)
    col4.metric("Average GPA", round(filtered_df["Academic_Performance_GPA"].mean(), 2), border=True)


    # ---------------------------------------------------------------
    # Graphs
    # ---------------------------------------------------------------

    st.write("")
    st.write("")
    
    st.subheader(":primary[Digital Habits]")

    #Row 1

    col1, col2 = st.columns(2, gap="large")

    with col1:
        fig = px.histogram(filtered_df, x="Daily_Usage_Hours",
                           color_discrete_sequence=["#800020"])
        fig.update_layout(title="Daily Social Media Usage",
                          xaxis_title="Daily Usage Hours",
                          yaxis_title="Number of Students")
        st.plotly_chart(fig)



    with col2:
        counts = filtered_df["Primary_Platform"].value_counts()

        fig = px.bar(x=counts.values, y=counts.index,
                     orientation="h",
                     color_discrete_sequence=["#800020"])

        fig.update_layout(title="Most Used Social Media Platforms",
                          xaxis_title="Number of Students",
                          yaxis_title="Platform")

        st.plotly_chart(fig)    


    #Row 2

    st.divider()
    st.subheader(":primary[Academic Performance & Stress]")

    col1, col2 = st.columns(2, gap="large")

    with col1:
        fig = px.scatter(filtered_df,
                         x="Daily_Usage_Hours",
                         y="Academic_Performance_GPA",
                         color_discrete_sequence=["#800020"])

        fig.update_layout(title="Daily Usage vs GPA",
                          xaxis_title="Daily Usage Hours",
                          yaxis_title="GPA")

        st.plotly_chart(fig)


    with col2:
        stress = filtered_df.groupby("Daily_Usage_Hours")["Perceived_Stress_Score"].mean().reset_index()
        fig = px.line(stress,
                      x="Daily_Usage_Hours",
                      y="Perceived_Stress_Score",
                      markers=True,
                      color_discrete_sequence=["#800020"])

        fig.update_layout(title="Daily Usage vs Average Stress",
                          xaxis_title="Daily Usage Hours",
                          yaxis_title="Average Stress Score")

        st.plotly_chart(fig)


    #Row 3
    st.divider()
    st.subheader(":primary[Sleep & Wellbeing]")

    fig = px.box(filtered_df,
                 x="Late_Night_Usage",
                 y="Sleep_Quality_Score",
                 color_discrete_sequence=["#800020"])

    fig.update_layout(title="Late Night Usage vs Sleep Quality",
                      xaxis_title="Late Night Usage",
                      yaxis_title="Sleep Quality Score")

    st.plotly_chart(fig)



    # ---------------------------------------------------------------
    # Raw data checkbox
    # ---------------------------------------------------------------

    st.sidebar.divider()

    show_data = st.sidebar.checkbox("Show Raw Data")

    if show_data:
        st.subheader(":primary[Dataset]")
        st.dataframe(filtered_df)






with tab2:
    
    st.subheader(":primary[Key Findings]")

    st.markdown("""
- Students with higher social media usage tend to have lower GPAs.
- Higher daily social media usage is associated with increased stress levels.
- Students who use social media late at night tend to have poorer sleep quality.
""")


    st.write("")
    st.subheader(":primary[Recommended Solutions]")


    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown("""
        #### :primary[Reduce Social Media Usage & Improve Sleep]

        - Keep your phone in another room while studying.
        - Remove distracting and endless-scrolling apps.
        - Avoid social media at least 30 minutes before sleeping.
        """)

    with col2:
        st.markdown("""
        #### :primary[Increase Attention Span & Improve Focus]

        - Study for 25–30 minutes with a specific goal.
        - Take a 5-minute break without social media.
        - Gradually increase your focus time.
        - Avoid multitasking.
        - Learn to tolerate boredom without checking your phone.
        """)