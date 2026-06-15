"""症状分类模型"""

import torch
import torch.nn as nn
from typing import List, Dict, Tuple
from src.utils.logger import get_logger

logger = get_logger(__name__)


class SymptomClassifier(nn.Module):
    """症状分类神经网络"""

    def __init__(
        self,
        input_size: int,
        hidden_size: int = 128,
        num_classes: int = 50,
        dropout_rate: float = 0.2,
    ):
        """初始化症状分类器

        Args:
            input_size: 输入特征维度
            hidden_size: 隐藏层大小
            num_classes: 分类数量
            dropout_rate: Dropout比率
        """
        super(SymptomClassifier, self).__init__()

        self.input_size = input_size
        self.num_classes = num_classes

        # 定义神经网络架构
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.bn1 = nn.BatchNorm1d(hidden_size)
        self.dropout1 = nn.Dropout(dropout_rate)

        self.fc2 = nn.Linear(hidden_size, hidden_size // 2)
        self.bn2 = nn.BatchNorm1d(hidden_size // 2)
        self.dropout2 = nn.Dropout(dropout_rate)

        self.fc3 = nn.Linear(hidden_size // 2, num_classes)

        self.relu = nn.ReLU()
        self.softmax = nn.Softmax(dim=1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """前向传播

        Args:
            x: 输入张量

        Returns:
            torch.Tensor: 输出张量
        """
        x = self.fc1(x)
        x = self.bn1(x)
        x = self.relu(x)
        x = self.dropout1(x)

        x = self.fc2(x)
        x = self.bn2(x)
        x = self.relu(x)
        x = self.dropout2(x)

        x = self.fc3(x)
        return self.softmax(x)

    def predict(self, x: torch.Tensor, threshold: float = 0.5) -> Tuple[List[int], List[float]]:
        """预测症状

        Args:
            x: 输入张量
            threshold: 置信度阈值

        Returns:
            Tuple[List[int], List[float]]: (症状类别, 置信度)
        """
        with torch.no_grad():
            output = self.forward(x)
            confidences, predictions = torch.max(output, dim=1)

            # 过滤低置信度预测
            valid_predictions = []
            valid_confidences = []

            for pred, conf in zip(predictions.tolist(), confidences.tolist()):
                if conf >= threshold:
                    valid_predictions.append(pred)
                    valid_confidences.append(conf)

        return valid_predictions, valid_confidences
