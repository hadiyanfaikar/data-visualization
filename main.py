import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# =====================
# PAGE CONFIG
# =====================
st.set_page_config(
    page_title="Student Performance Analytics",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================
# CUSTOM CSS - MODERN DARK THEME (FIXED ALL COLORS)
# =====================
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    /* ==================== */
    /* GLOBAL TEXT COLORS */
    /* ==================== */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Force all text to be light colored */
    .main, .main * {
        color: #e2e8f0 !important;
    }
    
    /* Main app background */
    .stApp {
        background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #0f0f1a 100%);
    }
    
    /* ==================== */
    /* SIDEBAR - COMPLETE FIX */
    /* ==================== */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #16162a 0%, #0f0f1a 100%);
        border-right: 1px solid rgba(139, 92, 246, 0.3);
    }
    
    /* ALL sidebar text must be light */
    [data-testid="stSidebar"],
    [data-testid="stSidebar"] * {
        color: #e2e8f0 !important;
    }
    
    /* Sidebar headers */
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] .stMarkdown h2,
    [data-testid="stSidebar"] .stMarkdown h3 {
        color: #c4b5fd !important;
        -webkit-text-fill-color: #c4b5fd !important;
        background: none !important;
        font-weight: 600 !important;
    }
    
    /* Sidebar labels */
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] .stMarkdown p {
        color: #a5b4fc !important;
        font-weight: 500 !important;
    }
    
    /* Multiselect dropdown - DARK BACKGROUND */
    [data-testid="stSidebar"] [data-baseweb="select"] > div,
    [data-testid="stSidebar"] [data-testid="stMultiSelect"] > div > div,
    [data-baseweb="popover"] > div,
    [data-baseweb="menu"],
    [data-baseweb="select"] ul {
        background-color: #1e1e3f !important;
        border-color: rgba(139, 92, 246, 0.4) !important;
    }
    
    /* Dropdown options text */
    [data-baseweb="menu"] li,
    [data-baseweb="menu"] span,
    [data-baseweb="select"] li,
    [data-baseweb="popover"] li,
    [data-baseweb="popover"] span {
        color: #e2e8f0 !important;
        background-color: transparent !important;
    }
    
    [data-baseweb="menu"] li:hover,
    [data-baseweb="select"] li:hover {
        background-color: rgba(139, 92, 246, 0.3) !important;
    }
    
    /* Selected items in multiselect */
    [data-baseweb="tag"] {
        background-color: rgba(139, 92, 246, 0.4) !important;
        color: #ffffff !important;
    }
    
    [data-baseweb="tag"] span {
        color: #ffffff !important;
    }
    
    /* Input fields */
    [data-testid="stSidebar"] input,
    [data-testid="stSidebar"] [data-baseweb="input"] input {
        background-color: #1e1e3f !important;
        color: #ffffff !important;
        border-color: rgba(139, 92, 246, 0.4) !important;
    }
    
    /* Slider values */
    [data-testid="stSidebar"] .stSlider > div > div > div > div {
        color: #ffffff !important;
    }
    
    [data-testid="stSidebar"] [data-testid="stThumbValue"] {
        color: #ffffff !important;
        background-color: #8b5cf6 !important;
    }
    
    /* Checkbox */
    [data-testid="stSidebar"] .stCheckbox span {
        color: #e2e8f0 !important;
    }
    
    /* ==================== */
    /* MAIN CONTENT HEADERS - BRIGHT WHITE/CYAN */
    /* ==================== */
    header[data-testid="stHeader"] {
        background: linear-gradient(90deg, #0f0f1a 0%, #1a1a2e 50%, #0f0f1a 100%) !important;
        border-bottom: 1px solid rgba(139, 92, 246, 0.2);
    }
    
    /* Main title - gradient but still visible */
    .main h1,
    .stMarkdown h1,
    [data-testid="stMarkdownContainer"] h1 {
        background: linear-gradient(135deg, #22d3ee 0%, #a78bfa 50%, #fb923c 100%) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
        font-weight: 700 !important;
        font-size: 2.5rem !important;
    }
    
    /* H2 - Bright Cyan */
    .main h2,
    .stMarkdown h2,
    [data-testid="stMarkdownContainer"] h2 {
        color: #22d3ee !important;
        -webkit-text-fill-color: #22d3ee !important;
        background: none !important;
        font-weight: 600 !important;
    }
    
    /* H3 - Light Purple */
    .main h3,
    .stMarkdown h3,
    [data-testid="stMarkdownContainer"] h3 {
        color: #c4b5fd !important;
        -webkit-text-fill-color: #c4b5fd !important;
        background: none !important;
        font-weight: 600 !important;
    }
    
    /* H4 - Light Blue */
    .main h4,
    .stMarkdown h4,
    [data-testid="stMarkdownContainer"] h4 {
        color: #93c5fd !important;
        -webkit-text-fill-color: #93c5fd !important;
        background: none !important;
    }
    
    /* ==================== */
    /* METRIC CARDS */
    /* ==================== */
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, rgba(139, 92, 246, 0.2) 0%, rgba(6, 182, 212, 0.15) 100%);
        border: 1px solid rgba(139, 92, 246, 0.5);
        border-radius: 16px;
        padding: 20px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
    }
    
    [data-testid="stMetric"] label {
        color: #c4b5fd !important;
        font-size: 14px !important;
        font-weight: 600 !important;
    }
    
    [data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-size: 32px !important;
        font-weight: 700 !important;
    }
    
    [data-testid="stMetric"] [data-testid="stMetricDelta"] {
        color: #4ade80 !important;
    }
    
    [data-testid="stMetric"] [data-testid="stMetricDelta"] svg {
        fill: #4ade80 !important;
    }
    
    /* ==================== */
    /* TABS */
    /* ==================== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(139, 92, 246, 0.15);
        border-radius: 16px;
        padding: 10px;
        border: 1px solid rgba(139, 92, 246, 0.3);
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 10px;
        color: #c4b5fd !important;
        font-weight: 600;
        padding: 12px 24px;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(139, 92, 246, 0.25);
        color: #ffffff !important;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%) !important;
        color: #ffffff !important;
        box-shadow: 0 4px 15px rgba(139, 92, 246, 0.5);
    }
    
    /* ==================== */
    /* BUTTONS */
    /* ==================== */
    .stButton > button {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
        color: #ffffff !important;
        border: none;
        border-radius: 10px;
        padding: 12px 24px;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(99, 102, 241, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(99, 102, 241, 0.6);
    }
    
    .stDownloadButton > button {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: #ffffff !important;
        border: none;
        border-radius: 10px;
        width: 100%;
    }
    
    /* ==================== */
    /* INSIGHT & INFO CARDS */
    /* ==================== */
    .insight-box {
        background: linear-gradient(135deg, rgba(6, 182, 212, 0.2) 0%, rgba(139, 92, 246, 0.2) 100%);
        border-left: 4px solid #22d3ee;
        border-radius: 0 16px 16px 0;
        padding: 20px;
        margin: 16px 0;
        color: #ffffff !important;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
    }
    
    .insight-box * {
        color: #ffffff !important;
    }
    
    .insight-box strong {
        color: #67e8f9 !important;
    }
    
    .info-card {
        background: linear-gradient(135deg, rgba(139, 92, 246, 0.25) 0%, rgba(99, 102, 241, 0.2) 100%);
        border: 1px solid rgba(139, 92, 246, 0.5);
        border-radius: 20px;
        padding: 24px;
        margin: 12px 0;
        color: #ffffff !important;
    }
    
    .info-card * {
        color: #e2e8f0 !important;
    }
    
    .info-card h3 {
        color: #c4b5fd !important;
    }
    
    .info-card strong {
        color: #a5b4fc !important;
    }
    
    .info-card hr {
        border-color: rgba(139, 92, 246, 0.4) !important;
    }
    
    /* ==================== */
    /* DATAFRAMES & TABLES */
    /* ==================== */
    .stDataFrame {
        border-radius: 12px;
        overflow: hidden;
    }
    
    .stDataFrame [data-testid="stDataFrameResizable"] {
        background-color: #1e1e3f !important;
    }
    
    .stDataFrame th {
        background-color: rgba(139, 92, 246, 0.3) !important;
        color: #ffffff !important;
        font-weight: 600 !important;
    }
    
    .stDataFrame td {
        background-color: rgba(30, 30, 63, 0.8) !important;
        color: #e2e8f0 !important;
    }
    
    /* ==================== */
    /* SELECTBOX IN MAIN */
    /* ==================== */
    .main [data-baseweb="select"] > div {
        background-color: #1e1e3f !important;
        border-color: rgba(139, 92, 246, 0.4) !important;
    }
    
    .main [data-baseweb="select"] span,
    .main [data-baseweb="select"] input {
        color: #ffffff !important;
    }
    
    /* ==================== */
    /* PLOTLY CHART FIXES */
    /* ==================== */
    .js-plotly-plot .plotly .gtitle,
    .js-plotly-plot .plotly .xtitle,
    .js-plotly-plot .plotly .ytitle {
        fill: #e2e8f0 !important;
    }
    
    .js-plotly-plot .plotly .xtick text,
    .js-plotly-plot .plotly .ytick text {
        fill: #a5b4fc !important;
    }
    
    .js-plotly-plot .plotly .legendtext {
        fill: #e2e8f0 !important;
    }
    
    /* ==================== */
    /* DROPDOWN MENU FIX - COMPREHENSIVE */
    /* ==================== */
    
    /* Force dark background on ALL dropdown/popover elements */
    [data-baseweb="popover"] > div,
    [data-baseweb="popover"] > div > div,
    [data-baseweb="menu"],
    [data-baseweb="list"],
    [data-baseweb="select"] ul,
    [data-baseweb="select"] [role="listbox"],
    div[role="listbox"],
    [data-baseweb="popover"] [data-baseweb="menu"],
    [data-baseweb="popover"] ul {
        background: #1a1a2e !important;
        background-color: #1a1a2e !important;
        border: 1px solid rgba(139, 92, 246, 0.5) !important;
        border-radius: 10px !important;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5) !important;
    }
    
    /* All list items - white text on dark background */
    [data-baseweb="menu"] li,
    [data-baseweb="list"] li,
    [data-baseweb="select"] li,
    [role="option"],
    [data-baseweb="menu"] [role="option"],
    ul[role="listbox"] li,
    [data-baseweb="menu"] > li,
    [data-baseweb="popover"] li {
        background: #1a1a2e !important;
        background-color: #1a1a2e !important;
        color: #ffffff !important;
    }
    
    /* Hover state for list items */
    [data-baseweb="menu"] li:hover,
    [data-baseweb="list"] li:hover,
    [role="option"]:hover,
    ul[role="listbox"] li:hover,
    [data-baseweb="popover"] li:hover {
        background: rgba(139, 92, 246, 0.5) !important;
        background-color: rgba(139, 92, 246, 0.5) !important;
        color: #ffffff !important;
    }
    
    /* Selected/highlighted option */
    [role="option"][aria-selected="true"],
    [data-baseweb="menu"] li[aria-selected="true"] {
        background: rgba(99, 102, 241, 0.6) !important;
        background-color: rgba(99, 102, 241, 0.6) !important;
        color: #ffffff !important;
    }
    
    /* Input fields in selectbox */
    [data-baseweb="select"] input,
    [data-baseweb="input"] input,
    .stSelectbox input,
    [data-baseweb="base-input"] input {
        color: #ffffff !important;
        background: #1a1a2e !important;
        background-color: #1a1a2e !important;
        caret-color: #ffffff !important;
    }
    
    /* Selectbox container and value display */
    [data-baseweb="select"] > div,
    [data-baseweb="select"] > div > div,
    .stSelectbox > div > div {
        background: #1a1a2e !important;
        background-color: #1a1a2e !important;
        border-color: rgba(139, 92, 246, 0.5) !important;
    }
    
    /* Text inside selectbox */
    [data-baseweb="select"] span,
    [data-baseweb="select"] > div span,
    .stSelectbox span {
        color: #ffffff !important;
    }
    
    /* Dropdown arrow icon */
    [data-baseweb="select"] [data-baseweb="icon"],
    [data-baseweb="select"] svg {
        color: #a5b4fc !important;
        fill: #a5b4fc !important;
    }
    
    /* Clear/delete button in tags */
    [data-baseweb="tag"] svg {
        fill: #ffffff !important;
        color: #ffffff !important;
    }
    
    /* ==================== */
    /* MISC */
    /* ==================== */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, rgba(139, 92, 246, 0.6), rgba(6, 182, 212, 0.6), transparent);
        margin: 24px 0;
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    .streamlit-expanderHeader {
        background: rgba(139, 92, 246, 0.2);
        border-radius: 10px;
        color: #ffffff !important;
    }
    
    /* Footer text */
    .main > div:last-child p {
        color: #94a3b8 !important;
    }
    
    /* Alert/info boxes */
    .stAlert {
        background-color: rgba(139, 92, 246, 0.2) !important;
        color: #e2e8f0 !important;
    }
    
    .stAlert * {
        color: #e2e8f0 !important;
    }
