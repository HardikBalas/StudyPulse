import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.markdown('<div class="page-title">🧠 Model Insights</div>', unsafe_allow_html=True)
st.markdown('<div class="page-subtitle">Deep dive into model performance and feature importance</div>', unsafe_allow_html=True)

# Model comparison metrics
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("### 🤖 Model Performance Metrics")

cols = st.columns(4)
for idx, (model_name, score) in enumerate(st.session_state.model_scores.items()):
    color = ['#6366f1', '#a855f7', '#ec4899', '#f59e0b'][idx]
    cols[idx].markdown(f"""
    <div style="text-align: center; padding: 1.5rem; background: linear-gradient(135deg, {color}15, {color}05); border-radius: 16px; border: 1px solid {color}40;">
        <div style="font-size: 0.75rem; color: #94a3b8; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 0.5rem;">{model_name}</div>
        <div style="font-size: 2.5rem; font-weight: 800; color: {color};">{score:.4f}</div>
        <div style="font-size: 0.7rem; color: #64748b; margin-top: 0.3rem;">R² Score</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Feature importance
col1, col2 = st.columns([1.5, 1])

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 📊 Feature Importance (Random Forest)")
    
    fig, ax = plt.subplots(figsize=(10, 8))
    fig.patch.set_facecolor('none')
    ax.set_facecolor('none')
    
    colors_grad = plt.cm.cool(np.linspace(0.2, 0.9, len(st.session_state.feat_imp)))
    bars = st.session_state.feat_imp.plot(kind='barh', ax=ax, color=colors_grad)
    
    ax.set_xlabel('Importance Score', color='#cbd5e1', fontsize=11, fontweight='600')
    ax.tick_params(colors='#94a3b8', labelsize=9)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_color('#334155')
    ax.spines['left'].set_color('#334155')
    ax.grid(axis='x', alpha=0.15, color='#475569', linestyle='--')
    
    st.pyplot(fig, use_container_width=True)
    plt.close()
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🎯 Top 5 Features")
    
    top_5 = st.session_state.feat_imp.tail(5).sort_values(ascending=False)
    
    for idx, (feature, importance) in enumerate(top_5.items()):
        rank_colors = ['#6366f1', '#8b5cf6', '#a855f7', '#c084fc', '#e879f9']
        color = rank_colors[idx]
        bar_width = int(importance * 100)
        
        st.markdown(f"""
        <div style="margin: 1.2rem 0; padding: 1rem; background: rgba(30, 41, 59, 0.4); border-radius: 12px; border-left: 4px solid {color};">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                <span style="color: #cbd5e1; font-size: 0.9rem; font-weight: 700;">#{idx+1} {feature.replace('_', ' ')}</span>
                <span style="color: {color}; font-size: 1.1rem; font-weight: 800;">{importance:.4f}</span>
            </div>
            <div style="background: rgba(51, 65, 85, 0.6); border-radius: 8px; height: 10px; overflow: hidden;">
                <div style="background: {color}; width: {bar_width}%; height: 100%; border-radius: 8px;"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Model comparison chart
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("### 📈 Model Comparison Chart")

fig2, ax2 = plt.subplots(figsize=(12, 5))
fig2.patch.set_facecolor('none')
ax2.set_facecolor('none')

models = list(st.session_state.model_scores.keys())
scores = list(st.session_state.model_scores.values())
colors = ['#6366f1', '#a855f7', '#ec4899', '#f59e0b']

bars = ax2.bar(models, scores, color=colors, width=0.6, edgecolor='#1e293b', linewidth=2)

for bar, score in zip(bars, scores):
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height + 0.01,
             f'{score:.4f}', ha='center', va='bottom', color='#cbd5e1', fontsize=11, fontweight='700')

ax2.set_ylabel('R² Score', color='#cbd5e1', fontsize=12, fontweight='600')
ax2.set_ylim(0, 1)
ax2.tick_params(colors='#94a3b8', labelsize=10)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.spines['bottom'].set_color('#334155')
ax2.spines['left'].set_color('#334155')
ax2.grid(axis='y', alpha=0.15, color='#475569', linestyle='--')

st.pyplot(fig2, use_container_width=True)
plt.close()
st.markdown('</div>', unsafe_allow_html=True)
