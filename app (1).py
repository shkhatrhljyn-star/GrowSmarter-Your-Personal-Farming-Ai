import streamlit as st

st.set_page_config(page_title="GrowSmarter", layout="centered")

st.markdown("""
<style>
    .main {background: linear-gradient(#a8e6a1, #ffffff);}
    .big-font {font-size: 3.5rem !important; color: #1b5e20; text-align: center; font-weight: bold;}
    .card {background: white; padding: 2rem; border-radius: 20px; box-shadow: 0 6px 15px rgba(0,0,0,0.1); margin: 1rem; text-align: center;}
</style>
""", unsafe_allow_html=True)

st.markdown("<p class='big-font'>🌱 GrowSmarter</p>", unsafe_allow_html=True)
st.markdown("<div class='card'>", unsafe_allow_html=True)

st.write("### Your Personal Farming AI")
st.write("Register your farm and get daily smart alerts")

if st.button("Register My Farm", use_container_width=True):
    st.session_state.show_form = True

if st.session_state.get('show_form', False):
    with st.form("farm_form"):
        name = st.text_input("Full Name")
        phone = st.text_input("Phone (for alerts)")
        col1, col2 = st.columns(2)
        with col1:
            lat = st.number_input("Latitude", value=31.95)
        with col2:
            lon = st.number_input("Longitude", value=35.91)
        crop = st.selectbox("Main Crop", ["Corn", "Wheat", "Tomatoes", "Olives"])
        
        if st.form_submit_button("Save My Farm"):
            st.success(f"Welcome, {name}! Your farm is registered.")
            st.session_state.user = {"name": name, "phone": phone, "lat": lat, "lon": lon, "crop": crop}
            st.session_state.show_dashboard = True

if st.session_state.get('show_dashboard', False):
    user = st.session_state.user
    st.markdown(f"### 👋 Hello, **{user['name']}**")
    st.metric("Crop", user['crop'])
    st.metric("Location", f"{user['lat']}, {user['lon']}")
    st.info("🌧️ Daily alerts will be sent to your phone soon!")

st.markdown("</div>", unsafe_allow_html=True)
