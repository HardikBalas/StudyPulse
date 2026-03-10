import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import r2_score

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="StudyPulse · Student Performance",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

/* Main background with gradient */
.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #1e293b 100%);
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a1f35 0%, #0f1419 100%) !important;
    border-right: 1px solid rgba(99, 102, 241, 0.1);
}

/* Sidebar header */
[data-testid="stSidebar"] h1 {
    color: #fff;
    font-size: 1.5rem;
    font-weight: 700;
    padding: 1rem 0;
    border-bottom: 2px solid rgba(99, 102, 241, 0.3);
    margin-bottom: 1.5rem;
}

/* Navigation items */
.nav-item {
    display: flex;
    align-items: center;
    padding: 0.9rem 1.2rem;
    margin: 0.4rem 0;
    border-radius: 12px;
    color: #94a3b8;
    font-size: 0.95rem;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.3s ease;
    border: 1px solid transparent;
}

.nav-item:hover {
    background: rgba(99, 102, 241, 0.1);
    color: #c7d2fe;
    border-color: rgba(99, 102, 241, 0.3);
    transform: translateX(5px);
}

.nav-item.active {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.2), rgba(168, 85, 247, 0.2));
    color: #fff;
    border-color: rgba(99, 102, 241, 0.5);
    font-weight: 600;
}

.nav-icon {
    font-size: 1.3rem;
    margin-right: 0.8rem;
}

/* Card styling */
.card {
    background: rgba(30, 41, 59, 0.6);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(148, 163, 184, 0.1);
    border-radius: 20px;
    padding: 1.8rem;
    margin: 1rem 0;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 48px rgba(99, 102, 241, 0.2);
}

/* Metric cards */
.metric-card {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.1), rgba(168, 85, 247, 0.1));
    border: 1px solid rgba(99, 102, 241, 0.3);
    border-radius: 16px;
    padding: 1.5rem;
    text-align: center;
    transition: all 0.3s ease;
}

.metric-card:hover {
    transform: translateY(-3px);
    border-color: rgba(99, 102, 241, 0.6);
    box-shadow: 0 8px 24px rgba(99, 102, 241, 0.3);
}

.metric-label {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: #94a3b8;
    margin-bottom: 0.5rem;
    font-weight: 600;
}

.metric-value {
    font-size: 2.5rem;
    font-weight: 800;
    background: linear-gradient(135deg, #60a5fa, #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.metric-unit {
    font-size: 0.9rem;
    color: #cbd5e1;
    margin-left: 0.3rem;
}

/* Headers */
h1, h2, h3 {
    color: #f1f5f9 !important;
    font-weight: 700 !important;
}

.page-title {
    font-size: 2.5rem;
    font-weight: 800;
    background: linear-gradient(135deg, #60a5fa, #a78bfa, #f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.5rem;
}

.page-subtitle {
    color: #94a3b8;
    font-size: 1.1rem;
    margin-bottom: 2rem;
}

/* Buttons */
.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #6366f1, #a855f7) !important;
    color: #fff !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.8rem 1.5rem !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 16px rgba(99, 102, 241, 0.4) !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 24px rgba(99, 102, 241, 0.6) !important;
}

/* Input fields */
.stSelectbox label, .stSlider label, .stTextInput label {
    color: #cbd5e1 !important;
    font-size: 0.85rem !important;
    font-weight: 600 !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: rgba(30, 41, 59, 0.4);
    padding: 0.5rem;
    border-radius: 12px;
}

.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: #94a3b8;
    border-radius: 8px;
    padding: 0.6rem 1.5rem;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #6366f1, #a855f7);
    color: #fff;
}

