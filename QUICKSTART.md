# FLYSHIP - Quick Start Guide

Get up and running with FLYSHIP in 5 minutes!

## Prerequisites Check

Before starting, ensure you have:
- [ ] Python 3.9 or higher (`python --version`)
- [ ] Node.js 18 or higher (`node --version`)
- [ ] Git (`git --version`)
- [ ] API key from OpenAI or Anthropic

## Quick Setup (Development Mode)

### Step 1: Clone and Configure

```bash
# Clone repository
git clone https://github.com/yourusername/flyship.git
cd flyship

# Copy environment file
cp .env.example .env
```

### Step 2: Add Your API Keys

Edit `.env` file and add your API key:

```env
# Choose ONE of these:
OPENAI_API_KEY=sk-...your-key-here...
# OR
ANTHROPIC_API_KEY=sk-ant-...your-key-here...

# Optional: Add data source API keys for better results
UN_COMTRADE_API_KEY=your-comtrade-key
```

### Step 3: Start Backend

```bash
# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate  # Windows

# Install dependencies
cd backend
pip install -r requirements.txt

# Start server
python -m uvicorn api.main:app --reload
```

✅ Backend running at http://localhost:8000

### Step 4: Start Frontend

Open a **new terminal**:

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

✅ Frontend running at http://localhost:3000

## First Analysis

1. Open your browser to http://localhost:3000
2. Enter a product name, for example:
   - "Lithium-ion batteries"
   - "Stainless steel sheets"
   - "Industrial robots"
3. Click **"Start Analysis"**
4. Wait 30-60 seconds for AI analysis
5. Review the comprehensive market intelligence!

## What You'll See

### Strategic Filters (Auto-analyzed)
- ✅ Overall attractiveness score
- 💰 Profitability rating
- 🔒 Market entry barriers
- ⚠️ Government intervention risks
- 📊 Market structure

### Market Intelligence
- 🌍 Top producer countries
- 📈 Top consumer countries
- 💵 Price ranges and factors
- 🏢 Major companies

### Future Predictions
- 📅 2025-2030 trend forecasts
- 🎯 Price and demand predictions
- ⚡ Key influencing factors

## Troubleshooting

### Backend Issues

**Port 8000 already in use:**
```bash
# Use different port
uvicorn api.main:app --reload --port 8001
```

**Missing API key error:**
- Check your `.env` file
- Ensure OPENAI_API_KEY or ANTHROPIC_API_KEY is set
- Restart the backend server

**Module not found error:**
```bash
# Ensure you're in the venv
which python  # Should show venv path

# Reinstall dependencies
pip install -r requirements.txt
```

### Frontend Issues

**Port 3000 already in use:**
```bash
# Vite will automatically suggest port 3001
# Or specify manually in vite.config.js
```

**API connection error:**
- Ensure backend is running on port 8000
- Check VITE_API_URL in `.env.local`
- Clear browser cache

**Module not found:**
```bash
# Delete node_modules and reinstall
rm -rf node_modules
npm install
```

## Database Setup (Optional)

For production or if you want to save analyses:

```bash
# Install PostgreSQL
# Create database
createdb flyship

# Update DATABASE_URL in .env
DATABASE_URL=postgresql://user:password@localhost/flyship

# Install Redis (for caching)
# Ubuntu/Debian:
sudo apt-get install redis-server
# Mac:
brew install redis
```

## Testing

### Backend Tests
```bash
cd backend
pytest tests/ -v
```

### Frontend Tests
```bash
cd frontend
npm run test
```

## API Keys - Where to Get Them

### OpenAI (Recommended)
1. Go to https://platform.openai.com/api-keys
2. Sign up / Log in
3. Create new API key
4. Copy to `.env` as OPENAI_API_KEY

### Anthropic (Alternative)
1. Go to https://console.anthropic.com/
2. Sign up / Log in
3. Generate API key
4. Copy to `.env` as ANTHROPIC_API_KEY

### UN Comtrade (Optional - Better Trade Data)
1. Go to https://comtradeapi.un.org/
2. Register for free account
3. Get API key from dashboard
4. Copy to `.env` as UN_COMTRADE_API_KEY

## Production Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for production setup with:
- Docker containers
- Nginx reverse proxy
- SSL certificates
- Database setup
- Environment configuration

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore the API at http://localhost:8000/docs
- Customize the UI colors in `frontend/tailwind.config.js`
- Add more data sources in `backend/services/data_sources.py`
- Configure alerts and notifications

## Support

- 📖 Documentation: [README.md](README.md)
- 🐛 Issues: https://github.com/yourusername/flyship/issues
- 💬 Discussions: https://github.com/yourusername/flyship/discussions
- 📧 Email: info@flyship.io

---

**Happy Analyzing! 🚀**
