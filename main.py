from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

# 為 FastAPI 應用程式設定標題與描述
app = FastAPI(
    title="醫療數據分析 API",
    description="一個用於分析血壓與血糖數值的簡單 API"
)

# 定義數據模型，並提供中文說明
class HealthData(BaseModel):
    systolic: Optional[int] = None
    diastolic: Optional[int] = None
    glucose: Optional[int] = None

    class Config:
        json_schema_extra = {
            "examples": [
                {
                    "systolic": 120,
                    "diastolic": 80,
                    "glucose": 95
                }
            ]
        }

def check_health_data(data: HealthData):
    results = {}
    if data.systolic is not None and data.diastolic is not None:
        if data.systolic >= 140 or data.diastolic >= 90:
            results["血壓"] = "偏高"
        elif data.systolic < 90 or data.diastolic < 60:
            results["血壓"] = "偏低"
        else:
            results["血壓"] = "正常"

    if data.glucose is not None:
        if data.glucose >= 126:
            results["血糖"] = "偏高"
        elif data.glucose < 70:
            results["血糖"] = "偏低"
        else:
            results["血糖"] = "正常"

    return results

# 在 API 路徑中加入中文標籤和說明
@app.post(
    "/check",
    summary="檢查健康數據",
    description="根據使用者輸入的血壓與血糖，回傳健康狀態判斷。",
    tags=["健康分析"]
)
def check_health(data: HealthData):
    """
    **接收血壓與血糖數據，並分析其健康狀況。**

    - **收縮壓 (systolic)**：收縮壓 (mmHg)，可選
    - **舒張壓 (diastolic)**：舒張壓 (mmHg)，可選
    - **血糖 (glucose)**：血糖 (mg/dL)，可選

    **回傳分析結果：**
    - `血壓`: 血壓狀態 ("偏高", "正常", "偏低")
    - `血糖`: 血糖狀態 ("偏高", "正常", "偏低")
    """
    result = check_health_data(data)
    return result