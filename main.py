import streamlit as st
import pandas as pd
import plotly.express as px

# =====================
# CSS
# =====================
st.markdown("""
<style>
.stButton > button {
    width: 100%;
}
.insight {
    background-color: #eef2ff;
    padding: 16px;
    border-left: 6px solid #1f3c88;
    border-radius: 10px;
    color: #1f2937;
    margin-top: 10px;
}
</style>
""", unsafe_allow_html=True)

# =====================
# READ DATA
# =====================
def read_data(path):
    try:
        return pd.read_csv(path)
    except Exception as e:
        st.error(f"Gagal membaca data: {e}")
        return None

# =====================
# MAIN PAGE
# =====================
def main_page():
    st.title("📊 Aplikasi Analisis Kebiasaan & Performa Siswa")

    st.sidebar.header("Menu Navigasi")

    if st.sidebar.button("📂 Dashboard"):
        st.session_state["menu"] = "dashboard"
    if st.sidebar.button("📂 Data Siswa"):
        st.session_state["menu"] = "data_siswa"
    if st.sidebar.button("📂 Study & Lifestyle"):
        st.session_state["menu"] = "study"
    if st.sidebar.button("📂 Exam Performance"):
        st.session_state["menu"] = "exam"

    if "menu" not in st.session_state:
        st.session_state["menu"] = "dashboard"

    if st.session_state["menu"] == "dashboard":
        show_dashboard()
    elif st.session_state["menu"] == "data_siswa":
        show_data_siswa()
    elif st.session_state["menu"] == "study":
        show_study_lifestyle()
    elif st.session_state["menu"] == "exam":
        show_exam_performance()

# =====================
# DASHBOARD
# =====================
def show_dashboard():
    data = read_data("student_habits_performance.csv")
    if data is None:
        return

    st.subheader("Preview Dataset")
    rows = st.sidebar.slider("Jumlah baris ditampilkan", 1, len(data), 5)
    st.dataframe(data.head(rows), use_container_width=True)

    st.subheader("Hubungan Jam Belajar & Nilai Ujian")

    fig = px.scatter(
        data,
        x="study_hours_per_day",
        y="exam_score",
        color="gender",
        size="attendance_percentage",
        template="simple_white"
    )
    st.plotly_chart(fig, use_container_width=True)

    corr = data["study_hours_per_day"].corr(data["exam_score"])

    st.markdown(f"""
    <div class="insight">
    <strong>Insight Otomatis:</strong><br>
    Terdapat korelasi sebesar <strong>{corr:.2f}</strong> antara jam belajar
    dan nilai ujian. Ini menunjukkan bahwa siswa yang belajar lebih lama
    cenderung memiliki performa akademik yang lebih baik, meskipun faktor
    lain juga berpengaruh.
    </div>
    """, unsafe_allow_html=True)

# =====================
# DATA SISWA
# =====================
def show_data_siswa():
    data = read_data("student_habits_performance.csv")
    if data is None:
        return

    st.subheader("Data Demografis Siswa")

    rows = st.sidebar.slider("Jumlah baris", 1, len(data), 5)
    siswa = data[["student_id", "age", "gender", "parental_education_level"]]

    st.dataframe(siswa.head(rows), use_container_width=True)

    st.sidebar.header("FREKUENSI")
    st.sidebar.write("Gender")
    st.sidebar.write(data["gender"].value_counts())

    st.sidebar.write("Parental Education")
    st.sidebar.write(data["parental_education_level"].value_counts())

# =====================
# STUDY & LIFESTYLE
# =====================
def show_study_lifestyle():
    data = read_data("student_habits_performance.csv")
    if data is None:
        return

    st.subheader("Study & Lifestyle Analysis")

    metric = st.sidebar.selectbox(
        "Pilih Variabel",
        ["study_hours_per_day", "sleep_hours", "social_media_hours", "netflix_hours"]
    )

    fig = px.histogram(
        data,
        x=metric,
        nbins=20,
        title=f"Distribusi {metric.replace('_',' ').title()}",
        template="simple_white"
    )
    st.plotly_chart(fig, use_container_width=True)

    avg = data[metric].mean()

    st.markdown(f"""
    <div class="insight">
    <strong>Insight Otomatis:</strong><br>
    Rata-rata <strong>{metric.replace('_',' ')}</strong> siswa adalah
    <strong>{avg:.2f}</strong>. Nilai ini memberikan gambaran umum
    kebiasaan harian siswa dalam dataset.
    </div>
    """, unsafe_allow_html=True)

# =====================
# EXAM PERFORMANCE
# =====================
def show_exam_performance():
    data = read_data("student_habits_performance.csv")
    if data is None:
        return

    st.subheader("Exam Performance Analysis")

    category = st.sidebar.selectbox(
        "Kelompokkan Berdasarkan",
        ["diet_quality", "part_time_job", "extracurricular_participation"]
    )

    avg_score = data.groupby(category)["exam_score"].mean().reset_index()

    fig = px.bar(
        avg_score,
        x=category,
        y="exam_score",
        color=category,
        template="simple_white"
    )
    st.plotly_chart(fig, use_container_width=True)

    best = avg_score.sort_values("exam_score", ascending=False).iloc[0]

    st.markdown(f"""
    <div class="insight">
    <strong>Insight Otomatis:</strong><br>
    Kelompok <strong>{best[category]}</strong> memiliki
    nilai ujian rata-rata tertinggi sebesar
    <strong>{best.exam_score:.1f}</strong>.
    Hal ini menunjukkan bahwa faktor <strong>{category.replace('_',' ')}</strong>
    berpotensi berkaitan dengan performa akademik siswa.
    </div>
    """, unsafe_allow_html=True)

# =====================
# RUN APP
# =====================
main_page()
