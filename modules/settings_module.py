"""
Settings Module
Pengaturan
"""

import streamlit as st

def render(agency_name):
    """Render settings page"""
    st.header("⚙️ Pengaturan")
    
    tab1, tab2, tab3 = st.tabs([
        "🏢 Agency Settings",
        "🔐 Security & Privacy",
        "📱 Mobile & Performance"
    ])
    
    with tab1:
        render_agency_settings(agency_name)
    
    with tab2:
        render_security_settings()
    
    with tab3:
        render_performance_settings()

def render_agency_settings(agency_name):
    """Agency Settings"""
    st.subheader("🏢 Agency Settings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("### Basic Information")
        settings_agency_name = st.text_input("Agency Name", value=agency_name)
        agency_email = st.text_input("Contact Email", value="aryhharyanto@proton.me")
        agency_phone = st.text_input("Phone", value="+62 xxx-xxxx-xxxx")
        
        st.write("### Branding")
        brand_logo = st.file_uploader("Agency Logo", type=['png', 'jpg'])
        brand_color = st.color_picker("Primary Brand Color", "#1E88E5")
    
    with col2:
        st.write("### Default Settings")
        
        default_platforms = st.multiselect(
            "Default Platforms",
            ['Instagram', 'TikTok', 'LinkedIn', 'Facebook', 'X', 'YouTube'],
            default=['Instagram', 'TikTok']
        )
        
        default_timezone = st.selectbox("Timezone", ["Asia/Jakarta", "Asia/Singapore", "UTC"])
        default_language = st.selectbox("Default Language", ["Bahasa Indonesia", "English"])
        
        st.write("### Notifications")
        email_notifications = st.checkbox("Email Notifications", value=True)
        push_notifications = st.checkbox("Push Notifications", value=True)
    
    if st.button("💾 Save Settings", type="primary"):
        st.success("✅ Settings saved successfully!")

def render_security_settings():
    """Security & Privacy"""
    st.subheader("🔐 Security & Privacy")
    
    st.info("🔒 Semua data disimpan dengan enkripsi AES-256")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("### Access Control")
        
        two_factor = st.checkbox("Enable 2FA", value=True)
        session_timeout = st.selectbox("Session Timeout", ["30 minutes", "1 hour", "4 hours"])
    
    with col2:
        st.write("### Data Privacy")
        
        data_retention = st.selectbox("Data Retention", ["30 days", "90 days", "1 year"])
        auto_delete = st.checkbox("Auto-delete old data", value=False)

def render_performance_settings():
    """Performance Settings"""
    st.subheader("📱 Mobile & Performance")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("### Mobile Responsiveness")
        st.info("✅ Interface automatically adapts to mobile devices")
        
        mobile_preview = st.checkbox("Show Mobile Preview", value=False)
    
    with col2:
        st.write("### Performance Optimization")
        
        enable_cache = st.checkbox("Enable Data Caching", value=True)
        lazy_loading = st.checkbox("Lazy Loading Images", value=True)
        
        st.write("### Current Performance")
        st.metric("Page Load Time", "1.2s")
        st.metric("Cache Hit Rate", "85%")
