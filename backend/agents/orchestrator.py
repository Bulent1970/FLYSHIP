"""
Orchestrator Agent
Coordinates all agents and manages the analysis workflow
"""
from typing import Dict, Any, List
from backend.agents.data_collection_agent import DataCollectionAgent
from backend.agents.analysis_agent import AnalysisAgent
from backend.agents.filtering_agent import FilteringAgent
from backend.agents.prediction_agent import PredictionAgent
from backend.models.schemas import (
    ComprehensiveAnalysis,
    TacticalQuestion,
    AnalysisResponse
)
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class OrchestratorAgent:
    """Main orchestrator that coordinates all intelligence agents"""

    def __init__(self):
        self.data_collector = DataCollectionAgent()
        self.analyzer = AnalysisAgent()
        self.filter = FilteringAgent()
        self.predictor = PredictionAgent()

        logger.info("Orchestrator initialized with all agents")

    async def run_full_analysis(
        self,
        product_name: str,
        hs_code: str = None,
        target_market: str = None
    ) -> AnalysisResponse:
        """
        Run complete market intelligence analysis

        Workflow:
        1. Data Collection
        2. Analysis
        3. Strategic Filtering
        4. Prediction
        5. Generate Tactical Questions

        Args:
            product_name: Product to analyze
            hs_code: Optional HS code
            target_market: Optional target market

        Returns:
            Complete analysis with tactical questions
        """
        logger.info(f"Starting full analysis for: {product_name}")

        # Phase 1: Data Collection
        logger.info("Phase 1: Data Collection")
        collected_data = await self.data_collector.execute({
            "product_name": product_name,
            "hs_code": hs_code,
            "target_market": target_market
        })

        # Phase 2: Analysis
        logger.info("Phase 2: Analysis")
        analysis_data = await self.analyzer.execute(collected_data)

        # Phase 3: Strategic Filtering
        logger.info("Phase 3: Strategic Filtering")
        filtering_data = await self.filter.execute({
            "product_name": product_name,
            **collected_data,
            **analysis_data
        })

        # Phase 4: Predictions
        logger.info("Phase 4: Trend Prediction")
        prediction_data = await self.predictor.execute({
            "product_name": product_name,
            **collected_data,
            **analysis_data,
            "strategic_filtering": filtering_data
        })

        # Compile comprehensive analysis
        comprehensive = self._compile_analysis(
            product_name,
            collected_data,
            analysis_data,
            filtering_data,
            prediction_data
        )

        # Generate tactical questions based on filtering results
        tactical_questions = self._generate_tactical_questions(
            filtering_data
        )

        # Create response
        response = AnalysisResponse(
            initial_analysis=comprehensive,
            tactical_questions=tactical_questions,
            requires_user_input=len(tactical_questions) > 0
        )

        logger.info("Full analysis completed")
        return response

    def _compile_analysis(
        self,
        product_name: str,
        collected: Dict[str, Any],
        analysis: Dict[str, Any],
        filtering: Dict[str, Any],
        prediction: Dict[str, Any]
    ) -> ComprehensiveAnalysis:
        """Compile all analysis results into comprehensive model"""

        return ComprehensiveAnalysis(
            product_name=product_name,
            hs_code_info=analysis.get("hs_code_info", {}),
            usage_areas=analysis.get("usage_areas", []),
            buyer_profiles=analysis.get("buyer_profiles", []),
            seller_profiles=analysis.get("seller_profiles", []),
            top_consumers=analysis.get("top_consumers", []),
            top_producers=analysis.get("top_producers", []),
            price_ranges=analysis.get("price_ranges", []),
            price_factors=analysis.get("price_factors", {}),
            market_size_usd=analysis.get("market_size_usd", 0),
            market_size_year=analysis.get("market_size_year", 2023),
            strategic_filtering=filtering,
            major_players=prediction.get("major_players", []),
            trend_predictions=prediction.get("trend_predictions", []),
            generated_at=datetime.utcnow(),
            data_sources=collected.get("data_sources", [])
        )

    def _generate_tactical_questions(
        self,
        filtering: Dict[str, Any]
    ) -> List[TacticalQuestion]:
        """
        Generate tactical questions based on strategic filtering results

        Only ask relevant questions based on the analysis
        """
        questions = []

        # Always ask about geography
        questions.append(TacticalQuestion(
            question="In which geographic region do you want to operate (sell/buy)?",
            question_type="geography",
            options=[
                "North America",
                "Europe",
                "Asia-Pacific",
                "Middle East",
                "Latin America",
                "Africa"
            ],
            required=True
        ))

        # Ask about customer segment
        questions.append(TacticalQuestion(
            question="What is your target customer segment?",
            question_type="customer_segment",
            options=[
                "OEM (Original Equipment Manufacturer)",
                "End-user / Direct Consumer",
                "Distributor / Wholesaler",
                "Retailer",
                "Government / Public Sector"
            ],
            required=True
        ))

        # If entry barriers are high, ask about budget
        entry_barriers = filtering.get("entry_barriers", {})
        if entry_barriers.get("barrier_score", 0) >= 6:
            questions.append(TacticalQuestion(
                question="What is your budget range and annual volume target?",
                question_type="budget",
                options=[
                    "< $1M annual budget",
                    "$1M - $10M annual budget",
                    "$10M - $50M annual budget",
                    "> $50M annual budget"
                ],
                required=True
            ))

        # Ask about priority
        questions.append(TacticalQuestion(
            question="What is your priority: Quality or Price?",
            question_type="priority",
            options=[
                "Premium Quality (higher price acceptable)",
                "Balanced (good quality at fair price)",
                "Cost-optimized (price is main factor)"
            ],
            required=True
        ))

        # If market has high government intervention, ask about compliance
        gov_intervention = filtering.get("government_intervention", {})
        if gov_intervention.get("risk_score", "low") in ["medium", "high"]:
            questions.append(TacticalQuestion(
                question="Do you have experience with international trade regulations and compliance?",
                question_type="compliance",
                options=[
                    "Yes, we have in-house expertise",
                    "No, we need guidance",
                    "We can hire consultants"
                ],
                required=False
            ))

        return questions
