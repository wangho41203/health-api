from main import check_health_data, HealthData
import pytest

@pytest.mark.parametrize("input_data, expected_output", [
    # 測試正常數值
    ({"systolic": 120, "diastolic": 80, "glucose": 95}, {"血壓": "正常", "血糖": "正常"}),
    
    # 測試偏高數值
    ({"systolic": 150, "diastolic": 95, "glucose": 130}, {"血壓": "偏高", "血糖": "偏高"}),
    
    # 測試偏低數值
    ({"systolic": 85, "diastolic": 55, "glucose": 65}, {"血壓": "偏低", "血糖": "偏低"})
])
def test_check_health_data(input_data, expected_output):
    """
    測試 check_health_data 函式是否能正確分析數據。
    """
    # 關鍵修正：將字典 (input_data) 轉換為 HealthData 物件
    health_data_object = HealthData(**input_data)
    
    # 呼叫你的核心分析函式，傳入 HealthData 物件
    result = check_health_data(health_data_object)
    
    # 使用 assert 語句來驗證回傳結果是否符合預期
    assert result == expected_output