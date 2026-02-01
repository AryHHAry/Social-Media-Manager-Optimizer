"""
Collaboration Module
Kolaborasi & Workflow
"""

import streamlit as st
import pandas as pd
import numpy as np

def render(client_name):
    """Render collaboration page"""
    st.header("🤝 Kolaborasi & Workflow")
    
    tab1, tab2, tab3, tab4 = st.tabs([
        "✅ Approval Workflow",
        "👤 Role Management",
        "💬 Internal Notes",
        "🔗 Client Portal"
    ])
    
    with tab1:
        render_approval_workflow()
    
    with tab2:
        render_role_management(client_name)
    
    with tab3:
        render_internal_notes()
    
    with tab4:
        render_client_portal(client_name)

def render_approval_workflow():
    """Approval Workflow"""
    st.subheader("✅ Approval Workflow")
    st.write("Alur persetujuan: Kreator → Manajer → Klien")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.write("### 📝 Draft (Kreator)")
        st.metric("Pending Review", "5")
        if st.button("View Drafts"):
            st.info("Drafts pending approval:\n- Post IG #23\n- Reels TikTok #12\n- Thread LinkedIn #8")
    
    with col2:
        st.write("### 👔 Review (Manajer)")
        st.metric("Needs Approval", "3")
        if st.button("Review Queue"):
            st.warning("Items awaiting manager approval:\n- Post IG #23 ⏳\n- Reels TikTok #12 ⏳")
    
    with col3:
        st.write("### ✅ Approved (Klien)")
        st.metric("Ready to Publish", "8")
        if st.button("View Approved"):
            st.success("Approved and ready:\n- Campaign A (5 posts)\n- Campaign B (3 posts)")

def render_role_management(client_name):
    """Role-Based Access Control"""
    st.subheader("👤 Role-Based Access Control (RBAC)")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.write("### User Roles")
        roles = {
            'Admin': '🔑 Full access',
            'Editor': '✏️ Create & edit content',
            'Manager': '👔 Review & approve',
            'Client': '👁️ View only'
        }
        
        for role, desc in roles.items():
            st.write(f"**{role}**: {desc}")
    
    with col2:
        st.write("### Team Members")
        
        team_data = [
            {'name': 'Ary HH', 'role': 'Admin', 'email': 'aryhharyanto@proton.me'},
            {'name': 'Editor 1', 'role': 'Editor', 'email': 'editor1@agency.com'},
            {'name': 'Manager 1', 'role': 'Manager', 'email': 'manager1@agency.com'},
            {'name': client_name, 'role': 'Client', 'email': 'client@company.com'},
        ]
        
        df_team = pd.DataFrame(team_data)
        st.dataframe(df_team, use_container_width=True)

def render_internal_notes():
    """Internal Notes & Tagging"""
    st.subheader("💬 Internal Notes & Tagging")
    
    if st.session_state.content_calendar:
        selected_post_idx = st.selectbox(
            "Pilih Post untuk Comment",
            range(len(st.session_state.content_calendar)),
            format_func=lambda x: f"{st.session_state.content_calendar[x]['platform']} - {st.session_state.content_calendar[x]['date']}"
        )
        
        selected_post = st.session_state.content_calendar[selected_post_idx]
        
        st.write(f"**Platform:** {selected_post['platform']}")
        st.write(f"**Date:** {selected_post['date']}")
        
        note_text = st.text_area("Note/Comment", placeholder="Tambahkan catatan atau feedback...")
        tag_member = st.multiselect("Tag Team Member", ["@ary", "@editor1", "@manager1"])
        
        if st.button("💬 Add Note", type="primary"):
            st.success(f"✅ Note added! {' '.join(tag_member)} will be notified.")
    else:
        st.warning("Belum ada konten.")

def render_client_portal(client_name):
    """Client Portal"""
    st.subheader("🔗 Client Portal & Shareable Calendar")
    
    st.write("### Generate Shareable Link")
    link_type = st.radio("Tipe Akses", ["View Only", "Comment Enabled"])
    
    if st.button("🔗 Generate Link", type="primary"):
        import hashlib
        import time
        unique_id = hashlib.md5(f"{client_name}{time.time()}".encode()).hexdigest()[:8]
        shareable_link = f"https://smm-optimizer.app/share/{unique_id}"
        
        st.success("✅ Link generated!")
        st.code(shareable_link, language=None)
