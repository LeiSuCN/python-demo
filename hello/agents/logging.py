import logging
import os
from datetime import datetime

class LoggingAgent:
    """日志记录Agent，用于处理系统日志"""
    
    def __init__(self, name, log_dir=None):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
        # 创建日志目录（如果不存在）
        if log_dir is None:
            log_dir = os.path.join(os.path.dirname(__file__), '../logs')
        os.makedirs(log_dir, exist_ok=True)
        
        # 创建日志文件名（按日期）
        log_filename = datetime.now().strftime('%Y-%m-%d.log')
        log_path = os.path.join(log_dir, log_filename)
        
        # 防止重复添加处理器
        if not self.logger.handlers:
            # 文件处理器
            file_handler = logging.FileHandler(log_path, encoding='utf-8')
            file_handler.setLevel(logging.INFO)
            
            # 控制台处理器
            console_handler = logging.StreamHandler()
            console_handler.setLevel(logging.DEBUG)
            
            # 日志格式
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            file_handler.setFormatter(formatter)
            console_handler.setFormatter(formatter)
            
            # 添加处理器
            self.logger.addHandler(file_handler)
            self.logger.addHandler(console_handler)
    
    def debug(self, message):
        """记录调试日志"""
        self.logger.debug(message)
    
    def info(self, message):
        """记录信息日志"""
        self.logger.info(message)
    
    def warning(self, message):
        """记录警告日志"""
        self.logger.warning(message)
    
    def error(self, message):
        """记录错误日志"""
        self.logger.error(message)
    
    def critical(self, message):
        """记录严重错误日志"""
        self.logger.critical(message)
    
    def exception(self, message):
        """记录异常日志"""
        self.logger.exception(message)

# 创建单例实例，方便全局使用
logging_agent = LoggingAgent('grpc-service')