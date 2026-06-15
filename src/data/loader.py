"""数据加载器"""

import json
from typing import List, Dict, Iterator
from pathlib import Path
from src.utils.logger import get_logger

logger = get_logger(__name__)


class DataLoader:
    """数据加载器类"""

    def __init__(self, batch_size: int = 32):
        """初始化数据加载器

        Args:
            batch_size: 批次大小
        """
        self.batch_size = batch_size
        self.data = []

    def load_json_dataset(self, file_path: str) -> List[Dict]:
        """加载JSON格式的数据集

        Args:
            file_path: 文件路径

        Returns:
            List[Dict]: 数据列表
        """
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                self.data = json.load(f)
            logger.info(f"Loaded {len(self.data)} records from {file_path}")
            return self.data
        except Exception as e:
            logger.error(f"Error loading JSON dataset: {str(e)}")
            raise

    def load_medical_records(self, directory: str) -> List[Dict]:
        """批量加载医疗记录

        Args:
            directory: 目录路径

        Returns:
            List[Dict]: 医疗记录列表
        """
        records = []
        path = Path(directory)

        for file_path in path.glob("*.json"):
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    record = json.load(f)
                    records.append(record)
            except Exception as e:
                logger.warning(f"Error loading {file_path}: {str(e)}")
                continue

        self.data = records
        logger.info(f"Loaded {len(records)} medical records from {directory}")
        return records

    def batch_iterator(self) -> Iterator[List[Dict]]:
        """批次迭代器

        Yields:
            List[Dict]: 每个批次的数据
        """
        for i in range(0, len(self.data), self.batch_size):
            yield self.data[i : i + self.batch_size]

    def get_subset(self, indices: List[int]) -> List[Dict]:
        """获取数据子集

        Args:
            indices: 索引列表

        Returns:
            List[Dict]: 数据子集
        """
        return [self.data[i] for i in indices if i < len(self.data)]
