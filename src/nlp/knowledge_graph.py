"""医学知识图谱模块"""

from typing import List, Dict, Tuple, Set
from collections import defaultdict
from src.utils.logger import get_logger

logger = get_logger(__name__)


class KnowledgeGraph:
    """医学知识图谱类"""

    def __init__(self):
        """初始化知识图谱"""
        self.nodes: Dict[str, Dict] = {}  # 节点及其属性
        self.edges: List[Tuple[str, str, str]] = []  # (源, 目标, 关系类型)
        self.relation_index: Dict[str, List[Tuple[str, str]]] = defaultdict(list)

    def add_node(self, node_id: str, node_type: str, attributes: Dict = None) -> None:
        """添加节点

        Args:
            node_id: 节点ID
            node_type: 节点类型 (DISEASE, SYMPTOM, MEDICATION等)
            attributes: 节点属性
        """
        self.nodes[node_id] = {"type": node_type, "attributes": attributes or {}}
        logger.debug(f"Added node: {node_id} ({node_type})")

    def add_edge(
        self,
        source_id: str,
        target_id: str,
        relation_type: str,
        attributes: Dict = None,
    ) -> None:
        """添加边

        Args:
            source_id: 源节点ID
            target_id: 目标节点ID
            relation_type: 关系类型
            attributes: 关系属性
        """
        self.edges.append((source_id, target_id, relation_type))
        self.relation_index[relation_type].append((source_id, target_id))
        logger.debug(f"Added edge: {source_id} -[{relation_type}]-> {target_id}")

    def find_related_entities(
        self, entity_id: str, relation_type: str = None
    ) -> List[str]:
        """查找相关实体

        Args:
            entity_id: 实体ID
            relation_type: 关系类型（可选）

        Returns:
            List[str]: 相关实体ID列表
        """
        related = []

        if relation_type:
            for source, target in self.relation_index[relation_type]:
                if source == entity_id:
                    related.append(target)
        else:
            for source, target, _ in self.edges:
                if source == entity_id:
                    related.append(target)

        return related

    def get_shortest_path(self, start_id: str, end_id: str) -> List[str]:
        """获取最短路径（BFS）

        Args:
            start_id: 起始节点ID
            end_id: 目标节点ID

        Returns:
            List[str]: 路径上的节点ID列表
        """
        from collections import deque

        queue = deque([(start_id, [start_id])])
        visited = {start_id}

        while queue:
            current, path = queue.popleft()

            if current == end_id:
                return path

            for neighbor in self.find_related_entities(current):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))

        return []  # 无路径

    def query_entities(
        self, node_type: str = None, **attributes
    ) -> List[Tuple[str, Dict]]:
        """查询节点

        Args:
            node_type: 节点类型过滤
            **attributes: 属性过滤

        Returns:
            List[Tuple]: (节点ID, 节点信息) 列表
        """
        results = []

        for node_id, node_info in self.nodes.items():
            # 类型过滤
            if node_type and node_info["type"] != node_type:
                continue

            # 属性过滤
            if attributes:
                node_attrs = node_info.get("attributes", {})
                if all(node_attrs.get(k) == v for k, v in attributes.items()):
                    results.append((node_id, node_info))
            else:
                results.append((node_id, node_info))

        return results
