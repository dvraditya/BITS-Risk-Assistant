import streamlit as st
import requests
import json

# Set page config
st.set_page_config(page_title="GenAI Shop Risk Assessment", layout="wide")

st.title("🛍️ GenAI Shop Risk Assessment")
st.markdown("""
This application uses a multi-agent system to verify shop details against an uploaded image.
1. **Upload an image** of the shop.
2. **Enter the shop details** (JSON).
3. **Submit** for analysis.
""")

import os

# Sidebar for configuration (optional, maybe API URL)
st.sidebar.header("Configuration")
default_api_url = os.environ.get("BACKEND_URL", "http://localhost:8000/assess")
api_url = st.sidebar.text_input("Backend API URL", value=default_api_url)

# Main layout
col1, col2 = st.columns(2)

with col1:
    st.header("1. Upload Shop Image")
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png", "webp"])

    if uploaded_file is not None:
        st.image(uploaded_file, caption="Uploaded Shop Image", use_column_width=True)

with col2:
    st.header("2. Enter Shop Details")

    default_json = {
        "store_name": "Joe's Electronics",
        "Address": "123 Main St",
        "merchant_category": "electronics",
        "store_mobility": "fixed",
        "store_type": "brick_walled",
        "revenue_band": "medium"
    }

    json_input = st.text_area(
        "Paste JSON here",
        value=json.dumps(default_json, indent=4),
        height=300
    )

st.markdown("---")

if st.button("🔍 Assess Risk", type="primary"):
    if not uploaded_file:
        st.error("Please upload an image.")
    elif not json_input:
        st.error("Please provide shop details.")
    else:
        # Validate JSON locally before sending
        try:
            parsed_json = json.loads(json_input)

            # Prepare request
            files = {
                "file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)
            }
            data = {
                "data": json_input
            }

            with st.spinner("Agents are analyzing the image and verifying details..."):
                try:
                    response = requests.post(api_url, files=files, data=data)

                    if response.status_code == 200:
                        result = response.json()

                        st.header("3. Analysis Result")

                        if result["review_required"]:
                            st.error(f"⚠️ Review Required")
                            st.markdown(f"**Reason:** {result['reason']}")
                        else:
                            st.success(f"✅ Review Not Required")
                            st.markdown(f"**Reason:** {result['reason']}")

                        with st.expander("View Extracted Details from Image"):
                            st.json(result["extracted_details"])

                    else:
                        st.error(f"Error {response.status_code}: {response.text}")

                except requests.exceptions.ConnectionError:
                    st.error("Could not connect to the backend. Is it running?")

        except json.JSONDecodeError:
            st.error("Invalid JSON format. Please check your input.")
