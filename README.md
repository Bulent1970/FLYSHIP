# FLYSHIP - B2B Market Intelligence Platform

![FLYSHIP Logo](docs/logo.png)

**Professional B2B Market Intelligence and Product Analysis Platform**

FLYSHIP is an AI-powered market intelligence platform designed for CEO-level strategic decision-making. It provides comprehensive analysis of any product or commodity, including market dynamics, profitability analysis, competitive landscape, and future trend predictions.

## 🌟 Key Features

### 1. **Product Analysis Engine**
- Automatic HS code detection
- Global usage areas and industrial applications
- Buyer and seller profile analysis
- Top consumer and producer countries
- Global price ranges (FOB, CIF, regional breakdown)
- Market size estimation

### 2. **Strategic Filtering System**
The platform automatically analyzes (before asking user questions):

- **Profitability Analysis**: Average margins, EBITDA levels, COGS breakdown
- **Market Entry Barriers**: Capital requirements, technology barriers, regulatory requirements (scored 1-10)
- **Government Intervention**: Incentives, restrictions, anti-dumping measures, strategic product status
- **Market Consolidation**: Top 5 market share, HHI index, market structure classification

### 3. **Intelligent Question System**
After strategic filtering, the platform asks targeted tactical questions:
- Geographic targeting
- Customer segment preferences
- Budget and volume requirements
- Quality vs. price priorities

### 4. **Major Players & Market Share Visualization**
- Top 10 producer companies
- Interactive pie charts and bar graphs
- Country-based export volumes
- Market share distribution

### 5. **Trend Prediction & Forecasting**
- 2025-2030 price trend predictions
- Demand growth/decline scenarios
- New market entrants analysis
- Technology impact assessment
- ESG and sustainability trends
- Geopolitical risk analysis

### 6. **Data Sources**
**Priority Sources:**
- UN Comtrade (official trade data)
- World Bank Data
- IMF databases
- National statistics offices
- ITC Trade Map
- OECD databases

**Sector-Specific Sources:**
- Industry association reports
- Academic publications
- Market research reports

## 🏗️ Architecture

### Backend (Python)
- **Framework**: FastAPI
- **AI/Agents**: LangChain with OpenAI/Anthropic
- **Agent-based Architecture**:
  - Data Collection Agent
  - Analysis Agent
  - Strategic Filtering Agent
  - Prediction Agent
  - Orchestrator Agent

### Frontend (React)
- **Framework**: React + Vite
- **Styling**: TailwindCSS (purple/indigo theme)
- **Charts**: Recharts
- **Animations**: Framer Motion

### Database
- PostgreSQL (primary data)
- Redis (caching)
- MongoDB (flexible storage)

## 📦 Installation

### Prerequisites
- Python 3.9+
- Node.js 18+
- PostgreSQL 14+
- Redis 7+
- Git

### Backend Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/flyship.git
cd flyship

# Create Python virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install backend dependencies
cd backend
pip install -r requirements.txt

# Create .env file
cp ../.env.example .env
# Edit .env and add your API keys:
# - OPENAI_API_KEY or ANTHROPIC_API_KEY
# - UN_COMTRADE_API_KEY (optional)
# - Database URLs

# Run database migrations (if applicable)
# alembic upgrade head

# Start the backend server
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

The backend API will be available at `http://localhost:8000`

### Frontend Setup

```bash
# In a new terminal, navigate to frontend
cd frontend

# Install dependencies
npm install

# Create environment file
echo "VITE_API_URL=http://localhost:8000" > .env.local

# Start development server
npm run dev
```

The frontend will be available at `http://localhost:3000`

## 🚀 Usage

### Basic Analysis Flow

1. **Enter Product Information**
   - Type product name (e.g., "ASTM A500 structural steel pipe")
   - Optionally provide HS code
   - Click "Start Analysis"

2. **View Strategic Filtering Results**
   - Overall market attractiveness score (0-10)
   - Profitability rating (Low/Medium/High)
   - Entry barriers (Low/Medium/High)
   - Government intervention risk
   - Market structure

