"""
tokenizer module
"""
from typing import Any, Optional


class Tokenizer:
    """main class for tokenizer"""
    
    def __init__(self):
        self._data = {}
    
    def process(self, input: Any) -> Any:
        """process input"""
        return input
    
    def reset(self):
        """reset state"""
        self._data = {}


def create_tokenizer(**kwargs):
    """factory function"""
    return Tokenizer()
