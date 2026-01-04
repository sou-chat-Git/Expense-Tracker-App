import pandas as pd
import streamlit as st

#Header
st.title("Smart Expense Tracker")
st.write("Analyze your monthly expenses and flag unusual spending.")

#File Upload
uploaded_file = st.file_uploader("Upload your expenses csv",type=["csv"])
if uploaded_file is not None:
    #Load CSV
    df = pd.read_csv(uploaded_file)
    df['date']=pd.to_datetime(df["date"])

    st.subheader("Raw Data")
    st.dataframe(df)

    #basic calculations:
    total_monthly_expense = df['amount'].sum()
    category_wise_expense = df.groupby("category")["amount"].sum()
    payment_mode_wise = df.groupby("payment_mode")["amount"].sum()

    sub_cat_df = df.groupby("description")["amount"].sum()
    sorted_sub_cat = sub_cat_df.sort_values(ascending=False)
    top_5_sub_cat= sorted_sub_cat.head(5)

    st.subheader("Total Monthly Expenses")
    st.write(f"${total_monthly_expense}")

    st.subheader("Category Wise Expense")
    st.bar_chart(category_wise_expense)

    st.subheader("Payment Mode Wise Expense")
    st.bar_chart(payment_mode_wise)

    st.subheader("Top 5 Sub-Category Wise Expense")
    st.bar_chart(top_5_sub_cat)

    #anomaly detection:
    daily_total = df.groupby("date")["amount"].sum()
    daily_average = daily_total.mean()
    high_spend_days = daily_total[daily_total>2*daily_average]

    st.subheader("High Spending Days")
    if not high_spend_days.empty:
        st.write(high_spend_days)
        
        high_spend_dates = high_spend_days.index.to_list()
        high_spend_df = df[df['date'].isin(high_spend_dates)]
        st.subheader("High Spend days Expense Distribution")
        st.dataframe(high_spend_df)
    else:
        st.write("No unusually high spending days detected!")
else:
    st.write("Please upload a file to continue")

