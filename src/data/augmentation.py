"""数据增强模块"""

import random
from typing import List, Dict, Tuple
from src.utils.logger import get_logger

logger = get_logger(__name__)


class DataAugmentation:
    """数据增强类"""

    @staticmethod
    def augment_text(text: str, augmentation_factor: int = 3) -> List[str]:
        """文本数据增强

        Args:
            text: 原始文本
            augmentation_factor: 增强因子

        Returns:
            List[str]: 增强后的文本列表
        """
        augmented_texts = [text]

        # 同义词替换
        for _ in range(augmentation_factor - 1):
            augmented_text = DataAugmentation._synonym_replacement(text)
            augmented_texts.append(augmented_text)

        return augmented_texts

    @staticmethod
    def _synonym_replacement(text: str) -> str:
        """同义词替换

        Args:
            text: 原始文本

        Returns:
            str: 替换后的文本
        """
        # 简化的同义词字典（实际应用中应该使用更完整的词库）
        synonyms = {
            "发热": ["发烧", "体温升高", "发热症状"],
            "咳嗽": ["干咳", "咳嗽症状", "有咳嗽"],
            "乏力": ["疲劳", "没有精力", "感到疲倦"],
            "头痛": ["头部疼痛", "偏头痛", "头胀"],
        }

        augmented_text = text
        for word, syn_list in synonyms.items():
            if word in augmented_text:
                replacement = random.choice(syn_list)
                augmented_text = augmented_text.replace(word, replacement, 1)

        return augmented_text

    @staticmethod
    def augment_medical_data(
        medical_records: List[Dict], factor: int = 2
    ) -> List[Dict]:
        """医疗数据增强

        Args:
            medical_records: 医疗记录列表
            factor: 增强因子

        Returns:
            List[Dict]: 增强后的医疗记录
        """
        augmented_records = []

        for record in medical_records:
            augmented_records.append(record)

            # 创建变体
            for _ in range(factor - 1):
                variant = record.copy()

                # 对症状描述进行增强
                if "symptom_description" in variant:
                    variant["symptom_description"] = (
                        DataAugmentation._synonym_replacement(
                            variant["symptom_description"]
                        )
                    )

                # 轻微修改数值数据
                if "vital_signs" in variant:
                    variant["vital_signs"] = (
                        DataAugmentation._augment_vitals(variant["vital_signs"])
                    )

                augmented_records.append(variant)

        logger.info(
            f"Data augmentation completed: {len(medical_records)} -> {len(augmented_records)} records"
        )
        return augmented_records

    @staticmethod
    def _augment_vitals(vitals: Dict) -> Dict:
        """增强生命体征数据

        Args:
            vitals: 生命体征字典

        Returns:
            Dict: 增强后的生命体征
        """
        augmented = vitals.copy()

        # 添加0-5%的随机波动
        for key in augmented:
            if isinstance(augmented[key], (int, float)):
                variation = random.uniform(-0.05, 0.05)
                augmented[key] = augmented[key] * (1 + variation)

        return augmented
