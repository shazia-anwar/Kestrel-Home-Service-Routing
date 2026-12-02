import streamlit as st
import requests

st.set_page_config(
    page_title="Kestrel Home - Service Routing",
    page_icon="🏠",
    layout="centered"
)

# API URL
API_URL = "http://127.0.0.1:8000/predict"

st.title("🏠 Kestrel Home")
st.subheader("AI-Powered Service Request Routing")

st.write(
    "Enter customer request details to get an AI-recommended service team."
)

# Input form
with st.form("service_request_form"):
    st.subheader("Customer Request Details")
    
    request_id = st.text_input(
        "Request ID",
        value="SR999999"
    )
    
    created_at_ist = st.text_input(
        "Created At (IST)",
        value="2026-12-01 10:30:00"
    )
    
    channel = st.selectbox(
        "Channel",
        ["WhatsApp", "Phone", "Email", "Website", "Other"]
    )
    
    product_family = st.text_input(
        "Product Family",
        value="Water Purifier"
    )
    
    warranty_status = st.selectbox(
        "Warranty Status",
        ["In Warranty", "Out of Warranty", "Unknown"]
    )
    
    request_text = st.text_area(
        "Customer Request",
        value="My water purifier is leaking and not working properly."
    )
    
    source = st.selectbox(
        "Request Source",
        ["CRM", "Website", "Call Centre", "Other"]
    )
    
    submitted = st.form_submit_button(
        "Predict Service Team",
        use_container_width=True
    )

# Call prediction API
if submitted:
    if not request_text.strip():
        st.error("Please enter the customer request.")
    else:
        request_data = {
            "request_id": request_id,
            "created_at_ist": created_at_ist,
            "channel": channel,
            "product_family": product_family,
            "warranty_status": warranty_status,
            "request_text": request_text,
            "source": source
        }
        
        try:
            with st.spinner("Analyzing customer request..."):
                response = requests.post(
                    API_URL,
                    json=request_data,
                    timeout=30
                )
            
            if response.status_code == 200:
                result = response.json()
                
                st.success("Prediction completed successfully!")
                
                st.subheader("AI Routing Recommendation")
                
                st.metric(
                    "Recommended Service Team",
                    result["predicted_team"]
                )
                
                confidence = result["confidence"]
                
                st.write(
                    f"Model confidence: {confidence * 100:.2f}%"
                )
                
                st.progress(confidence)
                
                st.subheader("Employee-readable Reasons")
                
                for reason in result["reasons"]:
                    st.write("•", reason)
                
                if confidence < 0.50:
                    st.warning(
                        "Low confidence. Please review this request manually before routing."
                    )
                elif confidence < 0.70:
                    st.warning(
                        "Moderate confidence. Employee verification is recommended."
                    )
                else:
                    st.info(
                        "Please verify the recommendation before final routing."
                    )
            
            else:
                st.error(
                    f"API Error: {response.status_code} - {response.text}"
                )
        
        except requests.exceptions.ConnectionError:
            st.error(
                "Cannot connect to the API. Please start the FastAPI server first."
            )
        
        except requests.exceptions.Timeout:
            st.error("The API request timed out. Please try again.")
        
        except Exception as error:
            st.error(f"Unexpected error: {error}")

st.divider()

st.caption(
    "AI recommendations are decision-support only. "
    "Final routing should be verified by an employee."
)
