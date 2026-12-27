import functools
import random


def create_replacer(old: str, new: str):
    """Возвращает функцию, заменяющую все вхождения old на new в тексте."""
    def replacer(text: str):
        return text.replace(old, new)
    return replacer


def create_prefix_adder(prefix: str):
    """Возвращает функцию, добавляющую prefix в начало каждой строки текста."""
    def adder(text: str):
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            new_lines.append(prefix + line)
        return '\n'.join(new_lines)
    return adder


def create_word_filter(min_length: int):
    """Возвращает функцию, удаляющую из текста слова короче min_length."""
    def word_filter(text: str):
        words = text.split()
        good_words = []
        for word in words:
            if len(word) >= min_length:
                good_words.append(word)
        return ' '.join(good_words)
    return word_filter


def create_pipeline(funcs):
    """Возвращает функцию, применяющую список преобразователей последовательно."""
    def pipeline(text: str):
        result = text
        for func in funcs:
            result = func(result)
        return result
    return pipeline