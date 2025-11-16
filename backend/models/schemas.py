"""
Pydantic Models for API Request/Response
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum


class RiskLevel(str, Enum):
    """Risk level enumeration"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class MarketStructure(str, Enum):
    """Market structure types"""
    COMPETITIVE = "competitive"
    OLIGOPOLY = "oligopoly"
    MONOPOLY = "monopoly"


class BarrierLevel(str, Enum):
    """Entry barrier levels"""
    LOW = "low"  # 1-3
    MEDIUM = "medium"  # 4-6
    HIGH = "high"  # 7-10


class ProductAnalysisRequest(BaseModel):
    """Request model for product analysis"""
    product_name: str = Field(..., description="Product name or description")
    hs_code: Optional[str] = Field(None, description="HS Code if known")
    target_market: Optional[str] = Field(None, description="Target market/country")
    customer_segment: Optional[str] = Field(None, description="Customer segment (OEM, End-user, Distributor)")
    budget_range: Optional[str] = Field(None, description="Budget range")
    quality_vs_price: Optional[str] = Field(None, description="Quality or price priority")


class HSCodeInfo(BaseModel):
    """HS Code information"""
    code: str
    description: str
    chapter: str
    heading: str


class UsageArea(BaseModel):
    """Product usage area"""
    industry: str
    application: str
    market_share_percentage: Optional[float] = None


class BuyerProfile(BaseModel):
    """Buyer profile information"""
    industry_type: str
    company_types: List[str]
    typical_order_size: Optional[str] = None


class SellerProfile(BaseModel):
    """Seller profile information"""
    seller_type: str  # Manufacturer, Trader, Distributor
    typical_capacity: Optional[str] = None
    geographic_concentration: List[str]


class CountryData(BaseModel):
    """Country-level data"""
    country: str
    country_code: str
    value_usd: float
    volume: Optional[float] = None
    market_share_percentage: Optional[float] = None
    rank: int


class PriceRange(BaseModel):
    """Price range information"""
    min_price: float
    max_price: float
    average_price: float
    currency: str = "USD"
    unit: str
    price_type: str  # FOB, CIF, EXW


class PriceFactors(BaseModel):
    """Factors affecting price"""
    raw_materials: List[str]
    energy_costs: Optional[str] = None
    logistics: Optional[str] = None
    regulations: List[str]
    geopolitical: List[str]


class ProfitabilityAnalysis(BaseModel):
    """Profitability analysis results"""
    average_margin_percentage: float
    ebitda_percentage: Optional[float] = None
    cogs_breakdown: Dict[str, float]
    profitability_rating: str  # Low, Medium, High


class EntryBarriers(BaseModel):
    """Market entry barriers analysis"""
    capital_requirements: str
    technology_barriers: str
    regulatory_requirements: List[str]
    distribution_complexity: str
    barrier_score: int = Field(..., ge=1, le=10)
    barrier_level: BarrierLevel


class GovernmentIntervention(BaseModel):
    """Government and big player intervention analysis"""
    government_incentives: List[str]
    government_restrictions: List[str]
    anti_dumping_measures: List[str]
    strategic_product_status: bool
    oligopoly_status: bool
    supply_chain_control: str
    risk_score: RiskLevel


class MarketConsolidation(BaseModel):
    """Market consolidation analysis"""
    top5_market_share: float
    hhi_index: Optional[float] = None
    market_structure: MarketStructure
    number_of_major_players: int


class StrategicFiltering(BaseModel):
    """Strategic filtering results"""
    profitability: ProfitabilityAnalysis
    entry_barriers: EntryBarriers
    government_intervention: GovernmentIntervention
    market_consolidation: MarketConsolidation
    overall_attractiveness_score: float = Field(..., ge=0, le=10)


class MajorPlayer(BaseModel):
    """Major market player information"""
    company_name: str
    country: str
    estimated_capacity: Optional[str] = None
    market_share_percentage: Optional[float] = None
    annual_revenue_usd: Optional[float] = None
    rank: int


class TrendPrediction(BaseModel):
    """Market trend prediction"""
    year: int
    predicted_price_trend: str  # Increasing, Stable, Decreasing
    predicted_demand_change: str  # Growth, Stable, Decline
    confidence_level: float = Field(..., ge=0, le=1)
    key_factors: List[str]


class ComprehensiveAnalysis(BaseModel):
    """Comprehensive product analysis result"""
    product_name: str
    hs_code_info: HSCodeInfo
    usage_areas: List[UsageArea]
    buyer_profiles: List[BuyerProfile]
    seller_profiles: List[SellerProfile]
    top_consumers: List[CountryData]
    top_producers: List[CountryData]
    price_ranges: List[PriceRange]
    price_factors: PriceFactors
    market_size_usd: float
    market_size_year: int
    strategic_filtering: StrategicFiltering
    major_players: List[MajorPlayer]
    trend_predictions: List[TrendPrediction]
    generated_at: datetime = Field(default_factory=datetime.utcnow)
    data_sources: List[str]


class TacticalQuestion(BaseModel):
    """Tactical question to ask user"""
    question: str
    question_type: str
    options: Optional[List[str]] = None
    required: bool = True


class AnalysisResponse(BaseModel):
    """Analysis response with tactical questions"""
    initial_analysis: ComprehensiveAnalysis
    tactical_questions: List[TacticalQuestion]
    requires_user_input: bool


class ReportRequest(BaseModel):
    """Report generation request"""
    analysis_id: str
    format: str = Field(..., pattern="^(pdf|excel)$")
    include_charts: bool = True
    language: str = Field(default="en", pattern="^(en|tr|cn)$")


class HealthCheck(BaseModel):
    """Health check response"""
    status: str
    version: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
