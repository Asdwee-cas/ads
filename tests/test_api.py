"""API端点测试"""

import pytest
from fastapi.testclient import TestClient
from src.api.main import app


client = TestClient(app)


def test_health_check():
    """测试健康检查"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_start_consultation():
    """测试开始问诊"""
    request_data = {
        "patient_id": "P001",
        "symptoms": ["发热", "咳嗽"],
        "duration": "3天",
        "severity": 6,
    }
    response = client.post("/api/v1/consultation", json=request_data)
    assert response.status_code == 200
    data = response.json()
    assert data["consultation_id"]
    assert "diagnosis" in data


def test_get_patient_profile():
    """测试获取患者档案"""
    response = client.get("/api/v1/patient/P001/profile")
    assert response.status_code == 200
    data = response.json()
    assert data["patient_id"] == "P001"


if __name__ == "__main__":
    pytest.main([__file__])
