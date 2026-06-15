"""疾病预测模型"""

import torch
import torch.nn as nn
from typing import Dict, List, Tuple
from src.utils.logger import get_logger

logger = get_logger(__name__)


class DiseasePredictor(nn.Module):
    """疾病预测神经网络（LSTM）"""

    def __init__(
        self,
        input_size: int,
        hidden_size: int = 64,
        num_layers: int = 2,
        num_diseases: int = 100,
        dropout_rate: float = 0.2,
    ):
        """初始化疾病预测器

        Args:
            input_size: 输入特征维度
            hidden_size: LSTM隐藏层大小
            num_layers: LSTM层数
            num_diseases: 疾病类别数
            dropout_rate: Dropout比率
        """
        super(DiseasePredictor, self).__init__()

        self.input_size = input_size
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        self.num_diseases = num_diseases

        # LSTM层用于���间序列分析
        self.lstm = nn.LSTM(
            input_size=input_size,
            hidden_size=hidden_size,
            num_layers=num_layers,
            dropout=dropout_rate,
            batch_first=True,
        )

        # 全连接层
        self.fc1 = nn.Linear(hidden_size, hidden_size // 2)
        self.dropout = nn.Dropout(dropout_rate)
        self.fc2 = nn.Linear(hidden_size // 2, num_diseases)

        self.relu = nn.ReLU()
        self.softmax = nn.Softmax(dim=1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """前向传播

        Args:
            x: 输入张量 (batch_size, seq_len, input_size)

        Returns:
            torch.Tensor: 输出张量
        """
        # LSTM处理
        lstm_out, (h_n, c_n) = self.lstm(x)

        # 使用最后一个时间步的输出
        last_output = lstm_out[:, -1, :]

        # 全连接层
        x = self.fc1(last_output)
        x = self.relu(x)
        x = self.dropout(x)
        x = self.fc2(x)

        return self.softmax(x)

    def predict_risk(
        self, x: torch.Tensor, top_k: int = 5
    ) -> List[Tuple[int, float]]:
        """预测疾病风险

        Args:
            x: 输入张量
            top_k: 返回top-k风险最高的疾病

        Returns:
            List[Tuple[int, float]]: 疾病类别和风险分数
        """
        with torch.no_grad():
            output = self.forward(x)
            risks, disease_ids = torch.topk(output, top_k, dim=1)

            results = []
            for disease_id, risk in zip(disease_ids[0].tolist(), risks[0].tolist()):
                results.append((disease_id, risk))

        return results
