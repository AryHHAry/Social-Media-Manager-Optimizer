# 📦 Panduan Instalasi - Social Media Manager Optimizer

## Prerequisites

Sebelum memulai, pastikan sistem Anda memiliki:

### Required Software
- **Python 3.8+** (Recommended: Python 3.10 atau 3.11)
- **pip** (Python package manager)
- **Git** (Optional, untuk clone repository)

### System Requirements
- **OS**: Windows 10/11, macOS 10.14+, atau Linux (Ubuntu 20.04+)
- **RAM**: Minimal 4GB (Recommended: 8GB+)
- **Disk Space**: Minimal 500MB free space
- **Browser**: Chrome, Firefox, Safari, atau Edge (latest version)

---

## 🚀 Installation Steps

### Method 1: Local Installation (Recommended)

#### Step 1: Download atau Clone Project

**Option A - Download ZIP**:
1. Download project sebagai ZIP file
2. Extract ke folder pilihan Anda
3. Buka terminal/command prompt di folder tersebut

**Option B - Git Clone** (jika menggunakan Git):
```bash
git clone <repository-url>
cd social-media-optimizer
```

#### Step 2: Create Virtual Environment (Recommended)

**Windows**:
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux**:
```bash
python3 -m venv venv
source venv/bin/activate
```

Anda akan melihat `(venv)` di awal command prompt, menandakan virtual environment aktif.

#### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Jika ada error**, coba:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Untuk sistem Linux**, tambahkan flag:
```bash
pip install --break-system-packages -r requirements.txt
```

#### Step 4: Verify Installation

```bash
python -c "import streamlit; print('✅ Streamlit OK'); import pandas; print('✅ Pandas OK'); import plotly; print('✅ Plotly OK')"
```

Jika semua muncul "OK", installation berhasil!

#### Step 5: Run Application

```bash
streamlit run app.py
```

Application akan otomatis membuka di browser pada `http://localhost:8501`

---

### Method 2: Docker Installation (Advanced)

#### Create Dockerfile

Buat file `Dockerfile`:

```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose Streamlit port
EXPOSE 8501

# Run application
CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0"]
```

#### Build dan Run

```bash
# Build image
docker build -t smm-optimizer .

# Run container
docker run -p 8501:8501 smm-optimizer
```

Access di `http://localhost:8501`

---

## 🔧 Troubleshooting

### Issue: "Module not found" Error

**Solution**:
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Issue: Streamlit tidak bisa dijalankan

**Solution**:
1. Pastikan virtual environment aktif
2. Check Python version: `python --version` (harus 3.8+)
3. Reinstall Streamlit: `pip install streamlit --upgrade`

### Issue: Port 8501 already in use

**Solution**:
```bash
# Gunakan port lain
streamlit run app.py --server.port 8502
```

### Issue: Permission denied (Linux/macOS)

**Solution**:
```bash
chmod +x app.py
sudo pip install -r requirements.txt
```

### Issue: SSL Certificate Error

**Solution**:
```bash
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

---

## ⚙️ Configuration

### Streamlit Configuration

File `.streamlit/config.toml` sudah include dengan settings optimal:

```toml
[theme]
primaryColor = "#1E88E5"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
font = "sans serif"

[server]
headless = true
port = 8501
enableCORS = false
enableXsrfProtection = true
```

Anda bisa customize sesuai kebutuhan.

### Custom Port

Edit `config.toml` atau run dengan:
```bash
streamlit run app.py --server.port 8080
```

### Custom Host

Untuk akses dari network lain:
```bash
streamlit run app.py --server.address 0.0.0.0
```

---

## 📱 Development Mode

Untuk development dengan auto-reload:

```bash
streamlit run app.py --server.runOnSave true
```

Setiap kali Anda save file, app akan auto-reload.

---

## 🧪 Testing

### Test Import Modules

```bash
python -c "from modules import *; print('✅ All modules OK')"
```

### Test Individual Modules

```bash
python -c "from modules import content_management; print('✅ Content Management OK')"
python -c "from modules import analytics; print('✅ Analytics OK')"
python -c "from modules import ai_tools; print('✅ AI Tools OK')"
```

---

## 📊 Database Setup (Future)

Untuk production use dengan database:

### PostgreSQL Setup

```bash
pip install psycopg2-binary

# Create database
createdb smm_optimizer

# Update app.py dengan database connection
```

### SQLite Setup (Lighter)

```bash
pip install sqlalchemy

# Database akan auto-created di first run
```

---

## 🚀 Production Deployment

### Streamlit Cloud (Recommended for Demo)

1. Push code ke GitHub (private repository)
2. Connect Streamlit Cloud account
3. Deploy dari repository
4. Set secrets untuk API keys

### Heroku Deployment

```bash
# Install Heroku CLI
heroku create smm-optimizer
git push heroku main

# Procfile content:
web: streamlit run app.py --server.port $PORT --server.address 0.0.0.0
```

### AWS EC2 Deployment

1. Launch EC2 instance (Ubuntu)
2. SSH ke instance
3. Install dependencies
4. Run dengan screen/tmux:
```bash
screen -S streamlit
streamlit run app.py --server.port 80 --server.address 0.0.0.0
```

### DigitalOcean Droplet

Similar dengan EC2, gunakan reverse proxy nginx:

```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
    }
}
```

---

## 🔐 Security Setup (Production)

### Environment Variables

Create `.env` file:
```env
SECRET_KEY=your-secret-key
API_KEY_META=your-meta-api-key
API_KEY_GROQ=your-groq-api-key
DATABASE_URL=postgresql://user:pass@host/db
```

Load dengan:
```python
from dotenv import load_dotenv
load_dotenv()
```

### SSL Certificate

Untuk HTTPS:
```bash
certbot --nginx -d your-domain.com
```

---

## 📝 First Run Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created dan activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Test imports successful
- [ ] Streamlit run berhasil
- [ ] Browser opens at localhost:8501
- [ ] All tabs accessible (Content, Analytics, etc)
- [ ] No console errors

---

## 🆘 Support

Jika mengalami masalah:

1. **Check error message** di terminal
2. **Check Streamlit logs** di console
3. **Verify Python version**: `python --version`
4. **Verify pip packages**: `pip list`
5. **Try reinstall**: Delete `venv` dan ulangi instalasi

**Contact**:
- Email: aryhharyanto@proton.me

---

## 🎓 Next Steps

Setelah instalasi berhasil:

1. **Explore Features**: Coba setiap menu dan fitur
2. **Upload Test Data**: Gunakan `example_bulk_upload.csv`
3. **Customize Settings**: Atur agency info dan branding
4. **Add Clients**: Setup client pertama Anda
5. **Create Content**: Schedule post pertama

Selamat menggunakan Social Media Manager Optimizer! 🎉

---

**Last Updated**: February 2026
**Version**: 1.0.0
