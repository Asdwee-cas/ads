"""治疗方案推荐模型"""

from typing import List, Dict, Tuple
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TreatmentRecommender:
    """治疗方案推荐类"""

    def __init__(self, knowledge_base: Dict = None):
        """初始化治疗推荐器

        Args:
            knowledge_base: 医学知识库
        """
        self.knowledge_base = knowledge_base or {}
        self.treatment_history = []

    def recommend_treatment(
        self, disease_id: int, symptoms: List[str], patient_info: Dict
    ) -> Dict:
        """推荐治疗方案

        Args:
            disease_id: 疾病ID
            symptoms: 症状列表
            patient_info: 患者信息

        Returns:
            Dict: 治疗推荐信息
        """
        recommendation = {
            "disease_id": disease_id,
            "symptoms": symptoms,
            "medications": self._recommend_medications(disease_id, patient_info),
            "lifestyle_advice": self._generate_lifestyle_advice(disease_id),
            "follow_up_interval": self._calculate_follow_up(disease_id),
            "warning_signs": self._get_warning_signs(disease_id),
        }

        self.treatment_history.append(recommendation)
        logger.info(f"Treatment recommended for disease {disease_id}")

        return recommendation

    def _recommend_medications(
        self, disease_id: int, patient_info: Dict
    ) -> List[Dict]:
        """推荐药物

        Args:
            disease_id: 疾病ID
            patient_info: 患者信息

        Returns:
            List[Dict]: 药物推荐列表
        """
        medications = []

        # 这里应该从知识库中查询
        # 示例数据
        if disease_id == 0:  # 假设0是感冒
            medications = [
                {
                    "name": "对乙酰氨基酚",
                    "dosage": "500mg",
                    "frequency": "每8小时一次",
                    "duration": "3-5天",
                },
                {
                    "name": "维生素C",
                    "dosage": "1000mg",
                    "frequency": "每天一次",
                    "duration": "7天",
                },
            ]

        return medications

    def _generate_lifestyle_advice(self, disease_id: int) -> List[str]:
        """生成生活建议

        Args:
            disease_id: 疾病ID

        Returns:
            List[str]: 建议列表
        """
        advice = [
            "保持充足睡眠（每天7-9小时）",
            "多喝温水",
            "避免过度劳累",
            "适当休息",
            "避免接触感染源",
        ]
        return advice

    def _calculate_follow_up(self, disease_id: int) -> Dict:
        """计算随访时间

        Args:
            disease_id: 疾病ID

        Returns:
            Dict: 随访信息
        """
        return {"interval_days": 3, "type": "phone_call"}

    def _get_warning_signs(self, disease_id: int) -> List[str]:
        """获取警告信号

        Args:
            disease_id: 疾病ID

        Returns:
            List[str]: 警告信号列表
        """
        warning_signs = [
            "高烧不退（超过39°C）",
            "呼吸困难",
            "胸痛",
            "意识混乱",
            "持续呕吐",
        ]
        return warning_signs
