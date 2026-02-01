"""
AI Tools Module
Fitur AI & Integrasi
"""

import streamlit as st
import numpy as np
import time

def render(platforms):
    """Render AI tools page"""
    st.header("🤖 Fitur AI & Integrasi")
    
    tab1, tab2, tab3 = st.tabs([
        "✨ AI Content Generator",
        "🔌 Integrasi Pihak Ketiga",
        "📈 Optimization Engine"
    ])
    
    with tab1:
        render_ai_generator(platforms)
    
    with tab2:
        render_integrations()
    
    with tab3:
        render_optimization_engine(platforms)

def render_ai_generator(platforms):
    """AI Content Generator"""
    st.subheader("✨ AI Content Generator")
    
    ai_feature = st.selectbox(
        "Pilih Fitur AI",
        ["Caption Generator", "Content Ideas", "Auto Reply", "Hashtag Generator"]
    )
    
    if ai_feature == "Caption Generator":
        col1, col2 = st.columns([2, 1])
        
        with col1:
            caption_platform = st.selectbox("Platform Target", platforms if platforms else ['Instagram'])
            caption_topic = st.text_input("Topik/Tema", placeholder="misal: promo ramadan")
            caption_tone = st.selectbox("Tone", ["Professional", "Casual", "Friendly", "Humorous"])
            include_hashtags = st.checkbox("Include Hashtags", value=True)
        
        if st.button("✨ Generate Caption", type="primary"):
            with st.spinner("Generating..."):
                time.sleep(1)
                
                templates = {
                    'Professional': f"Di bulan yang penuh berkah ini, kami hadirkan {caption_topic} spesial untuk Anda.",
                    'Casual': f"Halo! Ada yang baru nih tentang {caption_topic}. Yuk cek!",
                    'Friendly': f"Hai Sobat! Kali ini kita bahas {caption_topic} yang bermanfaat! 😊",
                    'Humorous': f"Plot twist: {caption_topic} ternyata segampang ini! 😂"
                }
                
                generated = templates.get(caption_tone, f"Konten tentang {caption_topic}")
                
                if include_hashtags:
                    generated += f"\n\n#instagram #socialmedia #{caption_topic.replace(' ', '')}"
                
                st.success("✅ Caption generated!")
                st.text_area("", value=generated, height=200)
    
    elif ai_feature == "Content Ideas":
        num_ideas = st.slider("Jumlah Ide", 3, 10, 5)
        
        if st.button("💡 Generate Ideas", type="primary"):
            with st.spinner("Generating ideas..."):
                time.sleep(1)
                
                ideas = [
                    "Behind the scenes: Proses kreatif tim",
                    "Customer testimonial compilation",
                    "Tutorial: Step-by-step guide",
                    "Flash sale announcement",
                    "Industry trend analysis"
                ]
                
                for idx, idea in enumerate(ideas[:num_ideas], 1):
                    st.write(f"{idx}. {idea}")
    
    elif ai_feature == "Hashtag Generator":
        hashtag_topic = st.text_input("Topic", placeholder="fashion, food, travel")
        num_hashtags = st.slider("Number of Hashtags", 5, 30, 15)
        
        if st.button("#️⃣ Generate Hashtags", type="primary"):
            hashtags = [
                f"#{hashtag_topic}",
                f"#{hashtag_topic}indonesia",
                "#instagram",
                "#socialmedia",
                "#viral"
            ]
            
            st.text_area("Hashtags", value=" ".join(hashtags[:num_hashtags]), height=100)

def render_integrations():
    """Third-Party Integrations"""
    st.subheader("🔌 Integrasi Pihak Ketiga")
    
    integrations = [
        {'name': 'Canva', 'description': 'Design graphics', 'status': 'Available', 'icon': '🎨'},
        {'name': 'Google Drive', 'description': 'Cloud storage', 'status': 'Available', 'icon': '☁️'},
        {'name': 'Slack', 'description': 'Team communication', 'status': 'Available', 'icon': '💬'},
        {'name': 'Meta Business', 'description': 'IG & FB API', 'status': 'Coming Soon', 'icon': '📘'},
    ]
    
    for integration in integrations:
        col1, col2, col3 = st.columns([1, 3, 1])
        
        with col1:
            st.write(f"## {integration['icon']}")
        
        with col2:
            st.write(f"**{integration['name']}**")
            st.caption(integration['description'])
        
        with col3:
            if integration['status'] == 'Available':
                if st.button("Connect", key=f"connect_{integration['name']}", type="primary"):
                    st.success(f"✅ {integration['name']} connected!")
            else:
                st.button("Coming Soon", key=f"soon_{integration['name']}", disabled=True)
        
        st.divider()

def render_optimization_engine(platforms):
    """Optimization Engine"""
    st.subheader("📈 Optimization Engine")
    
    st.write("### 💰 Budget Allocation Optimizer")
    
    total_budget = st.number_input("Total Budget (Rp)", value=10000000, step=500000)
    target_platforms = st.multiselect(
        "Target Platforms",
        platforms if platforms else ['Instagram', 'TikTok'],
        default=platforms[:2] if platforms else ['Instagram']
    )
    
    if st.button("🎯 Optimize Budget", type="primary"):
        st.success("✅ Optimization complete!")
        
        # Simple equal allocation
        allocation = []
        equal_budget = total_budget / len(target_platforms) if target_platforms else 0
        
        for platform in target_platforms:
            allocation.append({
                'Platform': platform,
                'Allocated Budget': f"Rp {equal_budget:,.0f}",
                'Percentage': f"{100/len(target_platforms):.1f}%"
            })
        
        import pandas as pd
        df = pd.DataFrame(allocation)
        st.dataframe(df, use_container_width=True)
