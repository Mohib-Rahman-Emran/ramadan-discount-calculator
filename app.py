import streamlit as st

st.set_page_config(page_title="MRE Calculator", page_icon="🧮")

st.title("MRE Calculator")
st.subheader("Ramadan Student Fee Discount Calculator")
st.write("Calculate a student's discounted monthly tuition in Afghanis (Afg).")

orig_fee = st.number_input("Original Monthly Fee (Afg)", min_value=0.0, value=1000.0, step=50.0)
discount = st.slider("Ramadan Discount (%)", min_value=0, max_value=100, value=50)

final_fee = (1 - discount / 100) * orig_fee
saved_amount = orig_fee - final_fee

st.success(f"Final Payable Fee: {final_fee:,.0f} Afg (Student saves {saved_amount:,.0f} Afg)")

st.divider()
st.caption("Built by Mohib Rahman Emran (MRE)")


