醫療數據分析 API

歡迎訊息範例輸出：

```json
{"message":"醫療數據分析 API","endpoints":["POST /check"]}
```

啟動（在專案根目錄，若使用 venv）：

```bash
source venv/bin/activate
venv/bin/uvicorn main:app --host 127.0.0.1 --port 8001 --reload
```

測試範例（使用 curl）：

正常範例：

```bash
curl -X POST "http://127.0.0.1:8001/check" -H "Content-Type: application/json" -d '{"systolic":120,"diastolic":80,"glucose":95}'
```

偏高範例：

```bash
curl -X POST "http://127.0.0.1:8001/check" -H "Content-Type: application/json" -d '{"systolic":150,"diastolic":95,"glucose":130}'
```

偏低範例：

```bash
curl -X POST "http://127.0.0.1:8001/check" -H "Content-Type: application/json" -d '{"systolic":85,"diastolic":55,"glucose":60}'
```
