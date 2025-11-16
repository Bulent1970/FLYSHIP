"""
Base Agent Class for Market Intelligence System
"""
from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from langchain.chat_models import ChatOpenAI, ChatAnthropic
from langchain.schema import HumanMessage, SystemMessage
from backend.config.settings import settings
import logging

logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    """Base class for all intelligence agents"""

    def __init__(
        self,
        name: str,
        model_name: Optional[str] = None,
        temperature: float = 0.7,
        use_anthropic: bool = False
    ):
        self.name = name
        self.model_name = model_name or settings.DEFAULT_LLM_MODEL
        self.temperature = temperature

        # Initialize LLM
        if use_anthropic and settings.ANTHROPIC_API_KEY:
            self.llm = ChatAnthropic(
                model="claude-3-sonnet-20240229",
                anthropic_api_key=settings.ANTHROPIC_API_KEY,
                temperature=temperature
            )
        elif settings.OPENAI_API_KEY:
            self.llm = ChatOpenAI(
                model_name=self.model_name,
                temperature=temperature,
                openai_api_key=settings.OPENAI_API_KEY
            )
        else:
            raise ValueError("No API key configured for LLM")

        logger.info(f"Initialized {self.name} agent")

    @abstractmethod
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the agent's main task"""
        pass

    async def query_llm(self, system_prompt: str, user_prompt: str) -> str:
        """Query the LLM with system and user prompts"""
        try:
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt)
            ]
            response = await self.llm.agenerate([messages])
            return response.generations[0][0].text
        except Exception as e:
            logger.error(f"Error querying LLM in {self.name}: {e}")
            raise

    def log(self, message: str, level: str = "info"):
        """Log agent activity"""
        log_func = getattr(logger, level, logger.info)
        log_func(f"[{self.name}] {message}")
