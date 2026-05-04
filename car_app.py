import streamlit as st
import pandas as pd

# הגדרות דף
st.set_page_config(page_title="מחשבון רכישה מול ליסינג", layout="wide")

st.title("🚗 מחשבון השוואה: רכישת רכב מול ליסינג והשקעה")
st.markdown("אפליקציה זו משווה בין שתי חלופות: קניית רכב בבעלות והפסד ירידת הערך, מול השקעת ההון ותשלום חודשי לליסינג.")

# סרגל צד לקלט נתונים
st.sidebar.header("⚙️ נתוני בסיס")
purchase_price = st.sidebar.number_input("מחיר רכישת רכב (₪)", value=203000, step=1000)
depreciation_rate = st.sidebar.slider("ירידת ערך שנתית (%)", 0, 30, 15)
years = st.sidebar.slider("תקופת בדיקה (שנים)", 1, 5, 3)

st.sidebar.header("💰 נתוני השקעה (אלטרנטיבה)")
investment_amount = st.sidebar.number_input("סכום להשקעה (₪)", value=195000, step=1000)
annual_yield = st.sidebar.slider("תשואה שנתית צפויה (%)", 0, 20, 15)
tax_rate = st.sidebar.slider("מס רווח הון (%)", 0, 25, 25)

st.sidebar.header("📉 נתוני ליסינג")
down_payment = st.sidebar.number_input("מקדמה לליסינג (₪)", value=15900)
monthly_payment = st.sidebar.number_input("תשלום חודשי קבוע (₪)", value=3300)

st.sidebar.header("🔧 הוצאות נלוות (לרכב בבעלות)")
insurance_annual = st.sidebar.number_input("ביטוח (מקיף+חובה) שנתי", value=6000)
license_fee = st.sidebar.number_input("אגרת רישוי שנתית", value=2200)
maintenance_annual = st.sidebar.number_input("טיפולים ותחזוקה שנתית", value=800)

# חישובים - מסלול רכישה
st.header("📊 ניתוח תוצאות")
col1, col2 = st.columns(2)

with col1:
    st.subheader("חלופת רכישה בבעלות")
    current_value = purchase_price
    depreciation_data = []
    for i in range(1, years + 1):
        loss = current_value * (depreciation_rate / 100)
        current_value -= loss
        depreciation_data.append({"שנה": i, "שווי רכב": round(current_value), "ירידת ערך מצטברת": round(purchase_price - current_value)})
    
    total_expenses_own = (insurance_annual + license_fee + maintenance_annual) * years
    total_loss_own = (purchase_price - current_value) + total_expenses_own
    
    st.dataframe(pd.DataFrame(depreciation_data), use_container_width=True)
    st.metric("סה\"כ ירידת ערך וביטוחים", f"₪{total_loss_own:,.0f}")

# חישובים - מסלול ליסינג והשקעה
with col2:
    st.subheader("חלופת ליסינג והשקעה")
    # רווח מהשקעה (ריבית דריבית)
    investment_final = investment_amount * ((1 + annual_yield/100) ** years)
    profit_before_tax = investment_final - investment_amount
    profit_after_tax = profit_before_tax * (1 - tax_rate/100)
    
    total_leasing_cost = down_payment + (monthly_payment * 12 * years)
    
    net_leasing_position = profit_after_tax - total_leasing_cost
    
    st.write(f"**רווח מהשקעה (נטו):** ₪{profit_after_tax:,.0f}")
    st.write(f"**עלות ליסינג כוללת:** ₪{total_leasing_cost:,.0f}")
    st.metric("מאזן סופי (רווח פחות עלות)", f"₪{net_leasing_position:,.0f}")

# סיכום והשוואה
st.divider()
st.header("🏁 שורה תחתונה")

diff = net_leasing_position + total_loss_own
if diff > 0:
    st.success(f"חלופת הליסינג וההשקעה עדיפה ב-**₪{diff:,.0f}**")
else:
    st.error(f"חלופת הרכישה בבעלות עדיפה ב-**₪{abs(diff):,.0f}**")

# שאלות לבדיקה מול חברת הליסינג
with st.expander("📋 דגשים לבדיקה מול חברת הליסינג"):
    st.write("""
    * **מקרה תאונה:** מי נושא בירידת הערך? מה גובה ההשתתפות העצמית?
    * **יציאה מוקדמת:** מה הקנס אם רוצים לסיים לפני תום 3 שנים?
    * **תחזוקה:** האם הטיפולים כוללים צמיגים ומגבים?
    * **הצמדה:** האם התשלום החודשי צמוד למדד המחירים לצרכן?
    """)