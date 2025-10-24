from logger.logging_config import setup_logger

class SummarizationException(Exception):
    """
    Custom Exception for summarization/paraphrasing errors.
    Logs automatically when raised.
    """
    def __init__(self, message):
        super().__init__(message)
        logger = setup_logger(__name__)
        logger.error(f"❌ SummarizationException: {message}")
