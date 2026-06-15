# 医疗问诊系统API文档

## 基础信息

- **基础URL**: `http://localhost:8000/api/v1`
- **认证**: JWT Token
- **内容类型**: application/json

## 端点列表

### 问诊相关

#### 1. 开始问诊

**请求**
```
POST /consultation
```

**请求体**
```json
{
  "patient_id": "P001",
  "symptoms": ["发热", "咳嗽"],
  "duration": "3天",
  "severity": 6,
  "medical_history": "无"
}
```

**响应**
```json
{
  "consultation_id": "CONS_001",
  "diagnosis": "建议就医进一步检查",
  "confidence": 0.85,
  "recommendations": ["多休息", "多喝温水"],
  "warning_signs": ["高烧不退", "呼吸困难"],
  "follow_up_interval": 3
}
```

### 患者相关

#### 2. 创建患者档案

**请求**
```
POST /patient/profile
```

#### 3. 获取患者档案

**请求**
```
GET /patient/{patient_id}/profile
```

#### 4. 获取患者健康数据

**请求**
```
GET /patient/{patient_id}/health-data?days=30
```

### 设备相关

#### 5. 上传设备数据

**请求**
```
POST /device/data
```

#### 6. 获取设备同步状态

**请求**
```
GET /device/{patient_id}/sync-status
```

### WebSocket连接

#### 实时问诊

**WebSocket URL**
```
ws://localhost:8001/ws/consultation/{patient_id}
```

**消息格式**
```json
{
  "type": "symptom_report",
  "content": "患者症状描述"
}
```
