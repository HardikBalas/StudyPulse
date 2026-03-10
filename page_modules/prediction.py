import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import math

st.markdown('<div class="page-title">🔮 Input Prediction</div>', unsafe_allow_html=True)
st.markdown('<div class="page-subtitle">Enter student details to predict exam performance</div>', unsafe_allow_html=True)

col_form, col_result = st.columns([1.4, 1], gap="large")

with col_form:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 📝 Student Profile")
    
    c1, c2 = st.columns(2)
    with c1:
        hours_studied = st.slider("Hours Studied / week", 1, 44, 20)
        attendance = st.slider("Attendance (%)", 60, 100, 85)
        sleep_hours = st.slider("Sleep Hours / night", 4, 10, 7)
        previous_scores = st.slider("Previous Scores", 50, 100, 75)
    with c2:
        tutoring = st.slider("Tutoring Sessions", 0, 8, 2)
        physical_act = st.slider("Physical Activity (hrs/wk)", 0, 6, 3)
        parental_inv = st.selectbox("Parental Involvement", ["Low", "Medium", "High"])
        access_res = st.selectbox("Access to Resources", ["Low", "Medium", "High"])

    st.markdown("<br>", unsafe_allow_html=True)
    
    c3, c4 = st.columns(2)
    with c3:
        extra_curr = st.selectbox("Extracurricular Activities", ["Yes", "No"])
        motivation = st.selectbox("Motivation Level", ["Low", "Medium", "High"])
        internet = st.selectbox("Internet Access", ["Yes", "No"])
        family_income = st.selectbox("Family Income", ["Low", "Medium", "High"])
    with c4:
        teacher_q = st.selectbox("Teacher Quality", ["Low", "Medium", "High"])
        school_type = st.selectbox("School Type", ["Public", "Private"])
        peer_infl = st.selectbox("Peer Influence", ["Negative", "Neutral", "Positive"])
        learn_dis = st.selectbox("Learning Disabilities", ["No", "Yes"])

    c5, c6 = st.columns(2)
    with c5:
        par_edu = st.selectbox("Parental Education Level", ["High School", "College", "Postgraduate"])
        distance = st.selectbox("Distance from Home", ["Near", "Moderate", "Far"])
    with c6:
        gender = st.selectbox("Gender", ["Male", "Female"])
        chosen_model = st.selectbox("Model", list(st.session_state.model_scores.keys()), index=1)

    predict_btn = st.button("🔮 Predict Exam Score")
    st.markdown('</div>', unsafe_allow_html=True)

