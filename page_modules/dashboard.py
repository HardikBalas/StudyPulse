import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.markdown('<div class="page-title">📊 Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="page-subtitle">Overview of student performance analytics and model metrics</div>', unsafe_allow_html=True)

# Top metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Total Students</div>
        <div class="metric-value">{len(st.session_state.df_raw):,}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    avg_score = st.session_state.df_raw['Exam_Score'].mean()
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Avg Score</div>
        <div class="metric-value">{avg_score:.1f}<span class="metric-unit">/100</span></div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    best_model = max(st.session_state.model_scores, key=st.session_state.model_scores.get)
    best_score = st.session_state.model_scores[best_model]
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Best Model R²</div>
        <div class="metric-value">{best_score:.3f}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    features_count = len(st.session_state.feature_cols)
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Features</div>
        <div class="metric-value">{features_count}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Model Performance Comparison
col_left, col_right = st.columns([1.2, 1])

with col_left:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🤖 Model Performance Comparison")
    
    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor('none')
    ax.set_facecolor('none')
    
    models = list(st.session_state.model_scores.keys())
    scores = list(st.session_state.model_scores.values())
    colors = ['#6366f1', '#a855f7', '#ec4899', '#f59e0b']
    
    bars = ax.barh(models, scores, color=colors, height=0.6)
    
    for i, (bar, score) in enumerate(zip(bars, scores)):
        ax.text(score + 0.01, i, f'{score:.4f}', va='center', color='#cbd5e1', fontsize=10, fontweight='600')
    
    ax.set_xlabel('R² Score', color='#94a3b8', fontsize=11)
    ax.set_xlim(0, 1)
    ax.tick_params(colors='#94a3b8', labelsize=10)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_color('#334155')
    ax.spines['left'].set_color('#334155')
    ax.grid(axis='x', alpha=0.2, color='#334155', linestyle='--')
    
    st.pyplot(fig, use_container_width=True)
    plt.close()
    st.markdown('</div>', unsafe_allow_html=True)

with col_right:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 📊 Score Distribution")
    
    fig2, ax2 = plt.subplots(figsize=(6, 5))
    fig2.patch.set_facecolor('none')
    ax2.set_facecolor('none')
    
    scores_data = st.session_state.df_raw['Exam_Score']
    n, bins, patches = ax2.hist(scores_data, bins=15, color='#6366f1', edgecolor='#1e293b', alpha=0.8)
    
    # Color gradient
    for i, patch in enumerate(patches):
        patch.set_facecolor(plt.cm.cool(i / len(patches)))
    
    ax2.axvline(scores_data.mean(), color='#f59e0b', linestyle='--', linewidth=2, label=f'Mean: {scores_data.mean():.1f}')
    ax2.set_xlabel('Exam Score', color='#94a3b8', fontsize=11)
    ax2.set_ylabel('Frequency', color='#94a3b8', fontsize=11)
    ax2.tick_params(colors='#94a3b8', labelsize=9)
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)
    ax2.spines['bottom'].set_color('#334155')
    ax2.spines['left'].set_color('#334155')
    ax2.legend(facecolor='#1e293b', edgecolor='#334155', labelcolor='#cbd5e1')
    ax2.grid(axis='y', alpha=0.2, color='#334155', linestyle='--')
    
    st.pyplot(fig2, use_container_width=True)
    plt.close()
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Key Insights
col_a, col_b = st.columns(2)

with col_a:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🎯 Key Statistics")
    
    stats_data = st.session_state.df_raw['Exam_Score'].describe()
    
    stats_html = f"""
    <div style="padding: 1rem 0;">
        <div style="display: flex; justify-content: space-between; padding: 0.8rem 0; border-bottom: 1px solid rgba(148, 163, 184, 0.1);">
            <span style="color: #94a3b8;">Minimum Score</span>
            <span style="color: #60a5fa; font-weight: 700;">{stats_data['min']:.1f}</span>
        </div>
        <div style="display: flex; justify-content: space-between; padding: 0.8rem 0; border-bottom: 1px solid rgba(148, 163, 184, 0.1);">
            <span style="color: #94a3b8;">25th Percentile</span>
            <span style="color: #60a5fa; font-weight: 700;">{stats_data['25%']:.1f}</span>
        </div>
        <div style="display: flex; justify-content: space-between; padding: 0.8rem 0; border-bottom: 1px solid rgba(148, 163, 184, 0.1);">
            <span style="color: #94a3b8;">Median</span>
            <span style="color: #a78bfa; font-weight: 700;">{stats_data['50%']:.1f}</span>
        </div>
        <div style="display: flex; justify-content: space-between; padding: 0.8rem 0; border-bottom: 1px solid rgba(148, 163, 184, 0.1);">
            <span style="color: #94a3b8;">75th Percentile</span>
            <span style="color: #60a5fa; font-weight: 700;">{stats_data['75%']:.1f}</span>
        </div>
        <div style="display: flex; justify-content: space-between; padding: 0.8rem 0;">
            <span style="color: #94a3b8;">Maximum Score</span>
            <span style="color: #60a5fa; font-weight: 700;">{stats_data['max']:.1f}</span>
        </div>
    </div>
    """
    st.markdown(stats_html, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col_b:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🏆 Top Performing Factors")
    
    top_features = st.session_state.feat_imp.tail(5)
    
    for idx, (feature, importance) in enumerate(top_features.items()):
        bar_width = int(importance * 100)
        color = ['#6366f1', '#8b5cf6', '#a855f7', '#c084fc', '#e879f9'][idx]
        
        st.markdown(f"""
        <div style="margin: 1rem 0;">
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.3rem;">
                <span style="color: #cbd5e1; font-size: 0.85rem; font-weight: 600;">{feature.replace('_', ' ')}</span>
                <span style="color: #94a3b8; font-size: 0.8rem;">{importance:.3f}</span>
            </div>
            <div style="background: rgba(51, 65, 85, 0.5); border-radius: 8px; height: 8px; overflow: hidden;">
                <div style="background: {color}; width: {bar_width}%; height: 100%; border-radius: 8px;"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
