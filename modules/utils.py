"""
Utility functions untuk Social Media Manager Optimizer
"""

import streamlit as st
from datetime import datetime

# Terjemahan
translations = {
    'id': {
        'title': '📱 Social Media Manager Optimizer',
        'subtitle': 'Platform Manajemen Media Sosial Terpadu untuk Agency & Creator Indonesia',
        'vision': 'Visi Kami',
        'vision_text': 'Tools ini bertujuan memberikan SaaS lengkap untuk social media management di Indonesia, membantu agency/creator optimasi konten, kolaborasi, analytics untuk efisiensi dan growth.',
        'warning': '⚠️ Perhatian: Estimasi yang ditampilkan adalah perhitungan kasar berdasarkan formula standar industri. Ini bukan pengganti analisis data riil. Konsultasi dengan profesional social media direkomendasikan untuk keputusan strategis.',
        'main_menu': 'Menu Utama',
        'content_mgmt': '📅 Manajemen Konten & Penjadwalan',
        'collaboration': '🤝 Kolaborasi & Workflow',
        'analytics': '📊 Analisis & Pelaporan',
        'client_mgmt': '👥 Manajemen Klien',
        'ai_tools': '🤖 Fitur AI & Integrasi',
        'settings': '⚙️ Pengaturan',
    },
    'en': {
        'title': '📱 Social Media Manager Optimizer',
        'subtitle': 'Unified Social Media Management Platform for Indonesian Agencies & Creators',
        'vision': 'Our Vision',
        'vision_text': 'This tool aims to provide comprehensive SaaS for social media management in Indonesia, helping agencies/creators optimize content, collaboration, and analytics for efficiency and growth.',
        'warning': '⚠️ Notice: The displayed estimates are rough calculations based on industry standard formulas. This is not a substitute for real data analysis. Consultation with social media professionals is recommended for strategic decisions.',
        'main_menu': 'Main Menu',
        'content_mgmt': '📅 Content Management & Scheduling',
        'collaboration': '🤝 Collaboration & Workflow',
        'analytics': '📊 Analytics & Reporting',
        'client_mgmt': '👥 Client Management',
        'ai_tools': '🤖 AI Features & Integration',
        'settings': '⚙️ Settings',
    }
}

def load_custom_css():
    """Load custom CSS styling"""
    st.markdown("""
    <style>
        .main-header {
            font-size: 2.5rem;
            font-weight: bold;
            color: #1E88E5;
            text-align: center;
            margin-bottom: 1rem;
        }
        .sub-header {
            font-size: 1.2rem;
            color: #666;
            text-align: center;
            margin-bottom: 2rem;
        }
        .metric-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 1.5rem;
            border-radius: 10px;
            color: white;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        .warning-box {
            background-color: #FFF3CD;
            border-left: 5px solid #FFC107;
            padding: 1rem;
            margin: 1rem 0;
            border-radius: 5px;
        }
        .success-box {
            background-color: #D4EDDA;
            border-left: 5px solid #28A745;
            padding: 1rem;
            margin: 1rem 0;
            border-radius: 5px;
        }
        .footer {
            text-align: center;
            padding: 2rem;
            color: #666;
            font-size: 0.9rem;
            border-top: 1px solid #ddd;
            margin-top: 3rem;
        }
    </style>
    """, unsafe_allow_html=True)

def init_session_state():
    """Initialize session state variables"""
    if 'language' not in st.session_state:
        st.session_state.language = 'id'
    if 'content_calendar' not in st.session_state:
        st.session_state.content_calendar = []
    if 'clients' not in st.session_state:
        st.session_state.clients = []
    if 'analytics_data' not in st.session_state:
        st.session_state.analytics_data = {}

def get_translation(key):
    """Get translation for a key"""
    return translations[st.session_state.language].get(key, key)

def render_sidebar():
    """Render sidebar with language selector and navigation"""
    t = get_translation
    
    with st.sidebar:
        # Language selector
        lang = st.selectbox(
            "🌐 Language / Bahasa",
            options=['id', 'en'],
            format_func=lambda x: "🇮🇩 Indonesia" if x == 'id' else "🇬🇧 English",
            index=0 if st.session_state.language == 'id' else 1
        )
        if lang != st.session_state.language:
            st.session_state.language = lang
            st.rerun()
        
        st.divider()
        
        # Menu navigasi
        st.subheader(t('main_menu'))
        menu = st.radio(
            "Pilih Menu:",
            [
                t('content_mgmt'),
                t('collaboration'),
                t('analytics'),
                t('client_mgmt'),
                t('ai_tools'),
                t('settings')
            ],
            label_visibility="collapsed"
        )
        
        st.divider()
        
        # Parameter umum
        st.subheader("Parameter Umum" if st.session_state.language == 'id' else "General Parameters")
        
        agency_name = st.text_input(
            "Nama Agency/Creator" if st.session_state.language == 'id' else "Agency/Creator Name",
            value="My Agency"
        )
        
        client_name = st.text_input(
            "Nama Klien/Akun" if st.session_state.language == 'id' else "Client/Account Name",
            value="Client A"
        )
        
        platforms = st.multiselect(
            "Platform Media Sosial" if st.session_state.language == 'id' else "Social Media Platforms",
            options=['Instagram', 'TikTok', 'LinkedIn', 'Facebook', 'X (Twitter)', 'YouTube'],
            default=['Instagram', 'TikTok']
        )
        
        campaign_year = st.selectbox("Tahun Campaign" if st.session_state.language == 'id' else "Campaign Year", 
                                     range(2024, 2028), index=2)
        campaign_month = st.selectbox(
            "Bulan Campaign" if st.session_state.language == 'id' else "Campaign Month",
            range(1, 13),
            format_func=lambda x: datetime(2024, x, 1).strftime('%B'),
            index=0
        )
    
    return menu, agency_name, client_name, platforms, campaign_year, campaign_month