</style>
""", unsafe_allow_html=True)


# =====================
# DATA LOADING
# =====================
@st.cache_data
def load_data():
    df = pd.read_csv("student_habits_performance.csv")
    # Create performance category
    df['performance_category'] = pd.cut(
        df['exam_score'],
        bins=[0, 50, 70, 85, 100],
        labels=['Low (<50)', 'Medium (50-70)', 'Good (70-85)', 'Excellent (>85)']
    )
    # Calculate total screen time
    df['total_screen_time'] = df['social_media_hours'] + df['netflix_hours']
    return df

# =====================
# INSIGHT GENERATOR
# =====================
def generate_insights(df):
    insights = []
    
    # Correlation insight
    corr = df['study_hours_per_day'].corr(df['exam_score'])
    if corr > 0.5:
        insights.append(f"📈 **Strong positive correlation** ({corr:.2f}) between study hours and exam scores - studying more leads to better results!")
    elif corr > 0.3:
        insights.append(f"📊 **Moderate positive correlation** ({corr:.2f}) between study hours and exam scores.")
    
    # High performers
    high_performers = len(df[df['exam_score'] >= 85]) / len(df) * 100
    insights.append(f"🏆 **{high_performers:.1f}%** of students are excellent performers (score ≥ 85)")
    
    # Study hours impact
    avg_study_high = df[df['exam_score'] >= 85]['study_hours_per_day'].mean()
    avg_study_low = df[df['exam_score'] < 50]['study_hours_per_day'].mean()
    insights.append(f"📚 Top performers study **{avg_study_high:.1f}h/day** on average vs **{avg_study_low:.1f}h/day** for struggling students")
    
    # Sleep insight
    optimal_sleep = df[(df['sleep_hours'] >= 6) & (df['sleep_hours'] <= 8)]['exam_score'].mean()
    poor_sleep = df[(df['sleep_hours'] < 6) | (df['sleep_hours'] > 9)]['exam_score'].mean()
    insights.append(f"😴 Students with **6-8 hours sleep** score **{optimal_sleep:.1f}** vs **{poor_sleep:.1f}** for others")
    
    # Attendance insight
    if df['attendance_percentage'].corr(df['exam_score']) > 0.3:
        insights.append(f"✅ **Attendance matters!** Strong link between class attendance and exam performance")
    
    return insights

# =====================
# MAIN APP
# =====================
def main():
    df = load_data()
    
    # =====================
    # HEADER
    # =====================
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1 style="font-size: 3rem; margin-bottom: 0;">🎓 Student Performance Analytics</h1>
        <p style="color: #a5b4fc; font-size: 1.2rem; margin-top: 10px;">
            Interactive Dashboard for Exploring Student Habits & Academic Performance
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # =====================
    # SIDEBAR FILTERS
    # =====================
    with st.sidebar:
        st.markdown("## 🔍 Filters")
        st.markdown("Customize your data exploration")
        st.markdown("---")
        
        # Gender filter
        gender_options = df['gender'].unique().tolist()
        selected_gender = st.multiselect(
            "👤 Gender",
            options=gender_options,
            default=gender_options,
            help="Select one or more genders"
        )
        
        # Age range
        age_min, age_max = int(df['age'].min()), int(df['age'].max())
        selected_age = st.slider(
            "🎂 Age Range",
            min_value=age_min,
            max_value=age_max,
            value=(age_min, age_max)
        )
        
        # Diet Quality
        diet_options = df['diet_quality'].unique().tolist()
        selected_diet = st.multiselect(
            "🥗 Diet Quality",
            options=diet_options,
            default=diet_options
        )
        
        # Parental Education
        edu_options = df['parental_education_level'].unique().tolist()
        selected_edu = st.multiselect(
            "🎓 Parental Education",
            options=edu_options,
            default=edu_options
        )
        
        # Internet Quality
        internet_options = df['internet_quality'].unique().tolist()
        selected_internet = st.multiselect(
            "🌐 Internet Quality",
            options=internet_options,
            default=internet_options
        )
        
        # Study Hours Range
        study_min, study_max = float(df['study_hours_per_day'].min()), float(df['study_hours_per_day'].max())
        selected_study = st.slider(
            "📚 Study Hours/Day",
            min_value=study_min,
            max_value=study_max,
            value=(study_min, study_max),
            step=0.5
        )
        
        # Exam Score Range
        score_min, score_max = float(df['exam_score'].min()), float(df['exam_score'].max())
        selected_score = st.slider(
            "📝 Exam Score Range",
            min_value=score_min,
            max_value=score_max,
            value=(score_min, score_max),
            step=1.0
        )
        
        # Part Time Job
        st.markdown("### 💼 Activities")
        include_job = st.checkbox("Part Time Job", value=True)
        no_job = st.checkbox("No Part Time Job", value=True)
        
        include_extra = st.checkbox("Extracurricular", value=True)
        no_extra = st.checkbox("No Extracurricular", value=True)
        
        st.markdown("---")
        
        # Reset button
        if st.button("🔄 Reset All Filters", use_container_width=True):
            st.rerun()
        
        st.markdown("---")
    
    # =====================
    # APPLY FILTERS (with empty filter handling)
    # =====================
    
    # Handle empty filters - use all options if empty
    if not selected_gender:
        selected_gender = df['gender'].unique().tolist()
        st.sidebar.warning("⚠️ Gender filter empty, showing all")
    
    if not selected_diet:
        selected_diet = df['diet_quality'].unique().tolist()
        st.sidebar.warning("⚠️ Diet Quality filter empty, showing all")
    
    if not selected_edu:
        selected_edu = df['parental_education_level'].unique().tolist()
        st.sidebar.warning("⚠️ Parental Education filter empty, showing all")
    
    if not selected_internet:
        selected_internet = df['internet_quality'].unique().tolist()
        st.sidebar.warning("⚠️ Internet Quality filter empty, showing all")
    
    # Job filter - handle empty
    job_filter = []
    if include_job:
        job_filter.append('Yes')
    if no_job:
        job_filter.append('No')
    if not job_filter:
        job_filter = ['Yes', 'No']
        st.sidebar.warning("⚠️ Job filter empty, showing all")
    
    # Extracurricular filter - handle empty
    extra_filter = []
    if include_extra:
        extra_filter.append('Yes')
    if no_extra:
        extra_filter.append('No')
    if not extra_filter:
        extra_filter = ['Yes', 'No']
        st.sidebar.warning("⚠️ Extracurricular filter empty, showing all")
    
    # Apply all filters
    filtered_df = df[
        (df['gender'].isin(selected_gender)) &
        (df['age'] >= selected_age[0]) &
        (df['age'] <= selected_age[1]) &
        (df['diet_quality'].isin(selected_diet)) &
        (df['parental_education_level'].isin(selected_edu)) &
        (df['internet_quality'].isin(selected_internet)) &
        (df['study_hours_per_day'] >= selected_study[0]) &
        (df['study_hours_per_day'] <= selected_study[1]) &
        (df['exam_score'] >= selected_score[0]) &
        (df['exam_score'] <= selected_score[1]) &
        (df['part_time_job'].isin(job_filter)) &
        (df['extracurricular_participation'].isin(extra_filter))
    ]
    
    # Check if filtered data is empty
    if len(filtered_df) == 0:
        st.error("❌ No data matches your filter criteria. Please adjust your filters.")
        st.stop()
    
    # Download button in sidebar
    with st.sidebar:
        csv = filtered_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Filtered Data",
            data=csv,
            file_name="filtered_student_data.csv",
            mime="text/csv",
            use_container_width=True
        )
        
        st.markdown(f"""
        <div style="text-align: center; padding: 10px; background: rgba(99, 102, 241, 0.1); border-radius: 8px; margin-top: 10px;">
            <span style="color: #a5b4fc;">Showing</span><br>
            <span style="font-size: 24px; font-weight: bold; color: #8b5cf6;">{len(filtered_df)}</span><br>
            <span style="color: #a5b4fc;">of {len(df)} students</span>
        </div>
        """, unsafe_allow_html=True)
    
    # =====================
    # KPI METRICS
    # =====================
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric(
            label="👥 Total Students",
            value=f"{len(filtered_df):,}",
            delta=f"{len(filtered_df) - len(df)} from total" if len(filtered_df) != len(df) else None
        )
    
    with col2:
        avg_score = filtered_df['exam_score'].mean()
        st.metric(
            label="📊 Average Score",
            value=f"{avg_score:.1f}",
            delta=f"{avg_score - df['exam_score'].mean():+.1f} vs all"
        )
    
    with col3:
        high_perf = len(filtered_df[filtered_df['exam_score'] >= 85])
        st.metric(
            label="🏆 Excellent (≥85)",
            value=f"{high_perf}",
            delta=f"{high_perf/len(filtered_df)*100:.1f}%" if len(filtered_df) > 0 else "0%"
        )
    
    with col4:
        avg_study = filtered_df['study_hours_per_day'].mean()
        st.metric(
            label="📚 Avg Study Hours",
            value=f"{avg_study:.1f}h",
            delta=f"{avg_study - df['study_hours_per_day'].mean():+.1f}h vs all"
        )
    
    with col5:
        avg_attendance = filtered_df['attendance_percentage'].mean()
        st.metric(
            label="✅ Avg Attendance",
            value=f"{avg_attendance:.1f}%",
            delta=f"{avg_attendance - df['attendance_percentage'].mean():+.1f}% vs all"
        )
    
    st.markdown("---")
    
    # =====================
    # TABS
    # =====================
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📊 Overview",
        "📚 Study Analysis", 
        "🌙 Lifestyle Impact",
        "👥 Demographics",
        "🔗 Correlations",
        "🔍 Student Explorer"
    ])
    
    # Color palette
    colors = px.colors.sequential.Plasma
    category_colors = {'Low (<50)': '#ef4444', 'Medium (50-70)': '#f59e0b', 
                       'Good (70-85)': '#06b6d4', 'Excellent (>85)': '#10b981'}
    
    # =====================
    # TAB 1: OVERVIEW
    # =====================
    with tab1:
        st.markdown("### 📊 Performance Overview")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Exam Score Distribution
            fig_dist = px.histogram(
                filtered_df, 
                x='exam_score',
                nbins=30,
                color_discrete_sequence=['#8b5cf6'],
                title='📈 Exam Score Distribution'
            )
            fig_dist.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0'),
                xaxis_title='Exam Score',
                yaxis_title='Number of Students',
                showlegend=False
            )
            fig_dist.add_vline(x=filtered_df['exam_score'].mean(), line_dash="dash", 
                              line_color="#06b6d4", annotation_text=f"Mean: {filtered_df['exam_score'].mean():.1f}")
            st.plotly_chart(fig_dist, use_container_width=True)
        
        with col2:
            # Performance Categories Donut
            perf_counts = filtered_df['performance_category'].value_counts()
            fig_donut = go.Figure(data=[go.Pie(
                labels=perf_counts.index,
                values=perf_counts.values,
                hole=0.6,
                marker_colors=[category_colors.get(cat, '#6366f1') for cat in perf_counts.index]
            )])
            fig_donut.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                title='🎯 Performance Categories',
                font=dict(color='#e2e8f0'),
                annotations=[dict(text=f'{len(filtered_df)}<br>Students', x=0.5, y=0.5, 
                                 font_size=16, showarrow=False, font_color='#e2e8f0')]
            )
            st.plotly_chart(fig_donut, use_container_width=True)
        
        col3, col4 = st.columns(2)
        
        with col3:
            # Score by Gender
            gender_scores = filtered_df.groupby('gender')['exam_score'].agg(['mean', 'median', 'std']).reset_index()
            fig_gender = px.bar(
                gender_scores,
                x='gender',
                y='mean',
                color='gender',
                title='👤 Average Score by Gender',
                color_discrete_sequence=['#06b6d4', '#8b5cf6', '#f59e0b'],
                error_y='std'
            )
            fig_gender.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0'),
                showlegend=False,
                xaxis_title='Gender',
                yaxis_title='Average Exam Score'
            )
            st.plotly_chart(fig_gender, use_container_width=True)
        
        with col4:
            # Top Insights
            st.markdown("### 💡 Key Insights")
            insights = generate_insights(filtered_df)
            for insight in insights[:4]:
                st.markdown(f"""
                <div class="insight-box">
                    {insight}
                </div>
                """, unsafe_allow_html=True)
    
    # =====================
    # TAB 2: STUDY ANALYSIS
    # =====================
    with tab2:
        st.markdown("### 📚 Study Habits Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Study Hours vs Exam Score Scatter
            fig_scatter = px.scatter(
                filtered_df,
                x='study_hours_per_day',
                y='exam_score',
                color='performance_category',
                size='attendance_percentage',
                hover_data=['student_id', 'age', 'gender'],
                title='📖 Study Hours vs Exam Score',
                color_discrete_map=category_colors,
                trendline='ols'
            )
            fig_scatter.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0'),
                xaxis_title='Study Hours per Day',
                yaxis_title='Exam Score'
            )
            fig_scatter.update_traces(marker=dict(line=dict(width=1, color='white')))
            st.plotly_chart(fig_scatter, use_container_width=True)
        
        with col2:
            # Attendance vs Performance
            fig_attendance = px.scatter(
                filtered_df,
                x='attendance_percentage',
                y='exam_score',
                color='gender',
                size='study_hours_per_day',
                hover_data=['student_id', 'diet_quality'],
                title='✅ Attendance vs Performance',
                color_discrete_sequence=['#06b6d4', '#8b5cf6', '#f59e0b'],
                trendline='ols'
            )
            fig_attendance.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0'),
                xaxis_title='Attendance %',
                yaxis_title='Exam Score'
            )
            st.plotly_chart(fig_attendance, use_container_width=True)
        
        # Study Hours Box Plot by Performance
        fig_box = px.box(
            filtered_df,
            x='performance_category',
            y='study_hours_per_day',
            color='performance_category',
            title='📊 Study Hours Distribution by Performance Category',
            color_discrete_map=category_colors,
            category_orders={'performance_category': ['Low (<50)', 'Medium (50-70)', 'Good (70-85)', 'Excellent (>85)']}
        )
        fig_box.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#e2e8f0'),
            showlegend=False,
            xaxis_title='Performance Category',
            yaxis_title='Study Hours per Day'
        )
        st.plotly_chart(fig_box, use_container_width=True)
        
        # Study pattern insight
        st.markdown(f"""
        <div class="insight-box">
            <strong>📊 Study Pattern Analysis:</strong><br>
            Students studying <strong>{filtered_df[filtered_df['exam_score'] >= 85]['study_hours_per_day'].mean():.1f} hours/day</strong> 
            on average achieve excellent scores (≥85), while those studying less than 
            <strong>{filtered_df[filtered_df['exam_score'] < 50]['study_hours_per_day'].mean():.1f} hours/day</strong> 
            tend to score below 50.
        </div>
        """, unsafe_allow_html=True)
    
    # =====================
    # TAB 3: LIFESTYLE IMPACT
    # =====================
    with tab3:
        st.markdown("### 🌙 Lifestyle & Wellness Impact")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Sleep vs Performance
            fig_sleep = px.scatter(
                filtered_df,
                x='sleep_hours',
                y='exam_score',
                color='diet_quality',
                size='exercise_frequency',
                hover_data=['student_id', 'mental_health_rating'],
                title='😴 Sleep Hours vs Performance',
                color_discrete_sequence=['#ef4444', '#f59e0b', '#10b981']
            )
            fig_sleep.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0')
            )
            # Add optimal sleep zone
            fig_sleep.add_vrect(x0=6, x1=8, fillcolor="rgba(16, 185, 129, 0.1)", 
                               layer="below", line_width=0,
                               annotation_text="Optimal Sleep Zone", annotation_position="top left")
            st.plotly_chart(fig_sleep, use_container_width=True)
        
        with col2:
            # Screen Time Impact
            screen_data = filtered_df.groupby('performance_category').agg({
                'social_media_hours': 'mean',
                'netflix_hours': 'mean'
            }).reset_index()
            
            fig_screen = go.Figure()
            fig_screen.add_trace(go.Bar(
                name='Social Media', x=screen_data['performance_category'], 
                y=screen_data['social_media_hours'], marker_color='#8b5cf6'
            ))
            fig_screen.add_trace(go.Bar(
                name='Netflix', x=screen_data['performance_category'], 
                y=screen_data['netflix_hours'], marker_color='#f59e0b'
            ))
            fig_screen.update_layout(
                barmode='stack',
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                title='📱 Screen Time by Performance',
                font=dict(color='#e2e8f0'),
                xaxis_title='Performance Category',
                yaxis_title='Hours per Day'
            )
            st.plotly_chart(fig_screen, use_container_width=True)
        
        col3, col4 = st.columns(2)
        
        with col3:
            # Diet Quality Impact
            diet_scores = filtered_df.groupby('diet_quality')['exam_score'].mean().reset_index()
            diet_scores = diet_scores.sort_values('exam_score', ascending=True)
            
            fig_diet = px.bar(
                diet_scores,
                y='diet_quality',
                x='exam_score',
                orientation='h',
                title='🥗 Diet Quality Impact on Performance',
                color='exam_score',
                color_continuous_scale='Viridis'
            )
            fig_diet.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0'),
                showlegend=False,
                xaxis_title='Average Exam Score',
                yaxis_title='Diet Quality'
            )
            st.plotly_chart(fig_diet, use_container_width=True)
        
        with col4:
            # Lifestyle Radar for Performance Groups
            lifestyle_metrics = ['study_hours_per_day', 'sleep_hours', 'exercise_frequency', 
                               'mental_health_rating', 'attendance_percentage']
            
            # Normalize data for radar
            high_perf = filtered_df[filtered_df['exam_score'] >= 85][lifestyle_metrics].mean()
            low_perf = filtered_df[filtered_df['exam_score'] < 50][lifestyle_metrics].mean()
            
            # Normalize to 0-1 scale
            max_vals = filtered_df[lifestyle_metrics].max()
            high_perf_norm = (high_perf / max_vals * 100).tolist()
            low_perf_norm = (low_perf / max_vals * 100).tolist()
            
            categories = ['Study Hours', 'Sleep', 'Exercise', 'Mental Health', 'Attendance']
            
            fig_radar = go.Figure()
            fig_radar.add_trace(go.Scatterpolar(
                r=high_perf_norm + [high_perf_norm[0]],
                theta=categories + [categories[0]],
                fill='toself',
                name='High Performers (≥85)',
                line_color='#10b981',
                fillcolor='rgba(16, 185, 129, 0.3)'
            ))
            fig_radar.add_trace(go.Scatterpolar(
                r=low_perf_norm + [low_perf_norm[0]],
                theta=categories + [categories[0]],
                fill='toself',
                name='Low Performers (<50)',
                line_color='#ef4444',
                fillcolor='rgba(239, 68, 68, 0.3)'
            ))
            fig_radar.update_layout(
                polar=dict(
                    radialaxis=dict(visible=True, range=[0, 100]),
                    bgcolor='rgba(0,0,0,0)'
                ),
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                title='🎯 Lifestyle Comparison: High vs Low Performers',
                font=dict(color='#e2e8f0'),
                showlegend=True
            )
            st.plotly_chart(fig_radar, use_container_width=True)
        
        # Mental Health vs Performance
        fig_mental = px.violin(
            filtered_df,
            x='mental_health_rating',
            y='exam_score',
            color='mental_health_rating',
            title='🧠 Mental Health Rating vs Performance Distribution',
            color_discrete_sequence=px.colors.sequential.Plasma
        )
        fig_mental.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#e2e8f0'),
            showlegend=False
        )
        st.plotly_chart(fig_mental, use_container_width=True)
    
    # =====================
    # TAB 4: DEMOGRAPHICS
    # =====================
    with tab4:
        st.markdown("### 👥 Demographic Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Age Distribution with Score Overlay
            fig_age = make_subplots(specs=[[{"secondary_y": True}]])
            
            # Histogram for age
            age_counts = filtered_df['age'].value_counts().sort_index()
            fig_age.add_trace(
                go.Bar(x=age_counts.index, y=age_counts.values, name='Count', 
                      marker_color='#6366f1', opacity=0.7),
                secondary_y=False
            )
            
            # Line for average score
            age_scores = filtered_df.groupby('age')['exam_score'].mean()
            fig_age.add_trace(
                go.Scatter(x=age_scores.index, y=age_scores.values, name='Avg Score',
                          line=dict(color='#f59e0b', width=3), mode='lines+markers'),
                secondary_y=True
            )
            
            fig_age.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                title='🎂 Age Distribution & Performance',
                font=dict(color='#e2e8f0')
            )
            fig_age.update_yaxes(title_text="Number of Students", secondary_y=False)
            fig_age.update_yaxes(title_text="Average Score", secondary_y=True)
            st.plotly_chart(fig_age, use_container_width=True)
        
        with col2:
            # Parental Education Sunburst
            edu_perf = filtered_df.groupby(['parental_education_level', 'performance_category']).size().reset_index(name='count')
            
            fig_sunburst = px.sunburst(
                edu_perf,
                path=['parental_education_level', 'performance_category'],
                values='count',
                title='🎓 Parental Education → Performance',
                color='count',
                color_continuous_scale='Viridis'
            )
            fig_sunburst.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0')
            )
            st.plotly_chart(fig_sunburst, use_container_width=True)
        
        # Heatmap: Cross-category analysis
        st.markdown("#### 🔥 Performance Heatmap")
        
        # Create pivot for heatmap
        heatmap_data = filtered_df.pivot_table(
            values='exam_score',
            index='parental_education_level',
            columns='diet_quality',
            aggfunc='mean'
        )
        
        fig_heatmap = px.imshow(
            heatmap_data,
            title='Average Score: Parental Education × Diet Quality',
            color_continuous_scale='RdYlGn',
            aspect='auto',
            text_auto='.1f'
        )
        fig_heatmap.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#e2e8f0'),
            xaxis_title='Diet Quality',
            yaxis_title='Parental Education'
        )
        fig_heatmap.update_traces(textfont=dict(color='white', size=14))
        st.plotly_chart(fig_heatmap, use_container_width=True)
        
        # Part-time job and extracurricular impact
        col3, col4 = st.columns(2)
        
        with col3:
            job_scores = filtered_df.groupby('part_time_job')['exam_score'].agg(['mean', 'std', 'count']).reset_index()
            fig_job = px.bar(
                job_scores, x='part_time_job', y='mean',
                error_y='std', color='part_time_job',
                title='💼 Part-Time Job Impact',
                color_discrete_sequence=['#10b981', '#ef4444']
            )
            fig_job.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0'),
                showlegend=False
            )
            st.plotly_chart(fig_job, use_container_width=True)
        
        with col4:
            extra_scores = filtered_df.groupby('extracurricular_participation')['exam_score'].agg(['mean', 'std', 'count']).reset_index()
            fig_extra = px.bar(
                extra_scores, x='extracurricular_participation', y='mean',
                error_y='std', color='extracurricular_participation',
                title='🎭 Extracurricular Impact',
                color_discrete_sequence=['#06b6d4', '#8b5cf6']
            )
            fig_extra.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0'),
                showlegend=False
            )
            st.plotly_chart(fig_extra, use_container_width=True)
    
    # =====================
    # TAB 5: CORRELATIONS
    # =====================
    with tab5:
        st.markdown("### 🔗 Correlation Analysis")
        
        # Correlation Matrix
        numeric_cols = ['study_hours_per_day', 'social_media_hours', 'netflix_hours', 
                       'attendance_percentage', 'sleep_hours', 'exercise_frequency',
                       'mental_health_rating', 'exam_score', 'age']
        
        corr_matrix = filtered_df[numeric_cols].corr()
        
        # Use Heatmap from go for better text control
        fig_corr = go.Figure(data=go.Heatmap(
            z=corr_matrix.values,
            x=corr_matrix.columns,
            y=corr_matrix.index,
            colorscale='Viridis',
            zmin=-1, zmax=1,
            text=np.round(corr_matrix.values, 2),
            texttemplate='%{text}',
            textfont=dict(color='white', size=10),
            hovertemplate='%{x}<br>%{y}<br>Correlation: %{z:.2f}<extra></extra>',
            colorbar=dict(
                title=dict(text='Correlation', font=dict(color='#e2e8f0')),
                tickfont=dict(color='#e2e8f0')
            )
        ))
        
        fig_corr.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            title=dict(text='📊 Full Correlation Matrix', font=dict(color='#22d3ee')),
            font=dict(color='#e2e8f0'),
            height=550,
            xaxis=dict(tickfont=dict(color='#e2e8f0'), tickangle=45),
            yaxis=dict(tickfont=dict(color='#e2e8f0'))
        )
        st.plotly_chart(fig_corr, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Top correlations with exam score
            exam_corr = corr_matrix['exam_score'].drop('exam_score').sort_values()
            
            fig_top_corr = go.Figure()
            colors = ['#10b981' if x > 0 else '#ef4444' for x in exam_corr.values]
            
            fig_top_corr.add_trace(go.Bar(
                y=exam_corr.index,
                x=exam_corr.values,
                orientation='h',
                marker_color=colors
            ))
            fig_top_corr.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                title='🎯 Factors Correlated with Exam Score',
                font=dict(color='#e2e8f0'),
                xaxis_title='Correlation Coefficient',
                yaxis_title=''
            )
            fig_top_corr.add_vline(x=0, line_dash="dash", line_color="white")
            st.plotly_chart(fig_top_corr, use_container_width=True)
        
        with col2:
            # Scatter Matrix
            scatter_cols = ['study_hours_per_day', 'sleep_hours', 'attendance_percentage', 'exam_score']
            fig_scatter_matrix = px.scatter_matrix(
                filtered_df,
                dimensions=scatter_cols,
                color='performance_category',
                color_discrete_map=category_colors,
                title='🔍 Pair Plot: Key Variables'
            )
            fig_scatter_matrix.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0'),
                height=500
            )
            fig_scatter_matrix.update_traces(diagonal_visible=False, showupperhalf=False)
            st.plotly_chart(fig_scatter_matrix, use_container_width=True)
        
        # Parallel Coordinates
        st.markdown("#### 📐 Parallel Coordinates Plot")
        parallel_cols = ['study_hours_per_day', 'sleep_hours', 'attendance_percentage', 
                        'mental_health_rating', 'exam_score']
        
        fig_parallel = px.parallel_coordinates(
            filtered_df,
            dimensions=parallel_cols,
            color='exam_score',
            color_continuous_scale='Viridis',
            title='Multi-dimensional View of Student Profiles'
        )
        fig_parallel.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#e2e8f0')
        )
        st.plotly_chart(fig_parallel, use_container_width=True)
    
    # =====================
    # TAB 6: STUDENT EXPLORER
    # =====================
    with tab6:
        st.markdown("### 🔍 Individual Student Explorer")
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            # Student selector
            selected_student = st.selectbox(
                "Select Student ID",
                options=filtered_df['student_id'].tolist(),
                help="Choose a student to view detailed profile"
            )
            
            if selected_student:
                student = filtered_df[filtered_df['student_id'] == selected_student].iloc[0]
                
                # Student Profile Card
                st.markdown(f"""
                <div class="info-card">
                    <h3 style="color: #8b5cf6; margin-top: 0;">👤 {student['student_id']}</h3>
                    <hr style="border-color: rgba(139, 92, 246, 0.3);">
                    <p><strong>Age:</strong> {student['age']} years</p>
                    <p><strong>Gender:</strong> {student['gender']}</p>
                    <p><strong>Exam Score:</strong> <span style="font-size: 24px; color: {'#10b981' if student['exam_score'] >= 70 else '#ef4444'};">{student['exam_score']}</span></p>
                    <p><strong>Category:</strong> {student['performance_category']}</p>
                    <hr style="border-color: rgba(139, 92, 246, 0.3);">
                    <p><strong>📚 Study:</strong> {student['study_hours_per_day']}h/day</p>
                    <p><strong>✅ Attendance:</strong> {student['attendance_percentage']}%</p>
                    <p><strong>😴 Sleep:</strong> {student['sleep_hours']}h</p>
                    <p><strong>🏃 Exercise:</strong> {student['exercise_frequency']}x/week</p>
                    <p><strong>🧠 Mental Health:</strong> {student['mental_health_rating']}/10</p>
                    <hr style="border-color: rgba(139, 92, 246, 0.3);">
                    <p><strong>📱 Social Media:</strong> {student['social_media_hours']}h</p>
                    <p><strong>🎬 Netflix:</strong> {student['netflix_hours']}h</p>
                    <p><strong>💼 Part-time Job:</strong> {student['part_time_job']}</p>
                    <p><strong>🎭 Extracurricular:</strong> {student['extracurricular_participation']}</p>
                </div>
                """, unsafe_allow_html=True)
        
        with col2:
            if selected_student:
                student = filtered_df[filtered_df['student_id'] == selected_student].iloc[0]
                
                # Comparison Radar
                avg_values = filtered_df[['study_hours_per_day', 'sleep_hours', 'attendance_percentage', 
                                         'exercise_frequency', 'mental_health_rating']].mean()
                student_values = student[['study_hours_per_day', 'sleep_hours', 'attendance_percentage',
                                         'exercise_frequency', 'mental_health_rating']]
                
                # Normalize
                max_vals = filtered_df[['study_hours_per_day', 'sleep_hours', 'attendance_percentage',
                                       'exercise_frequency', 'mental_health_rating']].max()
                
                avg_norm = (avg_values / max_vals * 100).tolist()
                student_norm = (student_values / max_vals * 100).tolist()
                
                categories = ['Study Hours', 'Sleep', 'Attendance', 'Exercise', 'Mental Health']
                
                fig_compare = go.Figure()
                fig_compare.add_trace(go.Scatterpolar(
                    r=avg_norm + [avg_norm[0]],
                    theta=categories + [categories[0]],
                    fill='toself',
                    name='Average Student',
                    line_color='#6366f1',
                    fillcolor='rgba(99, 102, 241, 0.3)'
                ))
                fig_compare.add_trace(go.Scatterpolar(
                    r=student_norm + [student_norm[0]],
                    theta=categories + [categories[0]],
                    fill='toself',
                    name=f'{selected_student}',
                    line_color='#f59e0b',
                    fillcolor='rgba(245, 158, 11, 0.3)'
                ))
                fig_compare.update_layout(
                    polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
                    template='plotly_dark',
                    paper_bgcolor='rgba(0,0,0,0)',
                    title=f'📊 {selected_student} vs Average Student',
                    font=dict(color='#e2e8f0')
                )
                st.plotly_chart(fig_compare, use_container_width=True)
                
                # Similar Students
                st.markdown("#### 👥 Similar Students")
                
                # Find similar students based on study hours and score
                similar = filtered_df[
                    (abs(filtered_df['study_hours_per_day'] - student['study_hours_per_day']) < 1) &
                    (abs(filtered_df['exam_score'] - student['exam_score']) < 10) &
                    (filtered_df['student_id'] != selected_student)
                ].head(5)
                
                if len(similar) > 0:
                    st.dataframe(
                        similar[['student_id', 'age', 'gender', 'study_hours_per_day', 
                                'attendance_percentage', 'exam_score', 'performance_category']],
                        use_container_width=True,
                        hide_index=True
                    )
                else:
                    st.info("No similar students found with current filter settings.")
    
    # =====================
    # FOOTER
    # =====================
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #64748b; padding: 20px;">
        <p>🎓 <strong>Student Performance Analytics Dashboard</strong></p>
        <p style="font-size: 0.9rem;">Built with Streamlit & Plotly | Data Visualization Project</p>
        <p style="font-size: 0.8rem;">Use the sidebar filters to explore different subsets of data</p>
    </div>
    """, unsafe_allow_html=True)

# Run the app
if __name__ == "__main__":
    main()
