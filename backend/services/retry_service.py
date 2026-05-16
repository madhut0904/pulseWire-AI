import time
import logging
from typing import Callable, Any, Dict

logger = logging.getLogger(__name__)

class RetryService:
    @staticmethod
    def with_retry(func: Callable, *args, max_retries: int = 3, initial_delay: float = 1.0, **kwargs) -> Dict[str, Any]:
        """
        Executes a function with exponential backoff retry logic.
        """
        retries = 0
        delay = initial_delay

        while retries < max_retries:
            result = func(*args, **kwargs)
            
            if result.get("status") == "success":
                return result
            
            retries += 1
            if retries == max_retries:
                logger.warning(f"Max retries reached for {func.__name__}")
                return result
            
            logger.info(f"Retry {retries}/{max_retries} for {func.__name__} in {delay}s...")
            time.sleep(delay)
            delay *= 2  # Exponential backoff

        return {"status": "failed", "error": "Max retries exceeded"}
