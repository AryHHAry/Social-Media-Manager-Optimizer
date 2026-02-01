"""
Content Management Module
Manajemen Konten & Penjadwalan
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.express as px

def render(agency_name, client_name, platforms, campaign_year, campaign_month):
    """Render content management page"""
    st.header("📅 Manajemen Konten & Penjadwalan")
    
    tab1, tab2, tab3, tab4 = st.tabs([
        "📆 Unified Calendar",
        "⏰ Multi-Platform Scheduling",
        "✍️ Post Customization",
        "📤 Bulk Upload"
    ])
    
    with tab1:
        render_unified_calendar(campaign_year, campaign_month, platforms)
    
    with tab2:
        render_multi_platform_scheduling(platforms)
    
    with tab3:
        render_post_customization(platforms)
    
    with tab4:
        render_bulk_upload(platforms)

def render_unified_calendar(campaign_year, campaign_month, platforms):
    """Unified Content Calendar"""
    st.subheader("Unified Content Calendar")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.write("### Tambah Konten Baru")
        post_date = st.date_input(
            "Tanggal Posting",
            value=datetime(campaign_year, campaign_month, 1)
        )
        post_time = st.time_input("Waktu Posting", value=datetime.strptime("12:00", "%H:%M").time())
        post_platform = st.selectbox("Platform", platforms if platforms else ['Instagram'])
        post_type = st.selectbox("Tipe Konten", ["Feed Post", "Stories", "Reels/Video", "Carousel"])
        post_caption = st.text_area("Caption Draft", placeholder="Tulis caption di sini...")
        post_hashtags = st.text_input("Hashtags", placeholder="#contoh #hashtag")
        
        if st.button("➕ Tambah ke Calendar", type="primary"):
            new_post = {
                'date': post_date,
                'time': post_time,
                'platform': post_platform,
                'type': post_type,
                'caption': post_caption,
                'hashtags': post_hashtags,
                'status': 'Draft',
                'created_at': datetime.now()
            }
            st.session_state.content_calendar.append(new_post)
            st.success("✅ Konten berhasil ditambahkan ke calendar!")
    
    with col2:
        st.write("### Quick Stats")
        st.metric("Total Scheduled Posts", len(st.session_state.content_calendar))
        if st.session_state.content_calendar:
            platform_counts = pd.DataFrame(st.session_state.content_calendar)['platform'].value_counts()
            st.write("**Posts per Platform:**")
            for platform, count in platform_counts.items():
                st.write(f"• {platform}: {count}")
    
    st.divider()
    
    # Tampilkan calendar
    if st.session_state.content_calendar:
        st.write("### 📅 Content Calendar")
        df_calendar = pd.DataFrame(st.session_state.content_calendar)
        df_calendar['datetime'] = pd.to_datetime(df_calendar['date'].astype(str) + ' ' + df_calendar['time'].astype(str))
        df_calendar = df_calendar.sort_values('datetime')
        
        st.dataframe(
            df_calendar[['datetime', 'platform', 'type', 'caption', 'status']],
            use_container_width=True
        )
        
        # Visualisasi calendar
        fig = px.timeline(
            df_calendar,
            x_start='datetime',
            x_end='datetime',
            y='platform',
            color='type',
            title="Content Timeline"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Belum ada konten terjadwal. Tambahkan konten baru untuk memulai.")

def render_multi_platform_scheduling(platforms):
    """Multi-Platform Scheduling"""
    st.subheader("⏰ Multi-Platform Scheduling")
    st.write("Jadwalkan konten untuk beberapa platform sekaligus")
    
    col1, col2 = st.columns(2)
    
    with col1:
        multi_platforms = st.multiselect(
            "Pilih Platform untuk Posting Simultan",
            platforms if platforms else ['Instagram', 'TikTok'],
            default=[]
        )
        
        schedule_date = st.date_input("Tanggal Auto-Publish")
        schedule_time = st.time_input("Waktu Auto-Publish")
        
    with col2:
        content_file = st.file_uploader(
            "Upload Konten (Gambar/Video)",
            type=['jpg', 'jpeg', 'png', 'mp4', 'mov'],
            accept_multiple_files=True
        )
        
        auto_caption = st.text_area("Caption Universal", placeholder="Caption yang sama untuk semua platform...")
    
    if st.button("🚀 Schedule Multi-Platform Post", type="primary"):
        if multi_platforms and content_file:
            for platform in multi_platforms:
                scheduled_post = {
                    'date': schedule_date,
                    'time': schedule_time,
                    'platform': platform,
                    'type': 'Multi-Platform Post',
                    'caption': auto_caption,
                    'files': len(content_file),
                    'status': 'Scheduled',
                    'created_at': datetime.now()
                }
                st.session_state.content_calendar.append(scheduled_post)
            
            st.success(f"✅ Konten berhasil dijadwalkan untuk {len(multi_platforms)} platform!")
            st.info("💡 Konten akan otomatis dipublish pada waktu yang ditentukan (simulasi)")
        else:
            st.error("❌ Pilih minimal 1 platform dan upload konten")

def render_post_customization(platforms):
    """Post Customization per Platform"""
    st.subheader("✍️ Post Customization per Platform")
    st.write("Sesuaikan format dan caption untuk setiap platform")
    
    if platforms:
        selected_platform = st.selectbox("Pilih Platform untuk Customize", platforms)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write(f"### Pengaturan untuk {selected_platform}")
            
            custom_caption = st.text_area(
                "Caption Khusus",
                placeholder=f"Caption yang dioptimasi untuk {selected_platform}..."
            )
            
            if selected_platform in ['Instagram', 'TikTok']:
                custom_hashtags = st.text_input(
                    "Hashtags",
                    placeholder="#trending #viral"
                )
                max_hashtags = st.slider("Jumlah Hashtags", 5, 30, 15)
            
            if selected_platform == 'Instagram':
                first_comment = st.text_area("First Comment (opsional)", placeholder="Hashtags atau info tambahan...")
                location_tag = st.text_input("Location Tag", placeholder="Jakarta, Indonesia")
            
            if selected_platform in ['TikTok', 'YouTube']:
                video_duration = st.slider("Durasi Video Optimal (detik)", 15, 180, 30)
                st.info(f"💡 Rekomendasi: Video {video_duration} detik optimal untuk {selected_platform}")
        
        with col2:
            st.write("### Preview")
            st.text_area(
                "Preview Caption",
                value=custom_caption if custom_caption else f"Preview caption untuk {selected_platform}...",
                height=200,
                disabled=True
            )
            
            # Platform-specific tips
            tips = {
                'Instagram': "✨ Gunakan emoji, baris pertama menarik, max 2200 karakter",
                'TikTok': "🎵 Gunakan trending sounds, caption singkat, fokus pada hook pertama 3 detik",
                'LinkedIn': "💼 Profesional, insight-driven, ajak diskusi",
                'Facebook': "👥 Conversational, tanya pertanyaan, dorong sharing",
                'X (Twitter)': "🐦 Ringkas, max 280 karakter, gunakan thread untuk konten panjang",
                'YouTube': "📺 Judul clickable, deskripsi lengkap dengan timestamps"
            }
            
            st.info(tips.get(selected_platform, "Optimasi konten sesuai platform"))

def render_bulk_upload(platforms):
    """Bulk Scheduling & Upload"""
    st.subheader("📤 Bulk Scheduling & Upload")
    st.write("Upload banyak konten sekaligus via CSV atau batch files")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("### Upload via CSV")
        st.write("Format CSV: date, time, platform, type, caption, hashtags")
        
        csv_file = st.file_uploader("Upload CSV Schedule", type=['csv'])
        
        if csv_file:
            try:
                df_bulk = pd.read_csv(csv_file)
                st.write("Preview Data:")
                st.dataframe(df_bulk.head())
                
                if st.button("📥 Import ke Calendar", type="primary"):
                    for _, row in df_bulk.iterrows():
                        bulk_post = {
                            'date': pd.to_datetime(row['date']).date(),
                            'time': pd.to_datetime(row['time']).time(),
                            'platform': row['platform'],
                            'type': row.get('type', 'Bulk Post'),
                            'caption': row.get('caption', ''),
                            'hashtags': row.get('hashtags', ''),
                            'status': 'Scheduled',
                            'created_at': datetime.now()
                        }
                        st.session_state.content_calendar.append(bulk_post)
                    
                    st.success(f"✅ {len(df_bulk)} posts berhasil diimport!")
            except Exception as e:
                st.error(f"❌ Error membaca CSV: {str(e)}")
    
    with col2:
        st.write("### Batch Upload Media")
        st.write("Upload banyak file gambar/video sekaligus")
        
        batch_files = st.file_uploader(
            "Upload Multiple Files",
            type=['jpg', 'jpeg', 'png', 'mp4'],
            accept_multiple_files=True
        )
        
        if batch_files:
            st.write(f"📁 {len(batch_files)} files uploaded")
            
            batch_platform = st.selectbox("Platform Target", platforms if platforms else ['Instagram'])
            batch_date_start = st.date_input("Mulai dari Tanggal")
            posting_interval = st.selectbox("Interval Posting", ["Setiap Hari", "Setiap 2 Hari", "Setiap 3 Hari"])
            
            if st.button("🚀 Schedule Batch Posts", type="primary"):
                interval_days = {'Setiap Hari': 1, 'Setiap 2 Hari': 2, 'Setiap 3 Hari': 3}
                days = interval_days[posting_interval]
                
                for idx, file in enumerate(batch_files):
                    post_date = batch_date_start + timedelta(days=idx * days)
                    batch_post = {
                        'date': post_date,
                        'time': datetime.strptime("12:00", "%H:%M").time(),
                        'platform': batch_platform,
                        'type': 'Batch Upload',
                        'caption': f"Post #{idx+1} from batch upload",
                        'file_name': file.name,
                        'status': 'Scheduled',
                        'created_at': datetime.now()
                    }
                    st.session_state.content_calendar.append(batch_post)
                
                st.success(f"✅ {len(batch_files)} posts dijadwalkan dengan interval {posting_interval}!")
