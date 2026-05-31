import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="EduPath", layout="wide")

# ==============================
# DARK MODE
# ==============================
dark = st.sidebar.toggle("🌙 Dark Mode")

if dark:
    bg = "#0E1117"
    text = "#E6EDF3"
    card = "#161B22"
else:
    bg = "#FFFFFF"
    text = "#111111"
    card = "#F5F7FA"

# ==============================
# STYLE (FONT + UI)
# ==============================
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

html, body, [class*="css"] {{
    font-family: 'Inter', sans-serif;
    background-color: {bg};
    color: {text};
}}

.title {{
    font-size: 42px;
    font-weight: 700;
    text-align: center;
}}

.subtitle {{
    text-align: center;
    color: gray;
    margin-bottom: 20px;
}}

.card {{
    background: {card};
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #eee;
    margin-bottom: 10px;
}}

.card .jurusan {{
    color: {text};
}}

.card .conf {{
    color: gray;
}}

.rank {{
    font-size: 14px;
    color: gray;
}}

.jurusan {{
    font-size: 20px;
    font-weight: 600;
}}

.conf {{
    font-size: 14px;
    color: #666;
}}

</style>
""", unsafe_allow_html=True)

# ==============================
# HEADER
# ==============================
st.markdown('<div class="title">EduPath 🎓</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Sistem Rekomendasi Jurusan Berbasis Profil Akademik</div>', unsafe_allow_html=True)

st.markdown("---")

# ==============================
# INPUT
# ==============================
st.sidebar.header("📊 Input Siswa")

st.sidebar.markdown("### 📘 Nilai Sains")
math = st.sidebar.slider("Matematika", 0, 100, 80)
physics = st.sidebar.slider("Fisika", 0, 100, 80)
chemistry = st.sidebar.slider("Kimia", 0, 100, 75)
biology = st.sidebar.slider("Biologi", 0, 100, 70)

st.sidebar.markdown("### 📗 Nilai Sosial")
history = st.sidebar.slider("Sejarah", 0, 100, 70)
geography = st.sidebar.slider("Geografi", 0, 100, 65)
english = st.sidebar.slider("Bahasa Inggris", 0, 100, 75)

st.sidebar.markdown("### 📊 Kebiasaan Belajar")
study = st.sidebar.slider("Jam Belajar / Minggu", 0, 50, 10)
absence = st.sidebar.slider("Jumlah Absensi", 0, 10, 2)
extra = st.sidebar.selectbox(
    "Ekstrakurikuler",
    ["Tidak Ada", "Olahraga", "Seni", "Organisasi"]
)

# ==============================
# SCORING SYSTEM
# ==============================
scores = {
    "Kedokteran 🧬": (biology*0.4 + chemistry*0.4 + english*0.2 + study*0.1 - absence*2),
    "Teknik ⚙️": (math*0.4 + physics*0.4 + chemistry*0.2 + study*0.1),
    "Ilmu Komputer 💻": (math*0.5 + english*0.2 + physics*0.3 + study*0.1),
    "Bisnis & Manajemen 💼": (math*0.3 + english*0.4 + geography*0.3 + study*0.05),
    "Hukum ⚖️": (history*0.5 + english*0.5 - absence*2),
    "Psikologi 🧠": (biology*0.3 + english*0.4 + history*0.3),
    "DKV 🎨": (english*0.4 + geography*0.3 + history*0.3),
    "Ilmu Komunikasi 🎤": (english*0.5 + history*0.3 + geography*0.2)
}

# ==============================
# EKSTRAKURIKULER BOOST
# ==============================
if extra == "Seni":
    scores["DKV 🎨"] += 5
    scores["Ilmu Komunikasi 🎤"] += 3

elif extra == "Olahraga":
    scores["Psikologi 🧠"] += 2

elif extra == "Organisasi":
    scores["Bisnis & Manajemen 💼"] += 4
    scores["Hukum ⚖️"] += 3

# ==============================
# SORT TOP 3
# ==============================
sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
top3 = sorted_scores[:3]

total = sum([s[1] for s in top3])

top3_with_conf = []
for jurusan, score in top3:
    conf = round((score / total) * 100, 1)
    top3_with_conf.append((jurusan, conf))

# ==============================
# RESULT
# ==============================
st.subheader("🎯 Rekomendasi Jurusan")

for i, (jurusan, conf) in enumerate(top3_with_conf, start=1):
    st.markdown(f"""
    <div class="card">
        <div class="rank">#{i}</div>
        <div class="jurusan">{jurusan}</div>
        <div class="conf">Confidence: {conf}%</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ==============================
# METRICS
# ==============================
science = (math + physics + chemistry + biology) / 4
social = (history + geography + english) / 3
overall = (science + social) / 2

col1, col2, col3 = st.columns(3)
col1.metric("Sains", f"{science:.1f}")
col2.metric("Sosial", f"{social:.1f}")
col3.metric("Overall", f"{overall:.1f}")

# ==============================
# PROFIL BELAJAR
# ==============================
st.markdown("### 📌 Profil Belajar")

col1, col2, col3 = st.columns(3)
col1.metric("Jam Belajar", f"{study} jam")
col2.metric("Absensi", f"{absence} hari")
col3.metric("Ekstrakurikuler", extra)

# ==============================
# RADAR CHART
# ==============================

st.markdown("---")

st.markdown("---")
st.subheader("🕸️ Profil Kemampuan (Radar)")

categories = [
    "Math","Physics","Chemistry","Biology",
    "History","Geography","English"
]

values = [
    math, physics, chemistry, biology,
    history, geography, english
]

# close the loop (biar radar nyambung)
values_closed = values + [values[0]]
categories_closed = categories + [categories[0]]

fig_radar = go.Figure()

fig_radar.add_trace(go.Scatterpolar(
    r=values_closed,
    theta=categories_closed,
    fill='toself',
    fillcolor='rgba(21,101,192,0.15)',
    line=dict(color='#1565C0', width=2)
))

fig_radar.update_layout(
    polar=dict(
        radialaxis=dict(
            visible=True,
            range=[0,100],
            tickvals=[20,40,60,80,100]
        )
    ),
    showlegend=False,
    paper_bgcolor=bg,
    font=dict(color=text),
    margin=dict(l=20, r=20, t=20, b=20),
)

st.plotly_chart(fig_radar, use_container_width=True)

# ==============================
# CHART
# ==============================
st.subheader("📊 Profil Nilai")

subjects = ["Math","Physics","Chemistry","Biology","History","Geography","English"]
values = [math, physics, chemistry, biology, history, geography, english]

fig = go.Figure(go.Bar(
    x=values,
    y=subjects,
    orientation="h",
    marker_color=["#1565C0"]*4 + ["#E65100"]*3
))

fig.update_layout(
    template="plotly_dark" if dark else "plotly_white",

    plot_bgcolor=bg,
    paper_bgcolor=bg,

    font=dict(color=text, size=14),

    xaxis=dict(
        showgrid=True,
        gridcolor="#444" if dark else "#ddd",
        zerolinecolor="#444" if dark else "#ddd",
        tickfont=dict(color=text),
        title_font=dict(color=text)
    ),

    yaxis=dict(
        showgrid=False,
        tickfont=dict(color=text),
        title_font=dict(color=text)
    ),

    margin=dict(l=20, r=20, t=20, b=20),
)

st.plotly_chart(fig, use_container_width=True)