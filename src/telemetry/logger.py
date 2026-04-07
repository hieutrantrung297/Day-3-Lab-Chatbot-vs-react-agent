import logging
import json
import os
from datetime import datetime
from typing import Any, Dict

def sanitize_for_json(obj: Any) -> Any:
    """
    Xử lý object một cách an toàn cho JSON encoding.
    Loại bỏ surrogate characters từ các chuỗi.
    """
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

class IndustryLogger:
    """
    Structured logger that simulates industry practices.
    Logs to both console and a file in JSON format.
    """
    def __init__(self, name: str = "AI-Lab-Agent", log_dir: str = "logs"):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.INFO)
        
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        # File Handler (JSON)
        log_file = os.path.join(log_dir, f"{datetime.now().strftime('%Y-%m-%d')}.log")
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        
        # Console Handler
        console_handler = logging.StreamHandler()
        
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)

    def log_event(self, event_type: str, data: Dict[str, Any]):
        """Logs an event with a timestamp and type."""
        # Sanitize data trước khi logging
        safe_data = sanitize_for_json(data)
        payload = {
            "timestamp": datetime.utcnow().isoformat(),
            "event": event_type,
            "data": safe_data
        }
        try:
            self.logger.info(json.dumps(payload, ensure_ascii=False))
        except (UnicodeEncodeError, UnicodeDecodeError):
            # Fallback nếu có lỗi encoding
            self.logger.info(json.dumps(payload, ensure_ascii=True))

    def info(self, msg: str):
        try:
            safe_msg = sanitize_for_json(msg)
            self.logger.info(safe_msg)
        except Exception:
            self.logger.info(msg)

    def error(self, msg: str, exc_info=True):
        try:
            safe_msg = sanitize_for_json(msg)
            self.logger.error(safe_msg, exc_info=exc_info)
        except Exception:
            self.logger.error(msg, exc_info=exc_info)

# Global logger instance
logger = IndustryLogger()
