
import logging

import pytest

from config.logging_config import (
    LOG_FILE,
    LOG_DIR,
    setup_logging,
)
from logging.handlers import RotatingFileHandler

@pytest.fixture
def isolated_root_logger():
    """Provide an isolated root logger for logging configuration tests."""
    root_logger = logging.getLogger()

    original_handlers = root_logger.handlers[:]
    original_level = root_logger.level

    for handler in original_handlers:
        root_logger.removeHandler(handler)

    yield root_logger

    # Remove and close handlers created during the test.
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)
        handler.close()

    # Restore the original pytest logging configuration.
    for handler in original_handlers:
        root_logger.addHandler(handler)

    root_logger.setLevel(original_level)


def test_setup_logging_creates_log_directory(isolated_root_logger):
    setup_logging()

    assert LOG_DIR.exists()



def test_setup_logging_creates_log_file(isolated_root_logger):
    setup_logging()

    logger = logging.getLogger("test_logger")
    logger.info("Testing application logging")

    application_file_handlers = [
        handler
        for handler in isolated_root_logger.handlers
        if isinstance(handler, RotatingFileHandler)
    ]

    for handler in application_file_handlers:
        handler.flush()

    assert LOG_FILE.exists()
    assert application_file_handlers

    assert "Testing application logging" in LOG_FILE.read_text(
        encoding="utf-8"
    )
