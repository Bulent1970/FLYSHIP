"""
Analysis Agent
Performs deep analysis on collected data
"""
from typing import Dict, Any
from backend.agents.base_agent import BaseAgent
from backend.models.schemas import (
    HSCodeInfo,
    UsageArea,
    BuyerProfile,
    SellerProfile,
    CountryData,
    PriceRange,
    PriceFactors
)
import json


class AnalysisAgent(BaseAgent):
    """Agent for analyzing market intelligence data"""

    def __init__(self):
        super().__init__(name="AnalysisAgent", temperature=0.5)

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze collected data to extract insights

        Args:
            input_data: Data from DataCollectionAgent

        Returns:
            Structured analysis results
        """
        self.log("Starting comprehensive analysis")

        product_name = input_data.get("product_name")
        hs_code = input_data.get("hs_code")
        collected_data = input_data

        # Perform various analyses
        hs_info = await self._analyze_hs_code(hs_code)
        usage_areas = await self._analyze_usage_areas(product_name, collected_data)
        buyer_profiles = await self._analyze_buyers(product_name, collected_data)
        seller_profiles = await self._analyze_sellers(product_name, collected_data)
        top_consumers = await self._analyze_top_consumers(collected_data)
        top_producers = await self._analyze_top_producers(collected_data)
        price_analysis = await self._analyze_prices(collected_data)
        price_factors = await self._analyze_price_factors(product_name, collected_data)
        market_size = await self._estimate_market_size(collected_data)

        analysis_result = {
            "hs_code_info": hs_info,
            "usage_areas": usage_areas,
            "buyer_profiles": buyer_profiles,
            "seller_profiles": seller_profiles,
            "top_consumers": top_consumers,
            "top_producers": top_producers,
            "price_ranges": price_analysis,
            "price_factors": price_factors,
            "market_size_usd": market_size,
            "market_size_year": 2023
        }

        self.log("Analysis completed")
        return analysis_result

    async def _analyze_hs_code(self, hs_code: str) -> Dict[str, Any]:
        """Analyze and describe HS code"""

        system_prompt = """You are an expert in HS codes and international trade classification.
        Provide detailed information about HS codes."""

        user_prompt = f"""HS Code: {hs_code}

        Provide:
        1. Full description of this HS code
        2. Chapter number and name
        3. Heading number and name

        Format as JSON:
        {{
            "code": "{hs_code}",
            "description": "...",
            "chapter": "XX - Chapter Name",
            "heading": "XXXX - Heading Name"
        }}"""

        response = await self.query_llm(system_prompt, user_prompt)

        try:
            return json.loads(response)
        except:
            return {
                "code": hs_code,
                "description": f"HS Code {hs_code}",
                "chapter": hs_code[:2],
                "heading": hs_code[:4]
            }

    async def _analyze_usage_areas(
        self,
        product_name: str,
        data: Dict[str, Any]
    ) -> list:
        """Analyze usage areas and applications"""

        system_prompt = """You are an industrial market analyst.
        Identify the main usage areas for products."""

        user_prompt = f"""Product: {product_name}

        List the top 5 usage areas with:
        - Industry name
        - Specific application
        - Estimated market share percentage

        Format as JSON array:
        [
            {{
                "industry": "...",
                "application": "...",
                "market_share_percentage": XX
            }}
        ]"""

        response = await self.query_llm(system_prompt, user_prompt)

        try:
            return json.loads(response)
        except:
            return []

    async def _analyze_buyers(
        self,
        product_name: str,
        data: Dict[str, Any]
    ) -> list:
        """Analyze buyer profiles"""

        system_prompt = """You are a B2B market analyst.
        Identify buyer profiles for industrial products."""

        user_prompt = f"""Product: {product_name}

        Identify buyer profiles:
        - Industry type
        - Company types (OEM, End-user, Distributor, etc.)
        - Typical order size range

        Format as JSON array:
        [
            {{
                "industry_type": "...",
                "company_types": ["...", "..."],
                "typical_order_size": "..."
            }}
        ]"""

        response = await self.query_llm(system_prompt, user_prompt)

        try:
            return json.loads(response)
        except:
            return []

    async def _analyze_sellers(
        self,
        product_name: str,
        data: Dict[str, Any]
    ) -> list:
        """Analyze seller profiles"""

        system_prompt = """You are a supply chain analyst.
        Identify seller profiles in global markets."""

        user_prompt = f"""Product: {product_name}

        Identify seller profiles:
        - Seller type (Manufacturer, Trader, Distributor)
        - Typical production capacity
        - Main geographic regions

        Format as JSON array:
        [
            {{
                "seller_type": "...",
                "typical_capacity": "...",
                "geographic_concentration": ["...", "..."]
            }}
        ]"""

        response = await self.query_llm(system_prompt, user_prompt)

        try:
            return json.loads(response)
        except:
            return []

    async def _analyze_top_consumers(self, data: Dict[str, Any]) -> list:
        """Extract and rank top consumer countries"""

        trade_data = data.get("trade_data", {})
        importers = trade_data.get("top_importers", [])

        top_consumers = []
        for i, importer in enumerate(importers[:10], 1):
            top_consumers.append({
                "country": importer.get("country", "Unknown"),
                "country_code": importer.get("country_code", "XX"),
                "value_usd": importer.get("value_usd", 0),
                "volume": importer.get("volume"),
                "market_share_percentage": importer.get("market_share"),
                "rank": i
            })

        return top_consumers

    async def _analyze_top_producers(self, data: Dict[str, Any]) -> list:
        """Extract and rank top producer countries"""

        trade_data = data.get("trade_data", {})
        exporters = trade_data.get("top_exporters", [])

        top_producers = []
        for i, exporter in enumerate(exporters[:10], 1):
            top_producers.append({
                "country": exporter.get("country", "Unknown"),
                "country_code": exporter.get("country_code", "XX"),
                "value_usd": exporter.get("value_usd", 0),
                "volume": exporter.get("volume"),
                "market_share_percentage": exporter.get("market_share"),
                "rank": i
            })

        return top_producers

    async def _analyze_prices(self, data: Dict[str, Any]) -> list:
        """Analyze price ranges"""

        price_data = data.get("price_data", {})

        return [{
            "min_price": price_data.get("min_price", 0),
            "max_price": price_data.get("max_price", 0),
            "average_price": price_data.get("average_price", 0),
            "currency": "USD",
            "unit": "per unit",
            "price_type": "FOB"
        }]

    async def _analyze_price_factors(
        self,
        product_name: str,
        data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze factors affecting price"""

        system_prompt = """You are a pricing analyst for industrial products.
        Identify key factors that affect product pricing."""

        user_prompt = f"""Product: {product_name}

        Identify:
        1. Key raw materials affecting cost
        2. Energy cost impact
        3. Logistics considerations
        4. Regulatory factors
        5. Geopolitical factors

        Format as JSON:
        {{
            "raw_materials": ["...", "..."],
            "energy_costs": "...",
            "logistics": "...",
            "regulations": ["...", "..."],
            "geopolitical": ["...", "..."]
        }}"""

        response = await self.query_llm(system_prompt, user_prompt)

        try:
            return json.loads(response)
        except:
            return {
                "raw_materials": [],
                "energy_costs": "Moderate impact",
                "logistics": "Standard shipping costs",
                "regulations": [],
                "geopolitical": []
            }

    async def _estimate_market_size(self, data: Dict[str, Any]) -> float:
        """Estimate global market size"""

        market_data = data.get("market_size_data", {})
        trade_data = data.get("trade_data", {})

        # Estimate from trade data if market data not available
        if market_data.get("estimated_market_size_usd"):
            return market_data["estimated_market_size_usd"]

        # Sum top exporters as rough estimate
        exporters = trade_data.get("top_exporters", [])
        total = sum(exp.get("value_usd", 0) for exp in exporters)

        # Multiply by factor to account for domestic production
        estimated_market = total * 1.5

        return estimated_market
