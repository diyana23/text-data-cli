class TextAnalyzer:
    """Класс-анализатор текста."""
    def __init__(self, data: str):
        self._data = data
        self._history = []

    def __call__(self, transformer):
        self._data = transformer(self._data)
        self._history.append(transformer.__name__)

    def __len__(self):
        return len(self._data)

    def __str__(self):
        if len(self._data) > 50:
            return f"Анализатор (первые 50 символов): {self._data[:50]}..."
        return f"Анализатор: {self._data}"

    def history(self):
        return self._history