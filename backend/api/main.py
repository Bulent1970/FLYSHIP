"""
FastAPI Application - Main Entry Point
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from backend.config.settings import settings
from backend.models.schemas import (
    ProductAnalysisRequest,
    AnalysisResponse,
    HealthCheck,
    ReportRequest
)
from backend.agents.orchestrator import OrchestratorAgent
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="B2B Market Intelligence and Product Analysis Platform"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize orchestrator (singleton pattern would be better in production)
orchestrator = OrchestratorAgent()


@app.get("/", response_model=HealthCheck)
async def root():
    """Health check endpoint"""
    return HealthCheck(
        status="healthy",
        version=settings.APP_VERSION,
        timestamp=datetime.utcnow()
    )


@app.get("/health", response_model=HealthCheck)
async def health_check():
    """Detailed health check"""
    return HealthCheck(
        status="healthy",
        version=settings.APP_VERSION,
        timestamp=datetime.utcnow()
    )


@app.post(
    f"{settings.API_V1_PREFIX}/analyze",
    response_model=AnalysisResponse,
    summary="Analyze Product",
    description="Perform comprehensive market intelligence analysis on a product"
)
async def analyze_product(request: ProductAnalysisRequest):
    """
    Main analysis endpoint

    This endpoint:
    1. Accepts a product name (and optionally HS code)
    2. Runs comprehensive market intelligence analysis
    3. Returns strategic filtering results
    4. Provides tactical questions for the user
    """
    try:
        logger.info(f"Received analysis request for: {request.product_name}")

        # Run full analysis through orchestrator
        result = await orchestrator.run_full_analysis(
            product_name=request.product_name,
            hs_code=request.hs_code,
            target_market=request.target_market
        )

        logger.info(f"Analysis completed for: {request.product_name}")
        return result

    except Exception as e:
        logger.error(f"Error during analysis: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )


@app.post(
    f"{settings.API_V1_PREFIX}/refine",
    summary="Refine Analysis",
    description="Refine analysis based on user answers to tactical questions"
)
async def refine_analysis(
    analysis_id: str,
    user_answers: dict
):
    """
    Refine analysis based on user input

    This would be implemented to take user answers and provide
    more specific recommendations
    """
    try:
        # In production, retrieve the original analysis from database
        # Apply user filters
        # Generate refined recommendations

        return {
            "message": "Analysis refined successfully",
            "recommendations": [],
            "filtered_suppliers": [],
            "filtered_buyers": []
        }

    except Exception as e:
        logger.error(f"Error refining analysis: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Refinement failed: {str(e)}"
        )


@app.post(
    f"{settings.API_V1_PREFIX}/report",
    summary="Generate Report",
    description="Generate PDF or Excel report from analysis"
)
async def generate_report(request: ReportRequest):
    """
    Generate downloadable report

    Supports PDF and Excel formats
    """
    try:
        # This would integrate with report generation service
        logger.info(f"Generating {request.format} report for analysis {request.analysis_id}")

        return {
            "message": "Report generated successfully",
            "download_url": f"/downloads/{request.analysis_id}.{request.format}"
        }

    except Exception as e:
        logger.error(f"Error generating report: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Report generation failed: {str(e)}"
        )


@app.get(f"{settings.API_V1_PREFIX}/search-hs-code")
async def search_hs_code(query: str):
    """
    Search for HS codes by product description

    Returns matching HS codes with descriptions
    """
    try:
        # This would integrate with HS code database or API
        # For now, return mock results

        return {
            "query": query,
            "results": [
                {
                    "code": "730661",
                    "description": "Welded products, of square or rectangular cross-section",
                    "chapter": "73 - Articles of iron or steel"
                }
            ]
        }

    except Exception as e:
        logger.error(f"Error searching HS code: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"HS code search failed: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "backend.api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
