# 🚀 Quick Start Guide - Social Media Manager Optimizer

Panduan cepat untuk mulai menggunakan aplikasi dalam 5 menit!

---

## ⚡ Instalasi Cepat

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate (Windows)
venv\Scripts\activate

# 2. Activate (macOS/Linux)
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run app
streamlit run app.py
```

App akan terbuka di browser pada `http://localhost:8501`

---

## 🎯 First Steps

### 1. Setup Agency Info (2 menit)

1. Klik **⚙️ Pengaturan** di sidebar
2. Tab **🏢 Agency Settings**
3. Isi:
   - Agency Name
   - Contact Email
   - Upload Logo (optional)
   - Pilih Brand Color

### 2. Add Your First Client (1 menit)

1. Klik **👥 Manajemen Klien**
2. Tab **🎯 Multi-Client Dashboard**
3. Expand **➕ Add New Client**
4. Isi:
   - Nama Klien
   - Industri
5. Klik **Add Client**

### 3. Create Content Schedule (2 menit)

1. Klik **📅 Manajemen Konten & Penjadwalan**
2. Tab **📆 Unified Calendar**
3. Isi form:
   - Tanggal Posting
   - Waktu Posting
   - Platform (e.g., Instagram)
   - Tipe Konten (e.g., Feed Post)
   - Caption
   - Hashtags
4. Klik **➕ Tambah ke Calendar**

Selamat! Anda sudah schedule post pertama! 🎉

---

## 💡 Tips Pemula

### Tip #1: Gunakan Bulk Upload
Upload banyak konten sekaligus dengan CSV:
1. Download `example_bulk_upload.csv` as template
2. Edit dengan konten Anda
3. Upload di tab **📤 Bulk Upload**

### Tip #2: Leverage AI Generator
Generate caption otomatis:
1. Go to **🤖 Fitur AI & Integrasi**
2. Choose **Caption Generator**
3. Input topic dan tone
4. Get instant caption dengan hashtags!

### Tip #3: Track Analytics
Monitor performance:
1. Go to **📊 Analisis & Pelaporan**
2. Input data engagement Anda
3. See instant metrics dan recommendations

---

## 📖 Common Workflows

### Workflow 1: Weekly Content Planning

**Goal**: Plan konten seminggu ke depan

**Steps**:
1. Open **Content Calendar**
2. Create 7 posts untuk next week
3. Mix content types (Feed, Stories, Reels)
4. Assign different platforms
5. Review di calendar view

**Time**: 15-20 menit

---

### Workflow 2: Client Report Generation

**Goal**: Generate monthly report untuk client

**Steps**:
1. Go to **Analytics & Reporting**
2. Tab **White-Label Reports**
3. Input client name dan period
4. Upload client logo
5. Click **Generate PDF Report**
6. Download dan send ke client

**Time**: 5 menit

---

### Workflow 3: Social Listening

**Goal**: Monitor brand mentions

**Steps**:
1. Go to **Client Management**
2. Tab **Social Listening**
3. Input brand keywords
4. Click **Start Monitoring**
5. Review mentions dan sentiment

**Time**: 10 menit

---

## 🎨 Customization

### Change Language
- Sidebar > **Language** dropdown
- Pilih 🇮🇩 Indonesia atau 🇬🇧 English

### Change Theme
- Edit `.streamlit/config.toml`
- Ubah `primaryColor`, `backgroundColor`, etc.
- Restart app

### Set Default Parameters
- Sidebar > Set default Agency, Client, Platforms
- Values akan tersimpan di session

---

## 🔥 Pro Tips

### 1. Keyboard Shortcuts
- `Ctrl/Cmd + R`: Rerun app
- `Ctrl/Cmd + K`: Open command menu
- `Ctrl/Cmd + /`: Toggle sidebar

### 2. Save Time dengan Templates
- Create caption templates
- Save hashtag sets
- Reuse successful content formats

### 3. Optimize Posting Times
- Check analytics untuk best times
- Use recommendations dari app
- Test different times

### 4. Multi-Platform Strategy
- Use Multi-Platform Scheduling
- Customize per platform
- Track performance separately

### 5. Collaboration
- Setup roles untuk team members
- Use approval workflow
- Tag team dengan @mentions

---

## 📊 Understanding Metrics

### Engagement Rate
**What**: Interaksi audience dengan konten
**Formula**: (Likes + Comments + Shares) / Reach × 100%
**Good**: 2-5% untuk Instagram
**Action**: <2% → improve content quality

### Growth Rate  
**What**: Pertumbuhan followers
**Formula**: (New - Old) / Old × 100%
**Good**: 5-10% monthly
**Action**: <5% → improve content strategy

### ROI
**What**: Return on investment
**Formula**: (Revenue - Cost) / Cost × 100%
**Good**: >100% (profit)
**Action**: <0% → review budget allocation

---

## 🆘 Quick Troubleshooting

### App won't start
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Try different port
streamlit run app.py --server.port 8502
```

### Data disappeared
**Reason**: Session state resets on app restart
**Solution**: 
- Export data before closing
- Use CSV exports regularly
- In future: database integration

### Slow performance
**Solutions**:
- Clear browser cache
- Reduce number of scheduled posts
- Enable caching in settings

---

## 📱 Mobile Access

1. Run app dengan:
```bash
streamlit run app.py --server.address 0.0.0.0
```

2. Find your IP: 
```bash
ipconfig  # Windows
ifconfig  # macOS/Linux
```

3. Access dari phone:
`http://YOUR_IP:8501`

**Note**: Works on same WiFi network only

---

## 🎓 Learn More

- **README.md**: Comprehensive documentation
- **FEATURES.md**: Detailed feature descriptions
- **INSTALL.md**: Full installation guide
- **CHANGELOG.md**: Version history

---

## 🎯 Next Actions

**Beginner Path**:
1. ✅ Install app
2. ✅ Create first post
3. → Schedule week of content
4. → Generate first report
5. → Add team member

**Intermediate Path**:
1. → Setup multiple clients
2. → Use AI generator extensively
3. → Implement approval workflow
4. → Track competitor benchmarks
5. → Optimize budget allocation

**Advanced Path**:
1. → Integrate with APIs
2. → Setup automation
3. → Develop custom workflows
4. → Scale to 10+ clients
5. → Build dashboard templates

---

## 💬 Getting Help

**Questions?**
- Email: aryhharyanto@proton.me
- Check FEATURES.md untuk detail
- Review example CSV files

**Feature Requests?**
- Document di notes
- Email suggestions
- Describe use case

---

## ✅ Success Checklist

Your first week goals:

- [ ] App installed dan running
- [ ] Agency info setup
- [ ] 1+ client added
- [ ] 5+ posts scheduled
- [ ] First analytics viewed
- [ ] PDF report generated
- [ ] AI generator tested
- [ ] Bulk upload tried

Setelah selesai checklist, Anda siap maximize app! 🚀

---

**Remember**:
> "The best time to start was yesterday. The next best time is now!"

Happy social media managing! 📱✨

---

**Quick Start Guide** v1.0.0  
Created by Ary HH | Feb 2026
