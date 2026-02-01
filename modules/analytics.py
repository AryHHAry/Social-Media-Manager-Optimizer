"""
Analytics Module
Analisis & Pelaporan
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
from modules.utils import (
    calculate_engagement_rate,
    calculate_growth_rate,
    calculate_roi,
    generate_optimal_posting_time,
    generate_recommendations,
    create_pdf_report
)

def render(agency_name, client_name, platforms, campaign_year, campaign_month):
    """Render analytics page"""
    st.header("📊 Analisis & Pelaporan")
    
    tab1, tab2, tab3, tab4 = st.tabs([
        "📈 Comprehensive Analytics",
        "📄 White-Label Reports",
        "🔍 Competitor Benchmarking",
        "📹 Stories & Reels Analytics"
    ])
    
    with tab1:
        render_comprehensive_analytics(platforms)
    
    with tab2:
        render_white_label_reports(agency_name, client_name, campaign_year, campaign_month)
    
    with tab3:
        render_competitor_benchmarking(client_name)
    
    with tab4:
        render_stories_reels_analytics()

def render_comprehensive_analytics(platforms):
    """Comprehensive Analytics"""
    st.subheader("📈 Comprehensive Analytics Dashboard")
    
    with st.expander("⚙️ Input Data Analytics", expanded=False):
        col1, col2 = st.columns(2)
        
        with col1:
            total_reach = st.number_input("Total Reach", value=50000, step=1000)
            total_likes = st.number_input("Total Likes", value=3500, step=100)
            total_comments = st.number_input("Total Comments", value=450, step=10)
            total_shares = st.number_input("Total Shares", value=280, step=10)
            total_saves = st.number_input("Total Saves (IG)", value=320, step=10)
        
        with col2:
            followers_start = st.number_input("Followers (Awal)", value=10000, step=100)
            followers_end = st.number_input("Followers (Akhir)", value=12500, step=100)
            campaign_revenue = st.number_input("Revenue dari Campaign", value=50000000, step=1000000)
            campaign_cost = st.number_input("Total Biaya Campaign", value=15000000, step=500000)
    
    # Perhitungan metrics
    engagement_rate = calculate_engagement_rate(
        total_likes, total_comments, total_shares, total_saves, total_reach
    )
    growth_rate = calculate_growth_rate(followers_start, followers_end)
    roi = calculate_roi(campaign_revenue, campaign_cost)
    
    # Display metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Engagement Rate", f"{engagement_rate:.2f}%", f"±{engagement_rate*0.1:.2f}%")
    
    with col2:
        st.metric("Growth Rate", f"{growth_rate:.2f}%", f"±{growth_rate*0.1:.2f}%")
    
    with col3:
        st.metric("ROI Campaign", f"{roi:.2f}%", f"±{roi*0.1:.2f}%")
    
    with col4:
        avg_engagement = (total_likes + total_comments + total_shares) / max(len(st.session_state.content_calendar), 1)
        st.metric("Avg Engagement/Post", f"{avg_engagement:.0f}")
    
    st.divider()
    
    # Analytics per Platform
    if platforms:
        st.write("### 📊 Analytics Breakdown per Platform")
        
        platform_data = []
        for platform in platforms:
            platform_data.append({
                'Platform': platform,
                'Engagement Rate (%)': round(np.random.uniform(1.5, 4.5), 2),
                'Total Reach': np.random.randint(5000, 25000),
                'Growth Rate (%)': round(np.random.uniform(2, 15), 2),
                'Posts': np.random.randint(5, 20)
            })
        
        df_platforms = pd.DataFrame(platform_data)
        st.dataframe(df_platforms, use_container_width=True)
        
        # Visualizations
        fig = go.Figure(data=[
            go.Bar(name='Engagement Rate', x=df_platforms['Platform'], y=df_platforms['Engagement Rate (%)']),
            go.Bar(name='Growth Rate', x=df_platforms['Platform'], y=df_platforms['Growth Rate (%)'])
        ])
        fig.update_layout(title='Perbandingan Metrics per Platform', barmode='group')
        st.plotly_chart(fig, use_container_width=True)
        
        # Recommendations
        st.write("### 💡 Actionable Recommendations")
        for platform in platforms[:2]:
            recommendations = generate_recommendations(platform, engagement_rate, growth_rate)
            with st.expander(f"📱 Rekomendasi untuk {platform}"):
                for rec in recommendations:
                    st.write(f"• {rec}")

def render_white_label_reports(agency_name, client_name, campaign_year, campaign_month):
    """White-Label Reports"""
    st.subheader("📄 White-Label Reporting")
    
    col1, col2 = st.columns(2)
    
    with col1:
        report_title = st.text_input("Judul Report", value=f"Analytics Report - {client_name}")
        report_period = st.text_input("Periode", value=f"{datetime(campaign_year, campaign_month, 1).strftime('%B %Y')}")
    
    with col2:
        custom_logo = st.file_uploader("Upload Logo Agency", type=['png', 'jpg'])
        report_color = st.color_picker("Brand Color", "#1E88E5")
    
    if st.button("📥 Generate PDF Report", type="primary"):
        report_data = {
            'agency': agency_name,
            'client': client_name,
            'period': report_period,
            'metrics': {
                'Engagement Rate': "3.2%",
                'Growth Rate': "8.5%",
                'ROI': "150%",
                'Total Reach': "50,000"
            }
        }
        
        pdf_bytes = create_pdf_report(report_data)
        
        st.success("✅ Report berhasil digenerate!")
        st.download_button(
            label="📥 Download PDF Report",
            data=pdf_bytes,
            file_name=f"report_{client_name}_{datetime.now().strftime('%Y%m%d')}.pdf",
            mime="application/pdf"
        )

def render_competitor_benchmarking(client_name):
    """Competitor Benchmarking"""
    st.subheader("🔍 Competitor Benchmarking")
    
    col1, col2 = st.columns(2)
    
    with col1:
        your_engagement = st.number_input("Your Engagement Rate (%)", value=3.2, step=0.1)
        your_reach = st.number_input("Your Avg Reach", value=15000, step=1000)
    
    with col2:
        comp_engagement = st.number_input("Competitor Engagement Rate (%)", value=2.8, step=0.1)
        comp_reach = st.number_input("Competitor Avg Reach", value=12000, step=1000)
    
    if st.button("📊 Generate Comparison", type="primary"):
        comparison_data = [
            {'Name': f'{client_name} (You)', 'Engagement': your_engagement, 'Reach': your_reach},
            {'Name': 'Competitor', 'Engagement': comp_engagement, 'Reach': comp_reach}
        ]
        
        df_comparison = pd.DataFrame(comparison_data)
        st.dataframe(df_comparison, use_container_width=True)
        
        delta_eng = ((your_engagement - comp_engagement) / comp_engagement) * 100
        
        if delta_eng > 0:
            st.success(f"✅ Engagement Anda {delta_eng:.1f}% lebih tinggi dari kompetitor!")
        else:
            st.warning(f"⚠️ Engagement Anda {abs(delta_eng):.1f}% lebih rendah.")

def render_stories_reels_analytics():
    """Stories & Reels Analytics"""
    st.subheader("📹 Instagram Stories & Reels Analytics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("### Instagram Stories")
        stories_views = st.number_input("Total Story Views", value=8500, step=100)
        stories_exits = st.number_input("Story Exits", value=1200, step=50)
        
        completion_rate = ((stories_views - stories_exits) / stories_views) * 100 if stories_views > 0 else 0
        st.metric("Completion Rate", f"{completion_rate:.2f}%")
    
    with col2:
        st.write("### Instagram Reels")
        reels_views = st.number_input("Total Reels Views", value=45000, step=1000)
        reels_likes = st.number_input("Likes", value=3200, step=100)
        
        reels_engagement = (reels_likes / reels_views) * 100 if reels_views > 0 else 0
        st.metric("Engagement Rate", f"{reels_engagement:.2f}%")
