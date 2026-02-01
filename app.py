"""
Social Media Manager Optimizer
Platform Manajemen Media Sosial Terpadu untuk Agency & Creator Indonesia

Created by: Ary HH (aryhharyanto@proton.me)
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from fpdf import FPDF
import io
from pulp import *

# Import modules
from modules import (
    content_management,
    collaboration,
    analytics,
    client_management,
    ai_tools,
    settings_module,
    utils
)

# Konfigurasi halaman
st.set_page_config(
    page_title="Social Media Manager Optimizer",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
utils.load_custom_css()

# Inisialisasi session state
utils.init_session_state()

# Get translations
t = utils.get_translation

# Header
st.markdown(f'<div class="main-header">{t("title")}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="sub-header">{t("subtitle")}</div>', unsafe_allow_html=True)

# Sidebar
menu, agency_name, client_name, platforms, campaign_year, campaign_month = utils.render_sidebar()

# Vision box
with st.expander(f"💡 {t('vision')}", expanded=True):
    st.info(t('vision_text'))

# Warning box
st.markdown(f'<div class="warning-box">{t("warning")}</div>', unsafe_allow_html=True)

# Route to appropriate module
if menu == t('content_mgmt'):
    content_management.render(agency_name, client_name, platforms, campaign_year, campaign_month)

elif menu == t('collaboration'):
    collaboration.render(client_name)

elif menu == t('analytics'):
    analytics.render(agency_name, client_name, platforms, campaign_year, campaign_month)

elif menu == t('client_mgmt'):
    client_management.render(platforms)

elif menu == t('ai_tools'):
    ai_tools.render(platforms)

elif menu == t('settings'):
    settings_module.render(agency_name)

# Footer
utils.render_footer()