with col_result:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🎯 Prediction Result")
    
    if predict_btn:
        raw_input = {
            "Hours_Studied": hours_studied,
            "Attendance": attendance,
            "Parental_Involvement": parental_inv,
            "Access_to_Resources": access_res,
            "Extracurricular_Activities": extra_curr,
            "Sleep_Hours": sleep_hours,
            "Previous_Scores": previous_scores,
            "Motivation_Level": motivation,
            "Internet_Access": internet,
            "Tutoring_Sessions": tutoring,
            "Family_Income": family_income,
            "Teacher_Quality": teacher_q,
            "School_Type": school_type,
            "Peer_Influence": peer_infl,
            "Physical_Activity": physical_act,
            "Learning_Disabilities": learn_dis,
            "Parental_Education_Level": par_edu,
            "Distance_from_Home": distance,
            "Gender": gender,
        }

        encoded = {}
        for col, val in raw_input.items():
            if col in st.session_state.cat_maps:
                encoded[col] = st.session_state.cat_maps[col].get(val, 0)
            else:
                encoded[col] = val

        input_df = pd.DataFrame([encoded])[st.session_state.feature_cols]
        model = st.session_state.trained_models[chosen_model]
        prediction = model.predict(input_df)[0]
        pred_rounded = round(prediction, 1)

        if prediction >= 75:
            grade, grade_color, grade_label = "A", "#10b981", "Excellent 🏆"
        elif prediction >= 65:
            grade, grade_color, grade_label = "B", "#f59e0b", "Good 👍"
        else:
            grade, grade_color, grade_label = "C", "#ef4444", "Needs Improvement 📚"

        st.markdown(f"""
        <div style="text-align: center; padding: 2rem 1rem;">
            <div style="font-size: 6rem; font-weight: 800; background: linear-gradient(135deg, #60a5fa, #a78bfa); -webkit-background-clip: text; -webkit-text-fill-color: transparent; line-height: 1;">
                {pred_rounded}
            </div>
            <div style="color: #94a3b8; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 2px; margin-top: 0.5rem;">
                Predicted Score
            </div>
            <div style="margin-top: 1.5rem;">
                <span style="display: inline-block; padding: 0.6rem 1.8rem; border-radius: 50px; background: {grade_color}22; color: {grade_color}; border: 2px solid {grade_color}; font-weight: 700; font-size: 1.1rem;">
                    {grade_label}
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        mean_s = st.session_state.df_raw["Exam_Score"].mean()
        std_s = st.session_state.df_raw["Exam_Score"].std()
        z = (prediction - mean_s) / std_s
        percentile = min(99, max(1, int((0.5 + 0.5 * math.erf(z / math.sqrt(2))) * 100)))

        st.markdown("<br>", unsafe_allow_html=True)
        mc1, mc2, mc3 = st.columns(3)
        
        mc1.markdown(f"""
        <div style="text-align: center; padding: 1rem; background: rgba(99, 102, 241, 0.1); border-radius: 12px; border: 1px solid rgba(99, 102, 241, 0.3);">
            <div style="font-size: 0.7rem; color: #94a3b8; text-transform: uppercase; letter-spacing: 1px;">Percentile</div>
            <div style="font-size: 1.8rem; font-weight: 800; color: #60a5fa; margin-top: 0.3rem;">Top {100-percentile}%</div>
        </div>
        """, unsafe_allow_html=True)
        
        mc2.markdown(f"""
        <div style="text-align: center; padding: 1rem; background: rgba(168, 85, 247, 0.1); border-radius: 12px; border: 1px solid rgba(168, 85, 247, 0.3);">
            <div style="font-size: 0.7rem; color: #94a3b8; text-transform: uppercase; letter-spacing: 1px;">Mean</div>
            <div style="font-size: 1.8rem; font-weight: 800; color: #a78bfa; margin-top: 0.3rem;">{mean_s:.1f}</div>
        </div>
        """, unsafe_allow_html=True)
        
        mc3.markdown(f"""
        <div style="text-align: center; padding: 1rem; background: rgba(236, 72, 153, 0.1); border-radius: 12px; border: 1px solid rgba(236, 72, 153, 0.3);">
            <div style="font-size: 0.7rem; color: #94a3b8; text-transform: uppercase; letter-spacing: 1px;">Model R²</div>
            <div style="font-size: 1.8rem; font-weight: 800; color: #f472b6; margin-top: 0.3rem;">{st.session_state.model_scores[chosen_model]:.3f}</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        fig_bar, ax_bar = plt.subplots(figsize=(6, 0.8))
        fig_bar.patch.set_facecolor('none')
        ax_bar.set_facecolor('none')
        ax_bar.barh(0, 100, color='#334155', height=0.6)
        ax_bar.barh(0, min(pred_rounded, 100), color='#6366f1', height=0.6)
        ax_bar.set_xlim(0, 100)
        ax_bar.set_yticks([])
        ax_bar.set_xticks([0, 25, 50, 75, 100])
        ax_bar.tick_params(colors='#94a3b8', labelsize=8)
        for spine in ax_bar.spines.values():
            spine.set_visible(False)
        st.pyplot(fig_bar, use_container_width=True)
        plt.close()

    else:
        st.markdown("""
        <div style="text-align: center; padding: 3rem 1rem;">
            <div style="font-size: 4rem; opacity: 0.3;">🎓</div>
            <div style="color: #64748b; margin-top: 1rem; font-size: 0.95rem;">
                Fill in the student profile<br>and click <b style="color: #94a3b8">Predict Exam Score</b>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