/* Sidebar text color fix */
[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

[data-testid="stSidebar"] .stMarkdown {
    color: #e2e8f0;
}

/* Fix selectbox in sidebar */
[data-testid="stSidebar"] div[data-baseweb="select"] > div {
    background-color: rgba(30, 41, 59, 0.6) !important;
    border-color: rgba(99, 102, 241, 0.3) !important;
}

[data-testid="stSidebar"] div[data-baseweb="select"] span {
    color: #e2e8f0 !important;
}

/* Dataframe styling */
.stDataFrame {
    background: rgba(30, 41, 59, 0.4);
    border-radius: 12px;
    overflow: hidden;
}

/* Section divider */
.section-divider {
    height: 2px;
    background: linear-gradient(90deg, transparent, rgba(99, 102, 241, 0.5), transparent);
    margin: 2rem 0;
}
</style>
""", unsafe_allow_html=True)

# ── Data Loading & Model Training ────────────────────────────────────────────
@st.cache_data
def load_and_train():
    df = pd.read_csv("StudentPerformanceFactors.csv")
    le_dict = {}
    cat_maps = {}
    df_enc = df.copy()
    
    for col in df_enc.columns:
        if df_enc[col].dtype == "object":
            le = LabelEncoder()
            df_enc[col] = le.fit_transform(df_enc[col])
            le_dict[col] = le
            cat_maps[col] = {orig: enc for enc, orig in enumerate(le.classes_)}

    X = df_enc.drop("Exam_Score", axis=1)
    y = df_enc["Exam_Score"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    models = {
        "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
        "Gradient Boosting": GradientBoostingRegressor(random_state=42),
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(random_state=42),
    }
    
    trained, scores = {}, {}
    for name, m in models.items():
        m.fit(X_train, y_train)
        scores[name] = round(r2_score(y_test, m.predict(X_test)), 4)
        trained[name] = m

    feat_imp = pd.Series(
        trained["Random Forest"].feature_importances_, index=X.columns
    ).sort_values(ascending=True)

    return df, df_enc, trained, scores, feat_imp, le_dict, cat_maps, X.columns.tolist()

# Load data
if 'data_loaded' not in st.session_state:
    df_raw, df_enc, trained_models, model_scores, feat_imp, le_dict, cat_maps, feature_cols = load_and_train()
    st.session_state.df_raw = df_raw
    st.session_state.df_enc = df_enc
    st.session_state.trained_models = trained_models
    st.session_state.model_scores = model_scores
    st.session_state.feat_imp = feat_imp
    st.session_state.le_dict = le_dict
    st.session_state.cat_maps = cat_maps
    st.session_state.feature_cols = feature_cols
    st.session_state.data_loaded = True

# Initialize session state for navigation
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'Dashboard'

# ── Sidebar Navigation ────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 1.5rem 0 2rem 0;">
        <div style="font-size: 2rem; margin-bottom: 0.5rem;">🎓</div>
        <div style="font-size: 1.8rem; font-weight: 800; background: linear-gradient(135deg, #60a5fa, #a78bfa); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">StudyPulse</div>
        <div style="font-size: 0.75rem; color: #64748b; margin-top: 0.3rem; letter-spacing: 1px;">STUDENT PERFORMANCE AI</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<div style='margin: 1rem 0;'></div>", unsafe_allow_html=True)
    
    # Define pages in order
    pages = [
        ('Dashboard', '📊'),
        ('Input Prediction', '🔮'),
        ('Data Analytics', '📈'),
        ('Model Insights', '🧠'),
        ('Project Info', 'ℹ️')
    ]
    
    # Custom navigation styling
    for page_name, icon in pages:
        is_active = st.session_state.current_page == page_name
        
        if is_active:
            button_style = """
                background: linear-gradient(135deg, rgba(99, 102, 241, 0.3), rgba(168, 85, 247, 0.3));
                color: #fff;
                border: 1px solid rgba(99, 102, 241, 0.6);
                font-weight: 700;
                box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3);
            """
        else:
            button_style = """
                background: transparent;
                color: #94a3b8;
                border: 1px solid transparent;
                font-weight: 500;
            """
        
        # Create custom button
        st.markdown(f"""
        <style>
        div[data-testid="stButton"] button[kind="secondary"] {{
            width: 100%;
            padding: 0.9rem 1.2rem;
            border-radius: 12px;
            font-size: 0.95rem;
            transition: all 0.3s ease;
            text-align: left;
            {button_style}
        }}
        </style>
        """, unsafe_allow_html=True)
        
        if st.button(f"{icon}  {page_name}", key=page_name, use_container_width=True):
            st.session_state.current_page = page_name
            st.rerun()
    
    st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style="padding: 1rem 0;">
        <div style="font-size: 0.7rem; color: #64748b; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 0.8rem;">⚙️ System Info</div>
        <div style="color: #94a3b8; font-size: 0.8rem; line-height: 1.8;">
            <div style="display: flex; justify-content: space-between; margin: 0.3rem 0;">
                <span>📁 Dataset</span>
                <span style="color: #60a5fa; font-weight: 600;">{:,} rows</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin: 0.3rem 0;">
                <span>🔢 Features</span>
                <span style="color: #a78bfa; font-weight: 600;">{}</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin: 0.3rem 0;">
                <span>🤖 Models</span>
                <span style="color: #ec4899; font-weight: 600;">4 trained</span>
            </div>
        </div>
    </div>
    """.format(len(st.session_state.df_raw), len(st.session_state.feature_cols)), unsafe_allow_html=True)

# ── Page Router ───────────────────────────────────────────────────────────────
if st.session_state.current_page == 'Dashboard':
    with open('page_modules/dashboard.py', 'r', encoding='utf-8') as f:
        exec(f.read())
elif st.session_state.current_page == 'Input Prediction':
    with open('page_modules/prediction.py', 'r', encoding='utf-8') as f:
        exec(f.read())
elif st.session_state.current_page == 'Data Analytics':
    with open('page_modules/analytics.py', 'r', encoding='utf-8') as f:
        exec(f.read())
elif st.session_state.current_page == 'Model Insights':
    with open('page_modules/model_insights.py', 'r', encoding='utf-8') as f:
        exec(f.read())
elif st.session_state.current_page == 'Project Info':
    with open('page_modules/project_info.py', 'r', encoding='utf-8') as f:
        exec(f.read())
