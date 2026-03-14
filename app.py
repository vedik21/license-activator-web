import streamlit as st
import requests
import json
import os

# --- CONFIGURATION ---
# In production, set this as an environment variable or use streamlit secrets
API_KEY = os.getenv("SELL_APP_API_KEY", "QDzKKco6oI8TlVhgUOipZhKibeF8phYdZlJAaH1X4137564e")
URL = "https://sell.app/api/v2/licenses/activate"

st.set_page_config(page_title="Admin License Activator", page_icon="🔑")

# UI Header
st.title("🚀 License Activation")
st.markdown("---")

# Input Fields
license_key = st.text_input("License Key", placeholder="Enter license key here...")
instance_name = st.text_input("Instance Name", placeholder="e.g. user@email.com")

if st.button("ACTIVATE NOW", use_container_width=True):
    if not license_key or not instance_name:
        st.warning("⚠️ Both License Key and Instance Name are required.")
    else:
        with st.spinner("Processing Activation..."):
            payload = json.dumps({
                "license_key": license_key,
                "instance_name": instance_name
            })
            
            headers = {
                'Content-Type': 'application/json',
                'accept': 'application/json',
                'Authorization': f'Bearer {API_KEY}'
            }

            try:
                response = requests.post(URL, headers=headers, data=payload)
                
                if response.status_code in [200, 201]:
                    st.success("✅ ACTIVATION SUCCESSFUL")
                    st.balloons()
                else:
                    error_data = response.json()
                    error_msg = error_data.get('message', 'Unknown Error')
                    st.error(f"❌ FAILED: {response.status_code}")
                    st.write(f"Server responded: {error_msg}")

            except Exception as e:
                st.error(f"❌ CONNECTION ERROR: {str(e)}")

# Footer
st.markdown("---")
st.caption("IDLE - READY FOR INPUT")