"""数据预处理测试"""

import pytest
from src.data.preprocessing import DataPreprocessor
import pandas as pd
import numpy as np


class TestDataPreprocessor:
    """数据预处理测试类"""

    @pytest.fixture
    def preprocessor(self):
        """创建预处理器实例"""
        return DataPreprocessor()

    def test_extract_symptoms(self, preprocessor):
        """测试症状提取"""
        text = "患者有发热、咳嗽和喉咙痛的症状"
        symptoms = preprocessor.extract_symptoms(text)
        assert "发热" in symptoms
        assert "咳嗽" in symptoms
        assert "喉咙痛" in symptoms

    def test_get_statistics(self, preprocessor):
        """测试统计信息获取"""
        # 创建测试数据
        preprocessor.data = pd.DataFrame({
            "age": [25, 30, 35],
            "blood_pressure": [120, 130, 140],
        })
        stats = preprocessor.get_statistics()
        assert stats["total_rows"] == 3
        assert stats["total_columns"] == 2


if __name__ == "__main__":
    pytest.main([__file__])
