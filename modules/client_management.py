"""
Client Management Module
Manajemen Klien & Komunitas
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

def render(platforms):
    """Render client management page"""
    st.header("👥 Manajemen Klien & Komunitas")
    
    tab1, tab2, tab3 = st.tabs([
        "📬 Unified Social Inbox",
        "🎯 Multi-Client Dashboard",
        "🔍 Social Listening"
    ])
    
    with tab1:
        render_social_inbox(platforms)
    
    with tab2:
        render_multi_client_dashboard(platforms)
    
    with tab3:
        render_social_listening(platforms)

def render_social_inbox(platforms):
    """Unified Social Inbox"""
    st.subheader("📬 Unified Social Inbox")
    
    inbox_filter = st.multiselect(
        "Filter Platform",
        platforms if platforms else ['Instagram', 'TikTok'],
        default=platforms if platforms else ['Instagram']
    )
    
    # Simulasi inbox
    inbox_messages = [
        {
            'platform': 'Instagram',
            'type': 'Comment',
            'from': '@user123',
            'message': 'Produknya bagus! Gimana cara order?',
            'time': '5 menit yang lalu',
            'status': 'Unread'
        },
        {
            'platform': 'TikTok',
            'type': 'Comment',
            'from': '@tiktoker456',
            'message': 'Keren banget videonya! 🔥',
            'time': '15 menit yang lalu',
            'status': 'Unread'
        },
    ]
    
    st.metric("Unread", len([m for m in inbox_messages if m['status'] == 'Unread']))
    
    for msg in inbox_messages:
        with st.container():
            st.write(f"**{msg['platform']}** - {msg['type']}")
            st.write(f"**From:** {msg['from']}")
            st.write(f"*{msg['message']}*")
            st.caption(msg['time'])
            
            if st.button(f"↩️ Reply", key=f"reply_{msg['from']}"):
                st.info("Reply interface")
            st.divider()

def render_multi_client_dashboard(platforms):
    """Multi-Client Dashboard"""
    st.subheader("🎯 Multi-Client Dashboard")
    
    with st.expander("➕ Add New Client"):
        new_client_name = st.text_input("Nama Klien")
        new_client_industry = st.selectbox("Industri", ["E-commerce", "F&B", "Fashion", "Tech"])
        
        if st.button("Add Client", type="primary"):
            new_client = {
                'name': new_client_name,
                'industry': new_client_industry,
                'platforms': platforms,
                'added_date': datetime.now()
            }
            st.session_state.clients.append(new_client)
            st.success(f"✅ Client {new_client_name} added!")
    
    # Client overview
    if st.session_state.clients:
        st.write("### All Clients Overview")
        
        all_clients_data = []
        for client in st.session_state.clients:
            all_clients_data.append({
                'Client': client['name'],
                'Industry': client['industry'],
                'Platforms': len(client['platforms']),
                'Active Posts': np.random.randint(5, 25)
            })
        
        df_all_clients = pd.DataFrame(all_clients_data)
        st.dataframe(df_all_clients, use_container_width=True)
    else:
        st.info("Belum ada klien terdaftar.")

def render_social_listening(platforms):
    """Social Listening"""
    st.subheader("🔍 Social Listening")
    
    brand_keywords = st.text_input(
        "Brand Keywords",
        placeholder="nama brand, produk, hashtag"
    )
    
    if st.button("🔍 Start Monitoring", type="primary"):
        st.success("✅ Monitoring started!")
    
    # Simulasi data
    col1, col2, col3, col4 = st.columns(4)
    
    total_mentions = np.random.randint(150, 500)
    positive = int(total_mentions * 0.65)
    neutral = int(total_mentions * 0.25)
    negative = total_mentions - positive - neutral
    
    with col1:
        st.metric("Total Mentions", total_mentions)
    with col2:
        st.metric("Positive", f"{positive} ({positive/total_mentions*100:.0f}%)")
    with col3:
        st.metric("Neutral", f"{neutral}")
    with col4:
        st.metric("Negative", f"{negative}")
