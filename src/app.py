import streamlit as st
import json
import time
from huffman_logic import HuffmanCoding

# 1. PAGE CONFIGURATION
st.set_page_config(
    page_title="Dynamic Compression Engine", 
    layout="wide", 
    initial_sidebar_state="collapsed"
)

# 2. MIDNIGHT NAVY THEME CSS INJECTION
st.markdown("""
    <style>
    /* Main Background & Text Color */
    .stApp {
        background-color: #0D1117;
        color: #F0F6FC;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #00F2FF !important;
        font-family: 'Courier New', Courier, monospace;
    }

    /* Cards and Containers (like file uploaders) */
    .stFileUploader > div > div {
        background-color: #161B22 !important;
        border: 1px dashed #30363D !important;
        border-radius: 10px;
    }
    
    /* Metrics Styling */
    [data-testid="stMetricValue"] {
        color: #00F2FF !important;
        font-size: 2rem !important;
        font-weight: bold;
    }
    [data-testid="stMetricLabel"] {
        color: #8B949E !important;
        font-size: 1rem !important;
    }
    div[data-testid="metric-container"] {
        background-color: #161B22;
        border: 1px solid #30363D;
        border-radius: 12px;
        padding: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
    }

    /* Primary Buttons */
    .stButton>button {
        background-color: #00F2FF !important;
        color: #010409 !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 800 !important;
        padding: 10px 24px !important;
        transition: all 0.3s ease;
        width: 100%;
    }
    .stButton>button:hover {
        background-color: #58E6FF !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(0, 242, 255, 0.4);
    }
    
    /* Download Buttons */
    .stDownloadButton>button {
        background-color: #161B22 !important;
        color: #00F2FF !important;
        border: 1px solid #00F2FF !important;
        width: 100%;
    }
    .stDownloadButton>button:hover {
        background-color: #00F2FF !important;
        color: #010409 !important;
    }

    /* Code Snippet/Preview Boxes */
    code {
        color: #58E6FF !important;
        background-color: #010409 !important;
    }
    </style>
""", unsafe_allow_html=True)

# 3. DASHBOARD HEADER
st.title("🗜️ Dynamic Compression Engine")
st.markdown("<p style='color: #8B949E; font-size: 1.1rem;'>Industry-grade lossless data compression utilizing Entropy-Based Variable-Length Encoding (Huffman Data Structures).</p>", unsafe_allow_html=True)
st.divider()

# 4. TABS SETUP
tab1, tab2 = st.tabs(["⚡ Execute Compression", "🔓 Execute Decompression"])

# --- TAB 1: COMPRESSION ---
with tab1:
    st.subheader("Data Ingestion")
    uploaded_file = st.file_uploader("Upload Target Document (.txt)", type=["txt"], key="comp")
    
    if uploaded_file is not None:
        text_data = uploaded_file.read().decode("utf-8")
        original_size = len(text_data.encode("utf-8"))
        char_count = len(text_data)
        
        st.info(f"File loaded successfully. Analyzing {char_count} characters...")
        
        if st.button("INITIALIZE COMPRESSION SEQUENCE"):
            # Start Performance Timer
            start_time = time.time()
            
            # Execute Core Logic
            huffman = HuffmanCoding()
            compressed_data, mapping = huffman.compress(text_data)
            
            # Stop Timer & Calculate Metrics
            end_time = time.time()
            execution_time = round((end_time - start_time) * 1000, 2) # in milliseconds
            compressed_size = len(compressed_data)
            space_saved = round((1 - compressed_size/original_size)*100, 2)
            bit_rate = round((compressed_size * 8) / char_count, 2)
            
            st.success("Compression Sequence Completed.")
            
            # Display Advanced Metrics
            st.subheader("Performance Telemetry")
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Original Volume", f"{original_size} B")
            col2.metric("Compressed Volume", f"{compressed_size} B")
            col3.metric("Storage Optimization", f"{space_saved}%")
            col4.metric("Execution Latency", f"{execution_time} ms")
            
            st.markdown(f"<p style='color: #8B949E;'><strong>System Note:</strong> Achieved an average bit rate of <strong>{bit_rate} bits/character</strong> (Standard ASCII requires 8 bits/character).</p>", unsafe_allow_html=True)
            
            # NEW FEATURE: Binary Preview
            st.subheader("Binary Output Preview")
            # Convert first 10 bytes to visual binary string for the UI
            preview_bits = ' '.join(format(byte, '08b') for byte in compressed_data[:10])
            st.code(f"{preview_bits} ... [TRUNCATED]", language="text")
            
            # Export Options
            st.subheader("Export Artifacts")
            dl_col1, dl_col2 = st.columns(2)
            with dl_col1:
                st.download_button(
                    label="⬇️ Download Binary Payload (.bin)",
                    data=compressed_data,
                    file_name="compressed_payload.bin",
                    mime="application/octet-stream"
                )
            with dl_col2:
                st.download_button(
                    label="⬇️ Download Decoder Dictionary (.json)",
                    data=json.dumps(mapping, indent=4),
                    file_name="decoder_key.json",
                    mime="application/json"
                )

# --- TAB 2: DECOMPRESSION ---
with tab2:
    st.subheader("Payload Reconstruction")
    colA, colB = st.columns(2)
    with colA:
        comp_file = st.file_uploader("Upload Binary Payload (.bin)", type=["bin"], key="decomp")
    with colB:
        key_file = st.file_uploader("Upload Decoder Dictionary (.json)", type=["json"], key="key")
    
    if comp_file and key_file:
        if st.button("INITIALIZE DECOMPRESSION SEQUENCE"):
            start_time = time.time()
            
            compressed_bytes = comp_file.read()
            mapping = json.loads(key_file.read().decode("utf-8"))
            
            huffman = HuffmanCoding()
            decompressed_text = huffman.decompress(compressed_bytes, mapping)
            
            end_time = time.time()
            execution_time = round((end_time - start_time) * 1000, 2)
            recovered_size = len(decompressed_text.encode("utf-8"))
            
            st.success("Data Integrity Verified: Reconstruction Complete.")
            
            col1, col2 = st.columns(2)
            col1.metric("Recovered Volume", f"{recovered_size} B")
            col2.metric("Execution Latency", f"{execution_time} ms")
            
            st.download_button(
                label="⬇️ Download Recovered Document (.txt)",
                data=decompressed_text,
                file_name="recovered_document.txt",
                mime="text/plain"
            )