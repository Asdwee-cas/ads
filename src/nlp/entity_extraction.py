"""医疗实体提取模块"""

from typing import List, Dict, Tuple
import re
from src.utils.logger import get_logger

logger = get_logger(__name__)


class EntityExtractor:
    """医疗实体提取类"""

    def __init__(self):
        """初始化实体提取器"""
        self.entity_patterns = {
            "SYMPTOM": [
                "发热",
                "咳嗽",
                "喉咙痛",
                "头痛",
                "乏力",
                "肌肉酸痛",
                "胸痛",
                "呼吸困难",
            ],
            "DISEASE": ["肺炎", "流感", "感冒", "新冠", "支气管炎"],
            "MEDICATION": ["阿司匹林", "对乙酰氨基酚", "布洛芬", "青霉素"],
            "BODY_PART": ["头部", "喉咙", "胸部", "腹部", "四肢"],
        }

    def extract_entities(self, text: str) -> Dict[str, List[Tuple[str, int]]]:
        """从文本中提取医疗实体

        Args:
            text: 输入文本

        Returns:
            Dict: 实体类别和位置
        """
        entities = {
            "SYMPTOM": [],
            "DISEASE": [],
            "MEDICATION": [],
            "BODY_PART": [],
        }

        for entity_type, patterns in self.entity_patterns.items():
            for pattern in patterns:
                for match in re.finditer(pattern, text):
                    entities[entity_type].append((pattern, match.start()))

        logger.info(f"Extracted {sum(len(v) for v in entities.values())} entities")
        return entities

    def extract_relationships(
        self, text: str, entities: Dict
    ) -> List[Dict[str, str]]:
        """提取实体关系

        Args:
            text: 输入文本
            entities: 提取的实体

        Returns:
            List[Dict]: 关系列表
        """
        relationships = []

        # 简化的关系提取规则
        symptoms = [e[0] for e in entities.get("SYMPTOM", [])]
        diseases = [e[0] for e in entities.get("DISEASE", [])]
        medications = [e[0] for e in entities.get("MEDICATION", [])]

        # 症状导致疾病的关系
        for symptom in symptoms:
            for disease in diseases:
                if disease in text:
                    relationships.append(
                        {
                            "relation_type": "symptom_of",
                            "entity1": symptom,
                            "entity2": disease,
                        }
                    )

        # 药物治疗疾病的关系
        for medication in medications:
            for disease in diseases:
                if disease in text:
                    relationships.append(
                        {
                            "relation_type": "treats",
                            "entity1": medication,
                            "entity2": disease,
                        }
                    )

        return relationships
