"""NLP处理模块"""

from .entity_extraction import EntityExtractor
from .knowledge_graph import KnowledgeGraph
from .dialogue_generator import DialogueGenerator

__all__ = ["EntityExtractor", "KnowledgeGraph", "DialogueGenerator"]
