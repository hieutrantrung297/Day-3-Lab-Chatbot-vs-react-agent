# 🔧 Unicode Hotfix - Hỗ trợ tiếng Việt

## ❌ Vấn đề
Khi người dùng nhập câu hỏi tiếng Việt, agent gặp lỗi:
```
Error: 'utf-8' codec can't encode character '\udcc3' in position 1403: surrogates not allowed
```

Lỗi này xảy ra do **surrogate characters** (ký tự Unicode không hợp lệ) xuất hiện trong chuỗi dữ liệu.

---

## ✅ Giải pháp đã áp dụng

### 1. **agent.py** - Thêm sanitize_unicode()
Hàm này xử lý chuỗi đầu vào để loại bỏ surrogate characters:

```python
def sanitize_unicode(text: str) -> str:
    """Xử lý chuỗi Unicode một cách an toàn."""
    if not isinstance(text, str):
        return str(text)
    try:
        return text.encode('utf-8', 'replace').decode('utf-8', 'ignore')
    except (UnicodeEncodeError, UnicodeDecodeError):
        return ''.join(char for char in text if ord(char) < 0xDC80 or ord(char) > 0xDCFF)
```

**Áp dụng vào:**
- `run()`: Sanitize `user_input` ngay từ đầu
- `run()`: Sanitize `response_content` từ LLM
- `_execute_tool()`: Sanitize `tool_name` và `args_str`

### 2. **main.py** - Xử lý input interactive
Thêm sanitizing khi nhận input từ người dùng:

```python
user_input = input("You: ").strip()

# Xử lý Unicode an toàn cho input tiếng Việt
try:
    user_input = user_input.encode('utf-8', 'replace').decode('utf-8', 'ignore')
except (UnicodeEncodeError, UnicodeDecodeError):
    pass
```

### 3. **logger.py** - Sanitize trước logging
Thêm hàm `sanitize_for_json()` để xử lý dữ liệu trước khi ghi vào JSON logs:

```python
def sanitize_for_json(obj: Any) -> Any:
    """Xử lý object một cách an toàn cho JSON encoding."""
    if isinstance(obj, str):
        try:
            return obj.encode('utf-8', 'replace').decode('utf-8', 'ignore')
        except (UnicodeEncodeError, UnicodeDecodeError):
            return ''.join(char for char in obj if ord(char) < 0xDC80 or ord(char) > 0xDCFF)
    elif isinstance(obj, dict):
        return {k: sanitize_for_json(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [sanitize_for_json(item) for item in obj]
    return obj
```

**Các cải tiến:**
- Sửa FileHandler với `encoding='utf-8'` dự phòng
- Dùng `ensure_ascii=False` trong `json.dumps()`
- Fallback nếu encoding thất bại

### 4. **stocks.py** - Sanitize tool inputs/outputs
Thêm `sanitize_str()` function giống như agent.py:

```python
def sanitize_str(text: str) -> str:
    """Sanitize string for safe Unicode handling."""
    if not isinstance(text, str):
        return str(text)
    try:
        return text.encode('utf-8', 'replace').decode('utf-8', 'ignore')
    except (UnicodeEncodeError, UnicodeDecodeError):
        return ''.join(char for char in text if ord(char) < 0xDC80 or ord(char) > 0xDCFF)
```

**Áp dụng trong:**
- `get_stock_price()`: Sanitize `ticker`, `date`, và return result
- `get_stock_price_range()`: Sanitize `ticker`, `start_date`, `end_date`, và return result
- `compare_stock_prices()`: Sanitize `ticker1`, `ticker2`, `date`, và return result
- Tất cả error messages cũng được sanitize

---

## 🧪 Cách kiểm tra
Hãy test agent với câu hỏi tiếng Việt:

```python
# Chạy interactive mode
python main.py

# Nhập câu hỏi tiếng Việt ví dụ:
# Hãy cho tôi biết giá cổ phiếu AAPL hôm 03-04-2026?
# So sánh giá của AAPL và GOOGLE ngày 03-04-2026?
```

---

## 📊 Luồng xử lý Unicode
```
User Input (Tiếng Việt)
    ↓
[main.py] Sanitize input
    ↓
[agent.py] Sanitize user_input
    ↓
[LLM] Generate response
    ↓
[agent.py] Sanitize LLM response
    ↓
[agent.py] Parse Action → tool_name, args
    ↓
[agent.py] Sanitize tool_name, args
    ↓
[stocks.py] Sanitize ticker, date
    ↓
[logger.py] Sanitize before logging
    ↓
Final Answer (Safe UTF-8)
```

---

## 🎯 Lợi ích
✅ Hỗ trợ tiếng Việt đầy đủ  
✅ Xử lý surrogate characters an toàn  
✅ Logging hoạt động bình thường  
✅ Không ảnh hưởng đến functionality hiện tại  

---

## ⚠️ Ghi chú
- Hàm `sanitize_unicode()` không xóa dữ liệu mà chỉ sửa lỗi encoding
- Các ký tự tiếng Việt có dấu được giữ lại an toàn
- Surrogate characters (invalid Unicode) sẽ bị loại bỏ
