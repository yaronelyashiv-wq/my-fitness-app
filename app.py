import streamlit as st
import pandas as pd
from datetime import datetime

# הגדרות דף
st.set_page_config(page_title="Fitness & Nutrition Tracker", layout="centered")

st.title("💪 יומן תזונה ואימונים אישי")
st.markdown("עקוב אחרי הביצועים והתזונה שלך בקלות.")

# יצירת טבלאות בזיכרון (במציאות נשמור לקובץ)
if 'food_logs' not in st.session_state:
    st.session_state.food_logs = []
if 'workout_logs' not in st.session_state:
    st.session_state.workout_logs = []

# תפריט צד
menu = st.sidebar.radio("ניווט", ["ארוחה חדשה 🍎", "אימון חדש 🏋️", "סיכום נתונים 📊"])

# --- חלק התזונה ---
if menu == "ארוחה חדשה 🍎":
    st.header("מה אכלת היום?")
    with st.form("food_form", clear_on_submit=True):
        food_name = st.text_input("שם המאכל/ארוחה")
        col1, col2, col3 = st.columns(3)
        with col1:
            p = st.number_input("חלבון (ג')", min_value=0, step=1)
        with col2:
            c = st.number_input("פחמימות (ג')", min_value=0, step=1)
        with col3:
            f = st.number_input("שומן (ג')", min_value=0, step=1)
        
        submitted = st.form_submit_button("הוסף למאגר")
        if submitted:
            st.session_state.food_logs.append({
                "זמן": datetime.now().strftime("%H:%M"),
                "מאכל": food_name,
                "חלבון": p, "פחמימות": c, "שומן": f,
                "קלוריות": (p*4 + c*4 + f*9)
            })
            st.success("הארוחה נשמרה!")

# --- חלק האימונים ---
elif menu == "אימון חדש 🏋️":
    st.header("תיעוד אימון")
    with st.form("workout_form", clear_on_submit=True):
        ex_name = st.text_input("שם התרגיל")
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            sets = st.number_input("סטים", min_value=1, step=1)
        with c2:
            reps = st.number_input("חזרות", min_value=1, step=1)
        with c3:
            weight = st.number_input("משקל (ק"ג)", min_value=0, step=1)
        with c4:
            rest = st.number_input("מנוחה (ש')", min_value=0, step=5)
            
        add_ex = st.form_submit_button("הוסף תרגיל לאימון")
        if add_ex:
            st.session_state.workout_logs.append({
                "תרגיל": ex_name, "סטים": sets, "חזרות": reps, "משקל": weight, "מנוחה": rest
            })
            st.success(f"התרגיל {ex_name} נוסף!")

# --- סיכום נתונים ---
elif menu == "סיכום נתונים 📊":
    st.header("סיכום יומי")
    
    if st.session_state.food_logs:
        st.subheader("תזונה")
        df_food = pd.DataFrame(st.session_state.food_logs)
        st.table(df_food)
        
        # חישוב סך הכל
        total_p = df_food['חלבון'].sum()
        total_c = df_food['פחמימות'].sum()
        total_f = df_food['שומן'].sum()
        st.metric("סה''כ קלוריות", f"{df_food['קלוריות'].sum()} kcal")
        st.write(f"🧬 חלבון: {total_p}ג' | 🥖 פחמימות: {total_c}ג' | 🥑 שומן: {total_f}ג'")
    else:
        st.info("עדיין לא הזנת אוכל היום.")

    st.divider()

    if st.session_state.workout_logs:
        st.subheader("אימון")
        st.table(pd.DataFrame(st.session_state.workout_logs))
    else:
        st.info("עדיין לא הזנת תרגילים היום.")
