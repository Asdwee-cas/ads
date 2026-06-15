"""数据预处理模块"""

import pandas as pd
import numpy as np
from typing import List, Dict, Tuple
from pathlib import Path
from src.utils.logger import get_logger

logger = get_logger(__name__)


class DataPreprocessor:
    """数据预处理类"""

    def __init__(self):
        """初始化数据预处理器"""
        self.data = None
        self.stats = {}

    def load_medical_data(self, file_path: str) -> pd.DataFrame:
        """加载医疗数据

        Args:
            file_path: 数据文件路径

        Returns:
            pd.DataFrame: 加载的数据框
        """
        try:
            if file_path.endswith(".csv"):
                self.data = pd.read_csv(file_path)
            elif file_path.endswith(".json"):
                self.data = pd.read_json(file_path)
            else:
                raise ValueError(f"Unsupported file format: {file_path}")

            logger.info(f"Successfully loaded {len(self.data)} records from {file_path}")
            return self.data
        except Exception as e:
            logger.error(f"Error loading data: {str(e)}")
            raise

    def clean_data(self) -> pd.DataFrame:
        """数据清洗

        Returns:
            pd.DataFrame: 清洗后的数据框
        """
        if self.data is None:
            raise ValueError("No data loaded")

        # 删除重复行
        initial_rows = len(self.data)
        self.data = self.data.drop_duplicates()
        logger.info(f"Removed {initial_rows - len(self.data)} duplicate rows")

        # 处理缺失值
        self.data = self._handle_missing_values()

        # 处理异常值
        self.data = self._handle_outliers()

        logger.info(f"Data cleaning completed. Final rows: {len(self.data)}")
        return self.data

    def _handle_missing_values(self) -> pd.DataFrame:
        """处理缺失值

        Returns:
            pd.DataFrame: 处理后的数据框
        """
        data = self.data.copy()

        # 对数值列使用中位数填充
        numeric_cols = data.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if data[col].isnull().any():
                data[col].fillna(data[col].median(), inplace=True)

        # 对分类列使用众数填充
        categorical_cols = data.select_dtypes(include=["object"]).columns
        for col in categorical_cols:
            if data[col].isnull().any():
                data[col].fillna(data[col].mode()[0], inplace=True)

        return data

    def _handle_outliers(self) -> pd.DataFrame:
        """处理异常值（使用IQR方法）

        Returns:
            pd.DataFrame: 处理后的数据框
        """
        data = self.data.copy()
        numeric_cols = data.select_dtypes(include=[np.number]).columns

        for col in numeric_cols:
            Q1 = data[col].quantile(0.25)
            Q3 = data[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR

            # 使用边界值替换异常值
            data[col] = data[col].clip(lower=lower_bound, upper=upper_bound)

        return data

    def normalize_data(
        self, method: str = "minmax", columns: List[str] = None
    ) -> pd.DataFrame:
        """数据归一化

        Args:
            method: 归一化方法 ('minmax' 或 'standard')
            columns: 要归一化的列，None表示所有数值列

        Returns:
            pd.DataFrame: 归一化后的数据框
        """
        data = self.data.copy()

        if columns is None:
            columns = data.select_dtypes(include=[np.number]).columns.tolist()

        if method == "minmax":
            for col in columns:
                min_val = data[col].min()
                max_val = data[col].max()
                data[col] = (data[col] - min_val) / (max_val - min_val)

        elif method == "standard":
            for col in columns:
                mean = data[col].mean()
                std = data[col].std()
                data[col] = (data[col] - mean) / std

        return data

    def extract_symptoms(self, text: str) -> List[str]:
        """从文本中提取症状

        Args:
            text: 医疗文本

        Returns:
            List[str]: 提取的症状列表
        """
        # 这是一个简化版本，实际应用中应该使用NER模型
        symptoms = []
        symptom_keywords = [
            "发热",
            "咳嗽",
            "喉咙痛",
            "乏力",
            "头痛",
            "肌肉酸痛",
            "胸痛",
            "呼吸困难",
        ]

        for symptom in symptom_keywords:
            if symptom in text:
                symptoms.append(symptom)

        return symptoms

    def get_statistics(self) -> Dict:
        """获取数据统计信息

        Returns:
            Dict: 统计信息字典
        """
        if self.data is None:
            return {}

        stats = {
            "total_rows": len(self.data),
            "total_columns": len(self.data.columns),
            "memory_usage": self.data.memory_usage(deep=True).sum() / 1024**2,  # MB
            "missing_values": self.data.isnull().sum().to_dict(),
            "data_types": self.data.dtypes.to_dict(),
        }

        return stats
