import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---- App Title ----
st.set_page_config(page_title="Investment Portfolio Summary", layout="wide")
st.title("💼 Investment Portfolio Summary")

# ---- Portfolio Data ----
data = {
    "Asset Class": [
        "Public Provident Fund (PPF)",
        "Senior Citizen Savings Scheme (SCSS)",
        "National Savings Certificate (NSC)",
        "Bank Fixed Deposits (FDs)",
        "Post Office Monthly Income Scheme",
        "Debt Mutual Funds",
        "Government Bonds/Gilt Funds"
    ],
    "Risk Level": ["Very Low", "Very Low", "Very Low", "Very Low", "Very Low", "Low", "Low"],
    "Expected Annual Return": [7.1, 8.2, 7.7, 7.0, 7.4, 8.0, 7.3],
    "Investment Time Horizon": ["15 years", "5 years", "5 years", "1-10 years", "5 years", "3-5 years", "5-10 years"],
    "Allocation %": [25, 20, 15, 15, 10, 10, 5]
}

df = pd.DataFrame(data)

# ---- Display Data ----
st.subheader("📊 Portfolio Data Table")
st.dataframe(df, use_container_width=True)

# ---- Portfolio Summary ----
avg_return = (df['Expected Annual Return'] * df['Allocation %']).sum() / 100
st.subheader("📈 Portfolio Summary")
st.markdown(f"**Average Expected Annual Return:** {avg_return:.2f}%")
st.markdown("**Overall Risk Level:** Very Low to Low")
st.markdown("**Average Investment Horizon:** 5–10 years")

# ---- Pie Chart for Allocation ----
st.subheader("🧩 Allocation by Asset Class")
fig1, ax1 = plt.subplots()
ax1.pie(df['Allocation %'], labels=df['Asset Class'], autopct='%1.1f%%', startangle=90)
ax1.axis('equal')  # Equal aspect ratio ensures pie chart is circular
st.pyplot(fig1)

# ---- Bar Chart for Returns ----
st.subheader("💹 Expected Annual Return by Asset Class")
fig2, ax2 = plt.subplots()
ax2.barh(df['Asset Class'], df['Expected Annual Return'], color='skyblue')
ax2.set_xlabel('Expected Annual Return (%)')
ax2.set_ylabel('Asset Class')
st.pyplot(fig2)

# ---- Insights ----
st.subheader("💬 Insights")
st.markdown("""
- ✅ 90% of investments are in **Very Low Risk** instruments — ideal for capital preservation.
- ⚖️ Balanced mix of **fixed-return** and **market-linked** instruments.
- 💰 Suitable for **conservative or retirement-focused investors**.
- 📊 Consider adding **10–15% equity exposure** for higher long-term growth.
""")

# ---- Footer ----
st.markdown("---")
st.markdown("Created by **Nikhil Sharma** | Streamlit Portfolio App")
