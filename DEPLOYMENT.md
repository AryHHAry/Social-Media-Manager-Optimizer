# 🚀 Deployment Guide - Social Media Manager Optimizer

## Quick Start (Local Development)

### 1. Install Dependencies
```bash
pip install -r requirements.txt --break-system-packages
```

### 2. Run the Application
```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

---

## 📦 Project Structure

```
social-media-manager-optimizer/
├── app.py                          # Main application entry point
├── requirements.txt                # Python dependencies
├── modules/                        # Application modules
│   ├── __init__.py                # Module initialization
│   ├── utils.py                   # Utility functions & helpers
│   ├── content_management.py      # Content calendar & scheduling
│   ├── collaboration.py           # Workflow & team management
│   ├── analytics.py               # Analytics & reporting
│   ├── client_management.py       # Client & inbox management
│   ├── ai_tools.py                # AI features & integrations
│   └── settings_module.py         # Settings & preferences
├── README.md                       # Project overview
├── FEATURES.md                     # Complete feature documentation
├── INSTALL.md                      # Installation instructions
├── QUICKSTART.md                   # Quick start guide
├── CHANGELOG.md                    # Version history
├── LICENSE                         # MIT License
├── .gitignore                      # Git ignore file
└── example_bulk_upload.csv         # Sample CSV for bulk upload
```

---

## 🌐 Deployment Options

### Option 1: Streamlit Community Cloud (FREE)

1. **Push to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Social Media Manager Optimizer"
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**:
   - Visit https://share.streamlit.io/
   - Connect your GitHub account
   - Select your repository
   - Select `app.py` as the main file
   - Click "Deploy"

3. **Your app will be live at**: `https://<your-username>-<repo-name>.streamlit.app`

### Option 2: Heroku

1. **Create `Procfile`**:
   ```
   web: sh setup.sh && streamlit run app.py
   ```

2. **Create `setup.sh`**:
   ```bash
   mkdir -p ~/.streamlit/
   echo "[server]
   headless = true
   port = $PORT
   enableCORS = false
   " > ~/.streamlit/config.toml
   ```

3. **Deploy**:
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

### Option 3: Docker

1. **Create `Dockerfile`**:
   ```dockerfile
   FROM python:3.9-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   EXPOSE 8501
   CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
   ```

2. **Build and Run**:
   ```bash
   docker build -t smm-optimizer .
   docker run -p 8501:8501 smm-optimizer
   ```

### Option 4: AWS EC2

1. **Launch EC2 instance** (t2.micro for testing)
2. **SSH into instance**:
   ```bash
   ssh -i your-key.pem ubuntu@<ec2-ip>
   ```
3. **Install dependencies**:
   ```bash
   sudo apt update
   sudo apt install python3-pip -y
   git clone <your-repo>
   cd social-media-manager-optimizer
   pip3 install -r requirements.txt
   ```
4. **Run with nohup**:
   ```bash
   nohup streamlit run app.py --server.port=8501 &
   ```
5. **Access**: `http://<ec2-ip>:8501`

### Option 5: Google Cloud Run

1. **Create `Dockerfile`** (same as Docker option)
2. **Deploy**:
   ```bash
   gcloud run deploy smm-optimizer \
     --source . \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated
   ```

---

## 🔒 Security Considerations (For Production)

### 1. Environment Variables
Create `.env` file for sensitive data:
```env
GROQ_API_KEY=your_groq_api_key
GEMINI_API_KEY=your_gemini_api_key
SECRET_KEY=your_secret_key
```

Install `python-dotenv`:
```bash
pip install python-dotenv
```

Load in `app.py`:
```python
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('GROQ_API_KEY')
```

### 2. Authentication
For production, add authentication:
```bash
pip install streamlit-authenticator
```

### 3. HTTPS
Always use HTTPS in production:
- Streamlit Cloud: Automatic HTTPS
- Heroku: Automatic HTTPS
- AWS/GCP: Use Nginx + Let's Encrypt

---

## 📊 Database Integration (Optional)

For persistent data storage, integrate a database:

### SQLite (Simple)
```python
import sqlite3

conn = sqlite3.connect('data.db')
# Your queries here
```

### PostgreSQL (Production)
```bash
pip install psycopg2-binary sqlalchemy
```

```python
from sqlalchemy import create_engine

engine = create_engine('postgresql://user:password@localhost/dbname')
```

### MongoDB (NoSQL)
```bash
pip install pymongo
```

```python
from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client['smm_optimizer']
```

---

## 🔧 Configuration

### Custom Streamlit Config

Create `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#1E88E5"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
font = "sans serif"

[server]
maxUploadSize = 200
enableXsrfProtection = true
enableCORS = false
```

---

## 📈 Monitoring & Analytics

### Option 1: Streamlit Cloud Analytics
Built-in analytics dashboard available in Streamlit Cloud.

### Option 2: Google Analytics
Add to your app:
```python
import streamlit.components.v1 as components

components.html("""
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_TRACKING_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_TRACKING_ID');
</script>
""", height=0)
```

---

## 🐛 Troubleshooting

### Issue: `ModuleNotFoundError`
**Solution**: Install missing packages:
```bash
pip install -r requirements.txt --break-system-packages
```

### Issue: Port already in use
**Solution**: Change port:
```bash
streamlit run app.py --server.port=8502
```

### Issue: `PuLP` solver not found
**Solution**: Ensure PuLP is installed:
```bash
pip install pulp --break-system-packages
```

### Issue: Memory errors on free hosting
**Solution**: 
- Use Streamlit caching: `@st.cache_data`
- Optimize data loading
- Use pagination for large datasets

---

## 📞 Support

For issues or questions:
- **Email**: aryhharyanto@proton.me
- **GitHub Issues**: Create an issue in your repository
- **Documentation**: See FEATURES.md for complete feature list

---

## 🎯 Next Steps

1. **Test locally**: Run `streamlit run app.py`
2. **Customize branding**: Update colors, logos in `modules/utils.py`
3. **Add API keys**: Configure AI integrations in Settings
4. **Deploy**: Choose deployment option above
5. **Share**: Give your team access to the deployed URL

---

## 📝 License

MIT License - See LICENSE file for details

**Created by**: Ary HH (aryhharyanto@proton.me)
**Version**: 1.0.0
**Last Updated**: January 2026
