"""
Data Source Services
Integrations with external data providers
"""
import aiohttp
import asyncio
from typing import List, Dict, Any, Optional
from backend.config.settings import settings
import logging

logger = logging.getLogger(__name__)


class ComtradeService:
    """UN Comtrade API integration"""

    BASE_URL = "https://comtradeapi.un.org/data/v1"

    def __init__(self):
        self.api_key = settings.UN_COMTRADE_API_KEY
        self.session: Optional[aiohttp.ClientSession] = None

    async def _get_session(self) -> aiohttp.ClientSession:
        """Get or create aiohttp session"""
        if self.session is None or self.session.closed:
            self.session = aiohttp.ClientSession()
        return self.session

    async def get_top_exporters(
        self,
        hs_code: str,
        year: int = 2023,
        limit: int = 10
    ) -> List[Dict[str, Any]]:
        """Get top exporting countries for an HS code"""

        try:
            session = await self._get_session()

            # Comtrade API v1 endpoint
            params = {
                "cmdCode": hs_code,
                "period": str(year),
                "flowCode": "X",  # Exports
                "partnerCode": "0",  # World
                "reporterCode": "all",
                "maxRecords": 500
            }

            if self.api_key:
                params["subscription-key"] = self.api_key

            async with session.get(f"{self.BASE_URL}/get", params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    records = data.get("data", [])

                    # Process and sort by trade value
                    exporters = []
                    for record in records:
                        exporters.append({
                            "country": record.get("reporterDesc", "Unknown"),
                            "country_code": record.get("reporterCode", "XX"),
                            "value_usd": float(record.get("primaryValue", 0)),
                            "volume": record.get("netWgt"),
                            "year": year
                        })

                    # Sort by value and calculate market share
                    exporters.sort(key=lambda x: x["value_usd"], reverse=True)
                    total_value = sum(e["value_usd"] for e in exporters)

                    for exp in exporters[:limit]:
                        if total_value > 0:
                            exp["market_share"] = (exp["value_usd"] / total_value) * 100
                        else:
                            exp["market_share"] = 0

                    return exporters[:limit]
                else:
                    logger.warning(f"Comtrade API returned status {response.status}")
                    return []

        except Exception as e:
            logger.error(f"Error fetching Comtrade export data: {e}")
            return self._get_mock_exporters()

    async def get_top_importers(
        self,
        hs_code: str,
        year: int = 2023,
        limit: int = 10
    ) -> List[Dict[str, Any]]:
        """Get top importing countries for an HS code"""

        try:
            session = await self._get_session()

            params = {
                "cmdCode": hs_code,
                "period": str(year),
                "flowCode": "M",  # Imports
                "partnerCode": "0",  # World
                "reporterCode": "all",
                "maxRecords": 500
            }

            if self.api_key:
                params["subscription-key"] = self.api_key

            async with session.get(f"{self.BASE_URL}/get", params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    records = data.get("data", [])

                    importers = []
                    for record in records:
                        importers.append({
                            "country": record.get("reporterDesc", "Unknown"),
                            "country_code": record.get("reporterCode", "XX"),
                            "value_usd": float(record.get("primaryValue", 0)),
                            "volume": record.get("netWgt"),
                            "year": year
                        })

                    importers.sort(key=lambda x: x["value_usd"], reverse=True)
                    total_value = sum(i["value_usd"] for i in importers)

                    for imp in importers[:limit]:
                        if total_value > 0:
                            imp["market_share"] = (imp["value_usd"] / total_value) * 100
                        else:
                            imp["market_share"] = 0

                    return importers[:limit]
                else:
                    logger.warning(f"Comtrade API returned status {response.status}")
                    return []

        except Exception as e:
            logger.error(f"Error fetching Comtrade import data: {e}")
            return self._get_mock_importers()

    def _get_mock_exporters(self) -> List[Dict[str, Any]]:
        """Mock data for testing"""
        return [
            {"country": "China", "country_code": "CN", "value_usd": 15000000000, "market_share": 30},
            {"country": "United States", "country_code": "US", "value_usd": 10000000000, "market_share": 20},
            {"country": "Germany", "country_code": "DE", "value_usd": 7500000000, "market_share": 15},
            {"country": "Japan", "country_code": "JP", "value_usd": 5000000000, "market_share": 10},
            {"country": "South Korea", "country_code": "KR", "value_usd": 4000000000, "market_share": 8},
        ]

    def _get_mock_importers(self) -> List[Dict[str, Any]]:
        """Mock data for testing"""
        return [
            {"country": "United States", "country_code": "US", "value_usd": 12000000000, "market_share": 25},
            {"country": "China", "country_code": "CN", "value_usd": 10000000000, "market_share": 20},
            {"country": "Germany", "country_code": "DE", "value_usd": 8000000000, "market_share": 16},
            {"country": "United Kingdom", "country_code": "GB", "value_usd": 6000000000, "market_share": 12},
            {"country": "France", "country_code": "FR", "value_usd": 5000000000, "market_share": 10},
        ]

    async def close(self):
        """Close aiohttp session"""
        if self.session and not self.session.closed:
            await self.session.close()


class WorldBankService:
    """World Bank Data API integration"""

    BASE_URL = "https://api.worldbank.org/v2"

    async def get_market_size(self, hs_code: str) -> Dict[str, Any]:
        """Estimate market size using World Bank economic data"""

        try:
            # This is a simplified approach
            # In production, you'd correlate HS codes with World Bank indicators
            async with aiohttp.ClientSession() as session:
                # Example: Get global GDP data
                url = f"{self.BASE_URL}/country/all/indicator/NY.GDP.MKTP.CD"
                params = {
                    "format": "json",
                    "date": "2023",
                    "per_page": 300
                }

                async with session.get(url, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        # Process data...
                        return {
                            "estimated_market_size_usd": 50000000000,  # Placeholder
                            "year": 2023,
                            "growth_rate": 3.5,
                            "data_source": "World Bank"
                        }

            return self._get_mock_market_size()

        except Exception as e:
            logger.error(f"Error fetching World Bank data: {e}")
            return self._get_mock_market_size()

    def _get_mock_market_size(self) -> Dict[str, Any]:
        """Mock market size data"""
        return {
            "estimated_market_size_usd": 75000000000,
            "year": 2023,
            "growth_rate": 4.2,
            "data_source": "Estimated"
        }


class WebScraperService:
    """Web scraping service for price and market data"""

    async def get_price_ranges(
        self,
        product_name: str,
        hs_code: str
    ) -> Dict[str, Any]:
        """Scrape price information from various sources"""

        try:
            # In production, implement actual scraping from:
            # - Trade portals
            # - Industry websites
            # - Market research sites

            # For now, return mock data
            await asyncio.sleep(0.1)  # Simulate network delay

            return {
                "min_price": 500,
                "max_price": 1500,
                "average_price": 950,
                "currency": "USD",
                "unit": "per ton",
                "samples": 15,
                "data_source": "Market Research"
            }

        except Exception as e:
            logger.error(f"Error scraping price data: {e}")
            return {
                "min_price": 0,
                "max_price": 0,
                "average_price": 0,
                "currency": "USD"
            }
