import sys
import os

# 添加agents目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), '../'))

from agents.validation import ValidationAgent
from agents.logging import logging_agent

print("=== Testing Agents ===")

# 测试验证agent
print("\n1. Testing ValidationAgent:")

# 测试有效数据
name = "Alice"
email = "alice@example.com"
phone = "123-456-7890"
is_valid, msg = ValidationAgent.validate_user_data(name, email, phone)
print(f"   Valid data test: {is_valid} - {msg}")

# 测试无效数据（短名称）
is_valid, msg = ValidationAgent.validate_user_data("A", email, phone)
print(f"   Short name test: {is_valid} - {msg}")

# 测试无效数据（无效邮箱）
is_valid, msg = ValidationAgent.validate_user_data(name, "invalid-email", phone)
print(f"   Invalid email test: {is_valid} - {msg}")

# 测试日志agent
print("\n2. Testing LoggingAgent:")

# 记录不同级别的日志
logging_agent.debug("This is a debug message")
logging_agent.info("This is an info message")
logging_agent.warning("This is a warning message")
logging_agent.error("This is an error message")
print("   Logs have been written to logs/ directory")

print("\n=== All agent tests completed ===")
print("Check logs/ directory for log files.")