import logging
from path_tool import get_abs_path
import os



# 日志文件根目录，通过 get_abs_path 获取绝对路径
LOG_ROOT = get_abs_path("logs")

# 创建日志目录，如果已存在则不报错
os.makedirs(LOG_ROOT, exist_ok=True)

# 默认日志文件格式化器，定义日志输出的格式
DEFAULT_LOG_FILE = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

def get_logger(
    name: str="agent", 
    log_file: str = None, 
    console_level: int = logging.INFO,
    file_level: int = logging.DEBUG
    ) -> logging.Logger:
    """获取日志记录器
    
    Args:
        name: 日志记录器名称
        log_file: 日志文件名（可选）
        level: 日志级别（默认INFO）
    
    Returns:
        配置好的日志记录器
    """
    logger = logging.getLogger(name)
    logger.setLevel(min(console_level, file_level))
    # 避免重复添加处理器
    if not logger.handlers:
        # 控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(console_level)
        console_handler.setFormatter(DEFAULT_LOG_FILE)
        logger.addHandler(console_handler)
        # 文件处理器（如果提供文件名）
        if log_file:
            file_path = os.path.join(LOG_ROOT, log_file)
            file_handler = logging.FileHandler(file_path)
            file_handler.setLevel(file_level)
            file_handler.setFormatter(DEFAULT_LOG_FILE)
            logger.addHandler(file_handler)
        else:
            # 如果未提供文件名，默认使用 name.log
            file_path = os.path.join(LOG_ROOT, f"{name}.log")
            file_handler = logging.FileHandler(file_path)
            file_handler.setLevel(file_level)
            file_handler.setFormatter(DEFAULT_LOG_FILE)
            logger.addHandler(file_handler)
    return logger

if __name__ == "__main__":
    logger = get_logger("test")
    logger.info("这是一条INFO日志")
    logger.debug("这是一条DEBUG日志")
    logger.error("这是一条ERROR日志")
    logger.warning("这是一条WARNING日志")
    logger.critical("这是一条CRITICAL日志")