3. **Review Market Intelligence**
   - Market size and growth
   - Top producers and consumers
   - Major companies and market shares
   - Price ranges and factors

4. **Examine Trend Predictions**
   - 2025-2030 forecasts
   - Price and demand trends
   - Key influencing factors
   - Confidence levels

5. **Answer Tactical Questions**
   - Specify target geography
   - Define customer segment
   - Set budget and priorities

6. **Download Reports**
   - PDF comprehensive report
   - Excel data export

### API Endpoints

```bash
# Health check
GET /health

# Analyze product
POST /api/v1/analyze
{
  "product_name": "Lithium-ion batteries",
  "hs_code": "850760"  // optional
}

# Refine analysis with user input
POST /api/v1/refine
{
  "analysis_id": "...",
  "user_answers": {...}
}

# Generate report
POST /api/v1/report
{
  "analysis_id": "...",
  "format": "pdf",  // or "excel"
  "language": "en"  // or "tr", "cn"
}

# Search HS code
GET /api/v1/search-hs-code?query=steel%20pipe
```

## 🎨 UI/UX Design

### Color Scheme
- **Primary**: Purple/Indigo tones (#6366F1, #8B5CF6, #A78BFA)
- **Background**: Dark theme (#0F172A, #1E293B)
- **Accent**: Modern gradients and glow effects

### Key Components
- Product search with autocomplete
- Strategic filter cards with color-coded warnings
- Interactive charts (pie, bar, line)
- Responsive dashboard layout
- Smooth animations and transitions

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest tests/
```

### Frontend Tests
```bash
cd frontend
npm run test
```

## 📊 Example Analysis Output

For product: **"ASTM A500 Structural Steel Pipe"**

**Strategic Filtering Results:**
- ✅ Profitability: Medium (12-15%)
- ⚠️ Entry Barriers: Medium (Score: 6/10)
- 🚨 Government Risk: HIGH (US Section 232 tariffs)
- 📊 Market Structure: Oligopoly

**Market Size:** $45.2B (2023)

**Top Producers:**
1. 🇨🇳 China - 35%
2. 🇺🇸 USA - 12%
3. 🇯🇵 Japan - 8%
4. 🇩🇪 Germany - 6%
5. 🇰🇷 South Korea - 5%

**2025 Prediction:**
- Price: Increasing by 3-5%
- Demand: Moderate growth
- Key factors: Infrastructure spending, green energy transition
- Confidence: 72%

## 🔐 Security & Privacy

- API key encryption
- Rate limiting on endpoints
- Data anonymization
- CORS protection
- Input sanitization

## 🌍 Multi-language Support

Currently supports:
- 🇬🇧 English (EN)
- 🇹🇷 Turkish (TR)
- 🇨🇳 Chinese (CN)

## 📈 Roadmap

### Phase 1 (Current)
- ✅ Core analysis engine
- ✅ Strategic filtering
- ✅ Basic visualizations
- ✅ Trend predictions

### Phase 2 (Q2 2024)
- 🔄 PDF/Excel report generation
- 🔄 Email alerts for price changes
- 🔄 Comparison mode (2-3 products)
- 🔄 Enhanced data sources integration

### Phase 3 (Q3 2024)
- ⏳ Scenario simulation ("What if China faces 25% tariff?")
- ⏳ Interactive chatbot
- ⏳ Mobile app
- ⏳ API for third-party integrations

### Phase 4 (Q4 2024)
- ⏳ Real-time market monitoring
- ⏳ Custom alert rules
- ⏳ Collaborative workspaces
- ⏳ Advanced ML predictions

## 🤝 Contributing

Contributions are welcome! Please read our [Contributing Guidelines](CONTRIBUTING.md).

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📧 Contact

- **Website**: https://flyship.io
- **Email**: info@flyship.io
- **Twitter**: @flyship_ai

## 🙏 Acknowledgments

- UN Comtrade for trade data
- World Bank for economic indicators
- OpenAI/Anthropic for AI capabilities
- The open-source community

---

**Built with ❤️ for strategic decision-makers worldwide**
