import streamlit as st

st.markdown('<div class="page-title">ℹ️ Project Info</div>', unsafe_allow_html=True)
st.markdown('<div class="page-subtitle">About this student performance prediction system</div>', unsafe_allow_html=True)

col1, col2 = st.columns([1.2, 1])

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🎯 Project Overview")
    st.markdown("""
    <div style="color: #cbd5e1; line-height: 1.8; font-size: 0.95rem;">
    This <b style="color: #60a5fa;">Student Performance Prediction System</b> uses machine learning to forecast exam scores based on various student attributes and environmental factors.
    
    <br><br>
    
    The system analyzes <b style="color: #a78bfa;">19 different features</b> including study habits, attendance, family background, and school resources to provide accurate predictions that can help educators identify students who may need additional support.
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🔬 Machine Learning Models")
    st.markdown("""
    <div style="color: #cbd5e1; line-height: 1.8; font-size: 0.95rem;">
    We trained and compared <b style="color: #60a5fa;">4 different ML algorithms</b>:
    </div>
    """, unsafe_allow_html=True)
    
    models_info = [
        ("Random Forest", "#6366f1", "Ensemble method using multiple decision trees"),
        ("Gradient Boosting", "#a855f7", "Sequential ensemble technique for high accuracy"),
        ("Linear Regression", "#ec4899", "Simple linear relationship modeling"),
        ("Decision Tree", "#f59e0b", "Tree-based decision making algorithm")
    ]
    
    for model, color, desc in models_info:
        st.markdown(f"""
        <div style="margin: 1rem 0; padding: 1rem; background: rgba(30, 41, 59, 0.4); border-radius: 12px; border-left: 4px solid {color};">
            <div style="color: {color}; font-weight: 700; font-size: 1rem; margin-bottom: 0.3rem;">{model}</div>
            <div style="color: #94a3b8; font-size: 0.85rem;">{desc}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 📊 Dataset Information")
    st.markdown(f"""
    <div style="padding: 1rem 0;">
        <div style="display: flex; justify-content: space-between; padding: 0.8rem 0; border-bottom: 1px solid rgba(148, 163, 184, 0.1);">
            <span style="color: #94a3b8;">Total Records</span>
            <span style="color: #60a5fa; font-weight: 700;">{len(st.session_state.df_raw):,}</span>
        </div>
        <div style="display: flex; justify-content: space-between; padding: 0.8rem 0; border-bottom: 1px solid rgba(148, 163, 184, 0.1);">
            <span style="color: #94a3b8;">Features</span>
            <span style="color: #a78bfa; font-weight: 700;">{len(st.session_state.feature_cols)}</span>
        </div>
        <div style="display: flex; justify-content: space-between; padding: 0.8rem 0; border-bottom: 1px solid rgba(148, 163, 184, 0.1);">
            <span style="color: #94a3b8;">Target Variable</span>
            <span style="color: #ec4899; font-weight: 700;">Exam Score</span>
        </div>
        <div style="display: flex; justify-content: space-between; padding: 0.8rem 0;">
            <span style="color: #94a3b8;">Score Range</span>
            <span style="color: #f59e0b; font-weight: 700;">0 - 100</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🎓 Key Features")
    
    features_list = [
        ("📚", "Study Habits", "Hours studied, tutoring sessions"),
        ("📅", "Attendance", "Class attendance percentage"),
        ("👨‍👩‍👧", "Family Factors", "Income, parental education & involvement"),
        ("🏫", "School Resources", "Teacher quality, access to resources"),
        ("😴", "Lifestyle", "Sleep hours, physical activity"),
        ("🎯", "Motivation", "Student motivation level"),
    ]
    
    for icon, title, desc in features_list:
        st.markdown(f"""
        <div style="display: flex; align-items: center; margin: 0.8rem 0; padding: 0.8rem; background: rgba(30, 41, 59, 0.3); border-radius: 10px;">
            <div style="font-size: 1.5rem; margin-right: 1rem;">{icon}</div>
            <div>
                <div style="color: #cbd5e1; font-weight: 600; font-size: 0.9rem;">{title}</div>
                <div style="color: #64748b; font-size: 0.75rem;">{desc}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("### 💡 How to Use")
st.markdown("""
<div style="color: #cbd5e1; line-height: 1.8;">
<ol style="padding-left: 1.5rem;">
    <li style="margin: 0.8rem 0;"><b style="color: #60a5fa;">Dashboard:</b> View overall statistics and model performance metrics</li>
    <li style="margin: 0.8rem 0;"><b style="color: #a78bfa;">Input Prediction:</b> Enter student details to get exam score predictions</li>
    <li style="margin: 0.8rem 0;"><b style="color: #ec4899;">Data Analytics:</b> Explore data patterns and correlations</li>
    <li style="margin: 0.8rem 0;"><b style="color: #f59e0b;">Model Insights:</b> Understand feature importance and model comparisons</li>
</ol>
</div>
""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("### 🚀 Technologies Used")

tech_cols = st.columns(4)
technologies = [
    ("🐍", "Python", "#3776ab"),
    ("📊", "Streamlit", "#ff4b4b"),
    ("🤖", "Scikit-learn", "#f7931e"),
    ("📈", "Matplotlib", "#11557c")
]

for col, (icon, name, color) in zip(tech_cols, technologies):
    col.markdown(f"""
    <div style="text-align: center; padding: 1.5rem 1rem; background: rgba(30, 41, 59, 0.4); border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.1);">
        <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">{icon}</div>
        <div style="color: #cbd5e1; font-weight: 600; font-size: 0.85rem;">{name}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
