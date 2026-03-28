import streamlit as st
from vision import analyze_crop_damage
import os

st.set_page_config(page_title="AgriNyay", page_icon="🌾")

st.title("🌾 AgriNyay: AI Justice for Farmers")
st.markdown("---")

# 1. Input Section
st.sidebar.header("Step 1: Upload Evidence")
uploaded_file = st.sidebar.file_uploader("Upload field photo", type=['jpg', 'jpeg', 'png'])

# 2. Execution Section
if uploaded_file is not None:
    # Show the image to the user
    st.image(uploaded_file, caption="Uploaded Field Photo", use_container_width=True)
    
    if st.button("🔍 Run AI Analysis"):
        with st.spinner("Member 1's Vision Module is analyzing..."):
            # Save temp file for the vision module
            with open("temp_img.jpg", "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            # CALL YOUR MODULE
            result = analyze_crop_damage("temp_img.jpg")
            
            # Display Results in a nice layout
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Crop Identified", result.get('crop', 'Unknown'))
                st.metric("Damage Type", result.get('damage_type', 'None'))
            with col2:
                st.metric("Loss Percentage", f"{result.get('loss', 0)}%")
                st.metric("AI Confidence", f"{result.get('confidence', 0)*100}%")

            st.success("Analysis Complete! Data ready for Member 2 (Weather Check).")
else:
    st.info("Please upload an image in the sidebar to begin.")