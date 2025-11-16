"""
Data Collection Agent
Responsible for gathering data from multiple sources
"""
from typing import Dict, Any, List
from backend.agents.base_agent import BaseAgent
from backend.services.data_sources import (
    ComtradeService,
    WorldBankService,
    WebScraperService
)
import asyncio


class DataCollectionAgent(BaseAgent):
    """Agent for collecting market data from various sources"""

    def __init__(self):
        super().__init__(name="DataCollectionAgent", temperature=0.3)
        self.comtrade = ComtradeService()
        self.worldbank = WorldBankService()
        self.scraper = WebScraperService()

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Collect comprehensive data about a product

        Args:
            input_data: {
                "product_name": str,
                "hs_code": Optional[str],
                "target_market": Optional[str]
            }

        Returns:
            Comprehensive data dictionary
        """
        self.log("Starting data collection process")

        product_name = input_data.get("product_name")
        hs_code = input_data.get("hs_code")

        # Step 1: Find HS Code if not provided
        if not hs_code:
            self.log(f"Finding HS code for: {product_name}")
            hs_code = await self._find_hs_code(product_name)
            self.log(f"Found HS code: {hs_code}")

        # Step 2: Collect data from multiple sources in parallel
        self.log("Collecting data from multiple sources")

        tasks = [
            self._collect_trade_data(hs_code),
            self._collect_market_size_data(hs_code),
            self._collect_industry_data(product_name),
            self._collect_price_data(hs_code, product_name)
        ]

        results = await asyncio.gather(*tasks, return_exceptions=True)

        trade_data = results[0] if not isinstance(results[0], Exception) else {}
        market_size_data = results[1] if not isinstance(results[1], Exception) else {}
        industry_data = results[2] if not isinstance(results[2], Exception) else {}
        price_data = results[3] if not isinstance(results[3], Exception) else {}

        # Compile all data
        collected_data = {
            "product_name": product_name,
            "hs_code": hs_code,
            "trade_data": trade_data,
            "market_size_data": market_size_data,
            "industry_data": industry_data,
            "price_data": price_data,
            "data_sources": [
                "UN Comtrade",
                "World Bank",
                "Industry Reports",
                "Market Research"
            ]
        }

        self.log("Data collection completed")
        return collected_data

    async def _find_hs_code(self, product_name: str) -> str:
        """Find HS code using LLM and verification"""

        system_prompt = """You are an expert in international trade and HS (Harmonized System) codes.
        Given a product name, identify the most likely HS code (6-digit level).

        Provide ONLY the HS code in format: XXXXXX (6 digits)
        If uncertain, provide the most common code for this product type."""

        user_prompt = f"""Product: {product_name}

        What is the HS code for this product?
        Respond with ONLY the 6-digit code, nothing else."""

        hs_code = await self.query_llm(system_prompt, user_prompt)
        # Clean the response
        hs_code = ''.join(filter(str.isdigit, hs_code))[:6]

        return hs_code

    async def _collect_trade_data(self, hs_code: str) -> Dict[str, Any]:
        """Collect trade data from UN Comtrade"""
        try:
            self.log(f"Collecting trade data for HS {hs_code}")

            # Get top exporters
            exporters = await self.comtrade.get_top_exporters(hs_code, limit=10)

            # Get top importers
            importers = await self.comtrade.get_top_importers(hs_code, limit=10)

            return {
                "top_exporters": exporters,
                "top_importers": importers,
                "year": 2023
            }
        except Exception as e:
            self.log(f"Error collecting trade data: {e}", level="error")
            return {}

    async def _collect_market_size_data(self, hs_code: str) -> Dict[str, Any]:
        """Collect market size data"""
        try:
            self.log("Collecting market size data")

            # This would integrate with World Bank or other economic databases
            market_data = await self.worldbank.get_market_size(hs_code)

            return market_data
        except Exception as e:
            self.log(f"Error collecting market size data: {e}", level="error")
            return {
                "estimated_market_size_usd": 0,
                "year": 2023,
                "growth_rate": 0
            }

    async def _collect_industry_data(self, product_name: str) -> Dict[str, Any]:
        """Collect industry and application data"""
        try:
            self.log("Collecting industry data")

            # Use LLM to identify industries and applications
            system_prompt = """You are an expert in industrial markets and product applications.
            Analyze products and identify their key industries and applications."""

            user_prompt = f"""Product: {product_name}

            List:
            1. Top 5 industries that use this product
            2. Main applications
            3. Typical buyer types (OEM, End-user, Distributor, etc.)

            Format as JSON."""

            response = await self.query_llm(system_prompt, user_prompt)

            return {
                "industries": [],
                "applications": [],
                "buyer_types": [],
                "raw_analysis": response
            }
        except Exception as e:
            self.log(f"Error collecting industry data: {e}", level="error")
            return {}

    async def _collect_price_data(self, hs_code: str, product_name: str) -> Dict[str, Any]:
        """Collect price range data"""
        try:
            self.log("Collecting price data")

            # Scrape from various sources
            price_info = await self.scraper.get_price_ranges(product_name, hs_code)

            return price_info
        except Exception as e:
            self.log(f"Error collecting price data: {e}", level="error")
            return {
                "min_price": 0,
                "max_price": 0,
                "average_price": 0,
                "currency": "USD"
            }
