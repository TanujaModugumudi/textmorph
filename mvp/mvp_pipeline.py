import os
from .extractive import ExtractiveSummarizer
from .abstractive import AbstractiveSummarizer
from .Paraphraser import Paraphraser
from .exception_handler import SummarizationException
from configuration.config_loader import ConfigLoader
from logger.logging_config import setup_logger
import logging

class SummarizationPipeline:
    """
    Combined pipeline for Extractive + Abstractive Summarization and Paraphrasing.
    Uses Hugging Face models for summarization and GROQ LLM for paraphrasing.
    """

    def __init__(self, hf_api_key, groq_api_key=None):
        # --- Load Configuration ---
        self.config = ConfigLoader()

        # --- Setup Logger ---
        log_file = self.config.get("logging", "log_file", default="logs/app.log")
        log_level_str = self.config.get("logging", "log_level", default="INFO").upper()
        log_level = getattr(logging, log_level_str, logging.INFO)
        self.logger = setup_logger(log_file=log_file, level=log_level)
        self.logger.info("Initializing SummarizationPipeline...")

        # --- Initialize Models ---
        self.extractive = None
        self.abstractive = None
        self.paraphraser = None

        try:
            self.extractive = ExtractiveSummarizer(hf_api_key)
            self.logger.info("Extractive Summarizer loaded successfully.")
        except Exception as e:
            self.logger.error(f"Failed to load Extractive Summarizer: {e}")

        try:
            self.abstractive = AbstractiveSummarizer(hf_api_key)
            self.logger.info("Abstractive Summarizer loaded successfully.")
        except Exception as e:
            self.logger.error(f"Failed to load Abstractive Summarizer: {e}")

        try:
            if groq_api_key:
                self.paraphraser = Paraphraser(api_key=groq_api_key)
                self.logger.info("GROQ Paraphraser loaded successfully.")
            else:
                self.logger.warning("GROQ API key missing — Paraphraser disabled.")
        except Exception as e:
            self.logger.error(f"Failed to load GROQ Paraphraser: {e}")

        self.logger.info("SummarizationPipeline initialized successfully!")

    # ----------- SUMMARIZATION -----------
    def summarize(self, text, method='abstractive', length='medium'):
        if not text or not text.strip():
            return "No input text provided."
        try:
            self.logger.info(f"Summarizing using method='{method}', length='{length}'")

            if method.lower() == 'extractive':
                if not self.extractive:
                    raise SummarizationException("Extractive Summarizer unavailable.")
                return self.extractive.summarize(text, length)
            else:
                if not self.abstractive:
                    raise SummarizationException("Abstractive Summarizer unavailable.")
                return self.abstractive.summarize(text, length)

        except Exception as e:
            self.logger.exception(f"Error during summarization: {e}")
            return f"Error during summarization: {e}"

    # ----------- PARAPHRASING -----------
    def paraphrase(self, text, num_return_sequences=3):
        if not self.paraphraser:
            return "Paraphraser unavailable."
        try:
            self.logger.info("Paraphrasing input text...")
            results = self.paraphraser.paraphrase(text, num_return_sequences)
            return "\n\n".join(results)
        except Exception as e:
            self.logger.exception(f"Error during paraphrasing: {e}")
            return f"Error during paraphrasing: {e}"

    # ----------- STATUS CHECK -----------
    def get_status(self):
        status = {
            "extractive_loaded": self.extractive is not None,
            "abstractive_loaded": self.abstractive is not None,
            "groq_paraphraser_loaded": self.paraphraser is not None,
        }
        self.logger.info(f"Pipeline status: {status}")
        return status
