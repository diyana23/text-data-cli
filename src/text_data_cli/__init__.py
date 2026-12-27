"""text_data_cli — пакет для обработки текстовых данных."""

__version__ = "1.0.0"

from .analyzers import TextAnalyzer
from .pipeline import TPR

__all__ = ["TextAnalyzer", "TPR", "__version__"]