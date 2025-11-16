"""
Prediction Agent
Forecasts trends and market evolution
"""
from typing import Dict, Any, List
from backend.agents.base_agent import BaseAgent
import json


class PredictionAgent(BaseAgent):
    """Agent for market trend prediction and forecasting"""

    def __init__(self):
        super().__init__(name="PredictionAgent", temperature=0.6)

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate market predictions and trends

        Args:
            input_data: Product name and comprehensive analysis data

        Returns:
            Trend predictions and major players analysis
        """
        self.log("Starting prediction and trend analysis")

        product_name = input_data.get("product_name")

        # Generate predictions
        trend_predictions = await self._predict_trends(product_name, input_data)
        major_players = await self._identify_major_players(product_name, input_data)

        result = {
            "trend_predictions": trend_predictions,
            "major_players": major_players
        }

        self.log(f"Generated predictions for {len(trend_predictions)} years")
        return result

    async def _predict_trends(
        self,
        product_name: str,
        data: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Predict market trends for 2025-2030"""

        system_prompt = """You are a market forecasting expert specializing in industrial products.
        Predict market trends considering technology, geopolitics, sustainability, and economic factors."""

        # Extract context for prediction
        price_factors = data.get("price_factors", {})
        market_size = data.get("market_size_usd", 0)
        strategic_filtering = data.get("strategic_filtering", {})

        user_prompt = f"""Product: {product_name}
Current Market Size: ${market_size:,.0f}
Price Factors: {json.dumps(price_factors, indent=2)}

Predict trends for years 2025-2030:

For EACH year, provide:
1. Price trend: "Increasing" (and by what %), "Stable", or "Decreasing" (and by what %)
2. Demand change: "Growth", "Stable", or "Decline"
3. Confidence level: 0.0 to 1.0
4. Key factors driving this prediction (3-5 factors)

Consider:
- Technological changes (automation, new materials, digitalization)
- ESG and sustainability trends (carbon neutrality, circular economy)
- Geopolitical risks (US-China, Ukraine, Middle East, trade wars)
- Supply chain restructuring (nearshoring, diversification)
- Emerging producers (China, India, Turkey, Vietnam expansion)
- Raw material availability and costs
- Regulatory changes (carbon taxes, trade restrictions)

Format as JSON array:
[
    {{
        "year": 2025,
        "predicted_price_trend": "Increasing by X%",
        "predicted_demand_change": "Growth",
        "confidence_level": 0.X,
        "key_factors": ["...", "...", "..."]
    }},
    ...
]"""

        response = await self.query_llm(system_prompt, user_prompt)

        try:
            predictions = json.loads(response)
            return predictions
        except:
            # Fallback predictions
            return [
                {
                    "year": year,
                    "predicted_price_trend": "Stable",
                    "predicted_demand_change": "Stable",
                    "confidence_level": 0.5,
                    "key_factors": ["Market conditions uncertain"]
                }
                for year in range(2025, 2031)
            ]

    async def _identify_major_players(
        self,
        product_name: str,
        data: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Identify major market players"""

        system_prompt = """You are a competitive intelligence analyst.
        Identify the major companies operating in specific industrial markets."""

        top_producers = data.get("top_producers", [])
        market_size = data.get("market_size_usd", 0)

        # Build context from top producing countries
        country_context = ", ".join([p.get("country", "") for p in top_producers[:5]])

        user_prompt = f"""Product: {product_name}
Market Size: ${market_size:,.0f}
Top Producing Countries: {country_context}

Identify the TOP 10 major companies/players in this market globally.

For each company provide:
1. Company name
2. Country of headquarters
3. Estimated annual production capacity (with units)
4. Estimated market share percentage
5. Approximate annual revenue from this product (USD)
6. Rank (1-10)

Format as JSON array:
[
    {{
        "company_name": "...",
        "country": "...",
        "estimated_capacity": "X million tons/year",
        "market_share_percentage": X.X,
        "annual_revenue_usd": XXXXXX,
        "rank": 1
    }},
    ...
]

Include major multinational corporations and leading regional players.
Base estimates on publicly available information and industry knowledge."""

        response = await self.query_llm(system_prompt, user_prompt)

        try:
            players = json.loads(response)
            return players[:10]
        except:
            # Fallback - generate generic players based on top countries
            players = []
            for i, country_data in enumerate(top_producers[:10], 1):
                players.append({
                    "company_name": f"Major Producer {i} from {country_data.get('country', 'Unknown')}",
                    "country": country_data.get("country", "Unknown"),
                    "estimated_capacity": "Not available",
                    "market_share_percentage": country_data.get("market_share_percentage", 0),
                    "annual_revenue_usd": None,
                    "rank": i
                })
            return players