def render_footer():
    """Render footer"""
    st.divider()
    st.markdown("""
    <div class="footer">
        <p><strong>Created by Ary HH</strong></p>
        <p>📧 <a href="mailto:aryhharyanto@proton.me">aryhharyanto@proton.me</a></p>
        <p>Untuk optimizer social media management Indonesia</p>
        <p style="font-size: 0.8rem; color: #999; margin-top: 1rem;">
            © 2026 Social Media Manager Optimizer. All rights reserved.<br>
            Non-open-source proprietary software.
        </p>
    </div>
    """, unsafe_allow_html=True)

# Analytics calculation functions
def calculate_engagement_rate(likes, comments, shares, saves, reach):
    """Hitung engagement rate"""
    if reach == 0:
        return 0
    return ((likes + comments + shares + saves) / reach) * 100

def calculate_growth_rate(followers_start, followers_end):
    """Hitung growth rate"""
    if followers_start == 0:
        return 0
    return ((followers_end - followers_start) / followers_start) * 100

def calculate_roi(revenue, cost):
    """Hitung ROI campaign"""
    if cost == 0:
        return 0
    return ((revenue - cost) / cost) * 100

def generate_optimal_posting_time(platform):
    """Generate waktu posting optimal berdasarkan platform"""
    optimal_times = {
        'Instagram': ['09:00', '12:00', '19:00'],
        'TikTok': ['18:00', '21:00', '12:00'],
        'LinkedIn': ['08:00', '12:00', '17:00'],
        'Facebook': ['13:00', '15:00', '20:00'],
        'X (Twitter)': ['09:00', '12:00', '18:00'],
        'YouTube': ['14:00', '18:00', '20:00']
    }
    return optimal_times.get(platform, ['12:00', '15:00', '19:00'])

def generate_recommendations(platform, engagement_rate, growth_rate):
    """Generate actionable recommendations"""
    recommendations = []
    
    if engagement_rate < 2:
        recommendations.append(f"⚠️ Engagement rate rendah ({engagement_rate:.2f}%). Tingkatkan kualitas konten dan interaksi dengan audience.")
    
    if growth_rate < 5:
        recommendations.append(f"📈 Pertumbuhan follower lambat ({growth_rate:.2f}%). Pertimbangkan strategi konten viral dan kolaborasi influencer.")
    
    optimal_times = generate_optimal_posting_time(platform)
    recommendations.append(f"⏰ Jadwalkan posting {platform} pada jam {', '.join(optimal_times)} untuk tingkatkan engagement hingga 20%.")
    
    if platform == 'Instagram':
        recommendations.append("📸 Gunakan Instagram Reels dan Stories untuk reach organik lebih tinggi.")
        recommendations.append("#️⃣ Gunakan hashtag lokal Indonesia (misal #KulinerJakarta) untuk meningkatkan reach +15%.")
    elif platform == 'TikTok':
        recommendations.append("🎵 Manfaatkan trending sounds dan challenges untuk viral potential.")
        recommendations.append("⏱️ Buat video durasi 15-30 detik untuk retention rate optimal.")
    elif platform == 'LinkedIn':
        recommendations.append("💼 Post konten profesional dan thought leadership untuk B2B engagement.")
        recommendations.append("📊 Share data dan insights industri untuk meningkatkan credibility.")
    
    return recommendations

def create_pdf_report(data, filename="report.pdf"):
    """Generate white-label PDF report"""
    pdf = FPDF()
    pdf.add_page()
    
    # Header
    pdf.set_font("Arial", "B", 20)
    pdf.cell(0, 10, "Social Media Analytics Report", ln=True, align="C")
    pdf.ln(5)
    
    # Info
    pdf.set_font("Arial", "", 11)
    pdf.cell(0, 10, f"Agency: {data.get('agency', 'N/A')}", ln=True)
    pdf.cell(0, 10, f"Client: {data.get('client', 'N/A')}", ln=True)
    pdf.cell(0, 10, f"Period: {data.get('period', 'N/A')}", ln=True)
    pdf.ln(5)
    
    # Metrics
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Key Metrics", ln=True)
    pdf.set_font("Arial", "", 11)
    
    for key, value in data.get('metrics', {}).items():
        pdf.cell(0, 8, f"{key}: {value}", ln=True)
    
    return pdf.output(dest='S').encode('latin-1')
