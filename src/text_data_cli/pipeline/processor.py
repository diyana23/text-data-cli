class TPR:
    """Класс-конвейер, применяющий преобразователи последовательно."""
    def __init__(self, transformers):
        self._transformers = list(transformers)

    def process(self, data: str):
        current = data
        print(f"Начальные данные: {current}")
        for t in self._transformers:
            current = t(current)
            print(f"Шаг ({t.__name__}): {current}")
        return current

    def __len__(self):
        return len(self._transformers)

    def __iter__(self):
        return iter(self._transformers)