"""
Strategic Filtering Agent
Performs profitability, barrier, and risk analysis
"""
from typing import Dict, Any
from backend.agents.base_agent import BaseAgent
from backend.models.schemas import (
    StrategicFiltering,
    ProfitabilityAnalysis,
    EntryBarriers,
    GovernmentIntervention,
    MarketConsolidation,
    BarrierLevel,
    RiskLevel,
    MarketStructure
)
import json


class FilteringAgent(BaseAgent):
    """Agent for strategic market filtering and risk assessment"""

    def __init__(self):
        super().__init__(name="FilteringAgent", temperature=0.4)

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Perform strategic filtering analysis

        Args:
            input_data: Product name and analysis data

        Returns:
            Strategic filtering results
        """
        self.log("Starting strategic filtering analysis")

        product_name = input_data.get("product_name")

        # Perform all strategic analyses
        profitability = await self._analyze_profitability(product_name, input_data)
        entry_barriers = await self._analyze_entry_barriers(product_name, input_data)
        gov_intervention = await self._analyze_government_intervention(product_name, input_data)
        market_consolidation = await self._analyze_market_consolidation(product_name, input_data)

        # Calculate overall attractiveness score
        attractiveness_score = self._calculate_attractiveness(
            profitability,
            entry_barriers,
            gov_intervention,
            market_consolidation
        )

        result = {
            "profitability": profitability,
            "entry_barriers": entry_barriers,
            "government_intervention": gov_intervention,
            "market_consolidation": market_consolidation,
            "overall_attractiveness_score": attractiveness_score
        }

        self.log(f"Strategic filtering completed. Attractiveness score: {attractiveness_score}/10")
        return result

    async def _analyze_profitability(
        self,
        product_name: str,
        data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze profitability metrics"""

        system_prompt = """You are a financial analyst specializing in industrial products.
        Analyze profitability metrics for market entry decisions."""

        user_prompt = f"""Product: {product_name}

        Analyze and estimate:
        1. Average profit margin percentage (EBIT/Revenue)
        2. EBITDA margin percentage
        3. COGS breakdown as percentages (materials, labor, overhead, other)
        4. Profitability rating: Low (<10%), Medium (10-20%), High (>20%)

        Format as JSON:
        {{
            "average_margin_percentage": XX.X,
            "ebitda_percentage": XX.X,
            "cogs_breakdown": {{
                "materials": XX,
                "labor": XX,
                "overhead": XX,
                "other": XX
            }},
            "profitability_rating": "Low|Medium|High"
        }}

        Base your estimates on industry standards for this product type."""

        response = await self.query_llm(system_prompt, user_prompt)

        try:
            return json.loads(response)
        except:
            return {
                "average_margin_percentage": 15.0,
                "ebitda_percentage": 18.0,
                "cogs_breakdown": {
                    "materials": 60,
                    "labor": 20,
                    "overhead": 15,
                    "other": 5
                },
                "profitability_rating": "Medium"
            }

    async def _analyze_entry_barriers(
        self,
        product_name: str,
        data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze market entry barriers"""

        system_prompt = """You are a market entry strategist.
        Evaluate barriers to entry for industrial markets."""

        user_prompt = f"""Product: {product_name}

        Analyze entry barriers:
        1. Capital requirements (Low: <$1M, Medium: $1-10M, High: >$10M)
        2. Technology barriers (complexity, patents, know-how)
        3. Regulatory requirements (certifications, standards, approvals)
        4. Distribution complexity (channels, relationships, infrastructure)
        5. Barrier score (1-10, where 10 is highest barrier)

        Format as JSON:
        {{
            "capital_requirements": "...",
            "technology_barriers": "...",
            "regulatory_requirements": ["...", "..."],
            "distribution_complexity": "...",
            "barrier_score": X
        }}"""

        response = await self.query_llm(system_prompt, user_prompt)

        try:
            result = json.loads(response)
            # Determine barrier level
            score = result.get("barrier_score", 5)
            if score <= 3:
                result["barrier_level"] = "low"
            elif score <= 6:
                result["barrier_level"] = "medium"
            else:
                result["barrier_level"] = "high"
            return result
        except:
            return {
                "capital_requirements": "Medium investment required",
                "technology_barriers": "Moderate technical knowledge needed",
                "regulatory_requirements": ["Quality standards", "Safety certifications"],
                "distribution_complexity": "Established distribution networks required",
                "barrier_score": 5,
                "barrier_level": "medium"
            }

    async def _analyze_government_intervention(
        self,
        product_name: str,
        data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze government and big player intervention"""

        system_prompt = """You are a geopolitical and regulatory analyst.
        Assess government intervention and market control in industrial sectors."""

        user_prompt = f"""Product: {product_name}

        Analyze:
        1. Government incentives (subsidies, tax breaks, export support)
        2. Government restrictions (quotas, licenses, export controls)
        3. Anti-dumping measures (active cases, countries affected)
        4. Strategic product status (national security, critical materials)
        5. Oligopoly status (dominated by few large players?)
        6. Supply chain control degree (vertical integration, monopolies)
        7. Overall risk score: Low, Medium, or High

        Format as JSON:
        {{
            "government_incentives": ["...", "..."],
            "government_restrictions": ["...", "..."],
            "anti_dumping_measures": ["...", "..."],
            "strategic_product_status": true/false,
            "oligopoly_status": true/false,
            "supply_chain_control": "...",
            "risk_score": "low|medium|high"
        }}"""

        response = await self.query_llm(system_prompt, user_prompt)

        try:
            return json.loads(response)
        except:
            return {
                "government_incentives": [],
                "government_restrictions": [],
                "anti_dumping_measures": [],
                "strategic_product_status": False,
                "oligopoly_status": False,
                "supply_chain_control": "Moderately concentrated",
                "risk_score": "medium"
            }

    async def _analyze_market_consolidation(
        self,
        product_name: str,
        data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze market consolidation and structure"""

        system_prompt = """You are a market structure analyst.
        Evaluate market consolidation and competitive dynamics."""

        user_prompt = f"""Product: {product_name}

        Estimate:
        1. Top 5 players' combined market share percentage
        2. HHI (Herfindahl-Hirschman Index) - rough estimate (0-10000)
           - HHI < 1500: Competitive
           - HHI 1500-2500: Moderately concentrated (Oligopoly)
           - HHI > 2500: Highly concentrated (Monopoly/Tight Oligopoly)
        3. Market structure classification
        4. Number of major players globally

        Format as JSON:
        {{
            "top5_market_share": XX.X,
            "hhi_index": XXXX,
            "market_structure": "competitive|oligopoly|monopoly",
            "number_of_major_players": XX
        }}"""

        response = await self.query_llm(system_prompt, user_prompt)

        try:
            return json.loads(response)
        except:
            return {
                "top5_market_share": 45.0,
                "hhi_index": 1200,
                "market_structure": "competitive",
                "number_of_major_players": 15
            }

    def _calculate_attractiveness(
        self,
        profitability: Dict,
        entry_barriers: Dict,
        gov_intervention: Dict,
        market_consolidation: Dict
    ) -> float:
        """Calculate overall market attractiveness score (0-10)"""

        score = 0.0

        # Profitability component (0-3 points)
        profit_margin = profitability.get("average_margin_percentage", 0)
        if profit_margin > 20:
            score += 3.0
        elif profit_margin > 10:
            score += 2.0
        elif profit_margin > 5:
            score += 1.0

        # Entry barriers component (0-2 points) - Lower is better
        barrier_score = entry_barriers.get("barrier_score", 5)
        if barrier_score <= 3:
            score += 2.0
        elif barrier_score <= 6:
            score += 1.0

        # Government intervention component (0-2 points) - Lower risk is better
        risk_level = gov_intervention.get("risk_score", "medium")
        if risk_level == "low":
            score += 2.0
        elif risk_level == "medium":
            score += 1.0

        # Market structure component (0-3 points) - More competitive is better
        market_structure = market_consolidation.get("market_structure", "competitive")
        if market_structure == "competitive":
            score += 3.0
        elif market_structure == "oligopoly":
            score += 1.5

        return round(score, 1)
