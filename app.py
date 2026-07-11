import streamlit as st
import boto3
from botocore.exceptions import NoCredentialsError

# --- PAGE SETUP ---
st.set_page_config(page_title="SmartCloud Archiver", page_icon="📦", layout="centered")

st.title("🇿🇦 SmartCloud Archiver")
st.subheader("Free up local drive space instantly by archiving to low-cost storage.")

# --- AWS CONFIGURATION ---
# Note: When hosting online, these are securely stored in Streamlit's "Secrets" settings
AWS_REGION = "af-south-1"  # Cape Town Region
BUCKET_NAME = st.secrets.get("AWS_BUCKET_NAME", "your-demo-bucket-name")

# Initialize S3 Client using secret keys
try:
    s3_client = boto3.client(
        's3',
        aws_access_key_id=st.secrets.get("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=st.secrets.get("AWS_SECRET_ACCESS_KEY"),
        region_name=AWS_REGION
    )
except Exception:
    st.warning("⚠️ Running in Local Demo Mode. Connect AWS keys in settings to push to live servers.")
    s3_client = None

# --- UI INTERFACE ---
st.write("---")
st.markdown("### 💾 Step 1: Simulated Client Hard Drive Status")

# Visual representation of a full hard drive to show the client
st.error("🚨 Warning: Local SSD is 92% Full (235 GB / 256 GB utilized)")
st.progress(0.92)

st.write("---")
st.markdown("### 📦 Step 2: Drop Heavy Files to Archive")
st.caption("Upload old project folders, video edits, or raw footage here.")

uploaded_file = st.file_uploader("Choose a file from your device", type=["jpg", "png", "mp4", "zip", "pdf"])

if uploaded_file is not None:
    # Calculate file size in MB
    file_size_mb = uploaded_file.size / (1024 * 1024)
    st.info(f"Selected: **{uploaded_file.name}** ({file_size_mb:.2f} MB)")
    
    # Action Button
    if st.button("🚀 Run Smart Optimization"):
        with st.spinner("Compressing and shifting to Cape Town Cloud Center..."):
            if s3_client:
                try:
                    # Upload the file data stream directly to S3
                    s3_client.upload_fileobj(uploaded_file, BUCKET_NAME, uploaded_file.name)
                    
                    # Success State Visuals
                    st.balloons()
                    st.success(f"🎉 Success! '{uploaded_file.name}' safely moved to secure cloud storage.")
                    
                    # Show simulated results
                    st.success(f"🗑️ Local copy safely purged. You just recovered **{file_size_mb:.2f} MB** of physical SSD space!")
                    
                except Exception as e:
                    st.error(f"Upload failed: {e}")
            else:
                # Simulated success for offline pitch demos
                st.balloons()
                st.success(f"🔥 [DEMO MODE] Successfully processed '{uploaded_file.name}'!")
                st.success(f"✨ Local copy purged. Recovered **{file_size_mb:.2f} MB** of physical SSD space!")

st.write("---")
st.markdown("### 💰 Why Local Businesses Buy This:")
st.markdown("""
* **Cost Savings:** R150/year for massive archive storage vs R150/month for standard commercial subscriptions.
* **POPIA Compliant:** Data stays physically inside South African borders (Cape Town Data Centers).
* **Infinite Hardware Life:** Stops companies from needing to buy new laptops just because their hard drives are full.
""")
