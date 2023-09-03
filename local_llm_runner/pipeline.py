"""
pipeline module
"""
from typing import Any, Optional


class Pipeline:
    """main class for pipeline"""
    
    def __init__(self):
        self._data = {}
    
    def process(self, input: Any) -> Any:
        """process input"""
        return input
    
    def reset(self):
        """reset state"""
        self._data = {}


def create_pipeline(**kwargs):
    """factory function"""
    return Pipeline()
