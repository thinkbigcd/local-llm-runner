"""
model module
"""
from typing import Optional, Dict, Any
from dataclasses import dataclass


@dataclass
class ModelConfig:
    """model configuration"""
    name: str
    max_tokens: int = 4096
    temperature: float = 0.7
    

class Model:
    """base model wrapper"""
    
    def __init__(self, config: ModelConfig):
        self.config = config
        self._client = None
    
    def generate(self, prompt: str, **kwargs) -> str:
        """generate completion"""
        # placeholder
        return f"response to: {prompt[:50]}..."
    
    def stream(self, prompt: str, **kwargs):
        """stream completion"""
        response = self.generate(prompt, **kwargs)
        for word in response.split():
            yield word + " "
