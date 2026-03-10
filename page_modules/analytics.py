import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.markdown('<div class="page-title">📈 Data Analytics</div>', unsafe_allow_html=True)
st.markdown('<div class="page-subtitle">Explore patterns and correlations in student performance data</div>', unsafe_allow_html=True)

# Score distribution and study hours correlation
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 📊 Exam Score Distribution")
    
    fig, ax = plt.subplots(figsize=(7, 5))
    fig.patch.set_facecolor('none')
    ax.set_facecolor('none')
    
    scores = st.session_state.df_raw['Exam_Score']
    n, bins, patches = ax.hist(scores, bins=20, edgecolor='#1e293b', alpha=0.9)
    
    for i, patch in enumerate(patches):
        patch.set_facecolor(plt.cm.viridis(i / len(patches)))
    
    ax.axvline(scores.mean(), color='#f59e0b', linestyle='--', linewidth=2.5, label=f'Mean: {scores.mean():.1f}')
    ax.axvline(scores.median(), color='#ec4899', linestyle='--', linewidth=2.5, label=f'Median: {scores.median():.1f}')
    
    ax.set_xlabel('Exam Score', color='#cbd5e1', fontsize=11, fontweight='600')
    ax.set_ylabel('Frequency', color='#cbd5e1', fontsize=11, fontweight='600')
    ax.tick_params(colors='#94a3b8', labelsize=9)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_color('#334155')
    ax.spines['left'].set_color('#334155')
    ax.legend(facecolor='#1e293b', edgecolor='#334155', labelcolor='#cbd5e1', fontsize=9)
    ax.grid(axis='y', alpha=0.15, color='#475569', linestyle='--')
    
    st.pyplot(fig, use_container_width=True)
    plt.close()
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 📚 Score vs Hours Studied")
    
    fig2, ax2 = plt.subplots(figsize=(7, 5))
    fig2.patch.set_facecolor('none')
    ax2.set_facecolor('none')
    
    scatter = ax2.scatter(
        st.session_state.df_raw['Hours_Studied'], 
        st.session_state.df_raw['Exam_Score'],
        c=st.session_state.df_raw['Exam_Score'],
        cmap='cool',
        alpha=0.6,
        s=50,
        edgecolors='#1e293b',
        linewidth=0.5
    )
    
    z = np.polyfit(st.session_state.df_raw['Hours_Studied'], st.session_state.df_raw['Exam_Score'], 1)
    p = np.poly1d(z)
    ax2.plot(st.session_state.df_raw['Hours_Studied'], p(st.session_state.df_raw['Hours_Studied']), 
             color='#f59e0b', linestyle='--', linewidth=2.5, label='Trend')
    
    ax2.set_xlabel('Hours Studied per Week', color='#cbd5e1', fontsize=11, fontweight='600')
    ax2.set_ylabel('Exam Score', color='#cbd5e1', fontsize=11, fontweight='600')
    ax2.tick_params(colors='#94a3b8', labelsize=9)
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)
    ax2.spines['bottom'].set_color('#334155')
    ax2.spines['left'].set_color('#334155')
    ax2.legend(facecolor='#1e293b', edgecolor='#334155', labelcolor='#cbd5e1', fontsize=9)
    ax2.grid(alpha=0.15, color='#475569', linestyle='--')
    
    st.pyplot(fig2, use_container_width=True)
    plt.close()
    st.markdown('</div>', unsafe_allow_html=True)

# Attendance and Previous Scores
col3, col4 = st.columns(2)

with col3:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 📅 Attendance Impact")
    
    fig3, ax3 = plt.subplots(figsize=(7, 5))
    fig3.patch.set_facecolor('none')
    ax3.set_facecolor('none')
    
    scatter2 = ax3.scatter(
        st.session_state.df_raw['Attendance'], 
        st.session_state.df_raw['Exam_Score'],
        c=st.session_state.df_raw['Exam_Score'],
        cmap='plasma',
        alpha=0.6,
        s=50,
        edgecolors='#1e293b',
        linewidth=0.5
    )
    
    z2 = np.polyfit(st.session_state.df_raw['Attendance'], st.session_state.df_raw['Exam_Score'], 1)
    p2 = np.poly1d(z2)
    ax3.plot(st.session_state.df_raw['Attendance'], p2(st.session_state.df_raw['Attendance']), 
             color='#10b981', linestyle='--', linewidth=2.5, label='Trend')
    
    ax3.set_xlabel('Attendance (%)', color='#cbd5e1', fontsize=11, fontweight='600')
    ax3.set_ylabel('Exam Score', color='#cbd5e1', fontsize=11, fontweight='600')
    ax3.tick_params(colors='#94a3b8', labelsize=9)
    ax3.spines['top'].set_visible(False)
    ax3.spines['right'].set_visible(False)
    ax3.spines['bottom'].set_color('#334155')
    ax3.spines['left'].set_color('#334155')
    ax3.legend(facecolor='#1e293b', edgecolor='#334155', labelcolor='#cbd5e1', fontsize=9)
    ax3.grid(alpha=0.15, color='#475569', linestyle='--')
    
    st.pyplot(fig3, use_container_width=True)
    plt.close()
    st.markdown('</div>', unsafe_allow_html=True)

with col4:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 📝 Previous Scores Correlation")
    
    fig4, ax4 = plt.subplots(figsize=(7, 5))
    fig4.patch.set_facecolor('none')
    ax4.set_facecolor('none')
    
    scatter3 = ax4.scatter(
        st.session_state.df_raw['Previous_Scores'], 
        st.session_state.df_raw['Exam_Score'],
        c=st.session_state.df_raw['Exam_Score'],
        cmap='twilight',
        alpha=0.6,
        s=50,
        edgecolors='#1e293b',
        linewidth=0.5
    )
    
    z3 = np.polyfit(st.session_state.df_raw['Previous_Scores'], st.session_state.df_raw['Exam_Score'], 1)
    p3 = np.poly1d(z3)
    ax4.plot(st.session_state.df_raw['Previous_Scores'], p3(st.session_state.df_raw['Previous_Scores']), 
             color='#ec4899', linestyle='--', linewidth=2.5, label='Trend')
    
    ax4.set_xlabel('Previous Scores', color='#cbd5e1', fontsize=11, fontweight='600')
    ax4.set_ylabel('Exam Score', color='#cbd5e1', fontsize=11, fontweight='600')
    ax4.tick_params(colors='#94a3b8', labelsize=9)
    ax4.spines['top'].set_visible(False)
    ax4.spines['right'].set_visible(False)
    ax4.spines['bottom'].set_color('#334155')
    ax4.spines['left'].set_color('#334155')
    ax4.legend(facecolor='#1e293b', edgecolor='#334155', labelcolor='#cbd5e1', fontsize=9)
    ax4.grid(alpha=0.15, color='#475569', linestyle='--')
    
    st.pyplot(fig4, use_container_width=True)
    plt.close()
    st.markdown('</div>', unsafe_allow_html=True)

# Dataset preview
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("### 📋 Dataset Preview")
st.dataframe(
    st.session_state.df_raw.head(100),
    use_container_width=True,
    hide_index=True,
    height=400
)
st.markdown('</div>', unsafe_allow_html=True)
