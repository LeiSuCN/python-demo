import sys
import os
import pytest
from unittest.mock import MagicMock, patch

# 添加generated目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), '../generated'))

from hello_pb2 import HelloRequest, CreateUserRequest, GetUserRequest, DeleteUserRequest
from server.server import HelloService, UserService

class TestHelloService:
    """测试HelloService服务"""
    
    def test_say_hello(self):
        """测试SayHello方法"""
        # 创建服务实例
        service = HelloService()
        
        # 创建请求
        request = HelloRequest(name="Test")
        
        # 模拟上下文
        context = MagicMock()
        
        # 调用方法
        response = service.SayHello(request, context)
        
        # 验证响应
        assert response.message == "Hello, Test!"

class TestUserService:
    """测试UserService服务"""
    
    @patch('server.server.db_manager')
    def test_create_user(self, mock_db):
        """测试CreateUser方法"""
        # 模拟数据库返回
        mock_db.create_user.return_value = {
            'id': 1,
            'name': "Test User",
            'email': "test@example.com",
            'phone': "123-456-7890"
        }
        
        # 创建服务实例
        service = UserService()
        
        # 创建请求
        request = CreateUserRequest(
            name="Test User",
            email="test@example.com",
            phone="123-456-7890"
        )
        
        # 模拟上下文
        context = MagicMock()
        
        # 调用方法
        response = service.CreateUser(request, context)
        
        # 验证数据库调用
        mock_db.create_user.assert_called_once_with(
            "Test User",
            "test@example.com",
            "123-456-7890"
        )
        
        # 验证响应
        assert response.user.id == 1
        assert response.user.name == "Test User"
    
    @patch('server.server.db_manager')
    def test_get_user(self, mock_db):
        """测试GetUser方法"""
        # 模拟数据库返回
        mock_db.get_user.return_value = {
            'id': 1,
            'name': "Test User",
            'email': "test@example.com",
            'phone': "123-456-7890"
        }
        
        # 创建服务实例
        service = UserService()
        
        # 创建请求
        request = GetUserRequest(id=1)
        
        # 模拟上下文
        context = MagicMock()
        
        # 调用方法
        response = service.GetUser(request, context)
        
        # 验证数据库调用
        mock_db.get_user.assert_called_once_with(1)
        
        # 验证响应
        assert response.user.id == 1
        assert response.user.name == "Test User"
    
    @patch('server.server.db_manager')
    def test_get_user_not_found(self, mock_db):
        """测试获取不存在的用户"""
        # 模拟数据库返回None
        mock_db.get_user.return_value = None
        
        # 创建服务实例
        service = UserService()
        
        # 创建请求
        request = GetUserRequest(id=999)
        
        # 模拟上下文
        context = MagicMock()
        
        # 调用方法
        response = service.GetUser(request, context)
        
        # 验证数据库调用
        mock_db.get_user.assert_called_once_with(999)
        
        # 验证上下文调用
        context.set_code.assert_called_once()
        context.set_details.assert_called_once()
    
    @patch('server.server.db_manager')
    def test_get_all_users(self, mock_db):
        """测试GetAllUsers方法"""
        # 模拟数据库返回
        mock_db.get_all_users.return_value = [
            {
                'id': 1,
                'name': "User 1",
                'email': "user1@example.com",
                'phone': "111-111-1111"
            },
            {
                'id': 2,
                'name': "User 2",
                'email': "user2@example.com",
                'phone': "222-222-2222"
            }
        ]
        
        # 创建服务实例
        service = UserService()
        
        # 创建请求
        request = HelloRequest(name='')
        
        # 模拟上下文
        context = MagicMock()
        
        # 调用方法
        response = service.GetAllUsers(request, context)
        
        # 验证数据库调用
        mock_db.get_all_users.assert_called_once()
        
        # 验证响应
        assert len(response.users) == 2
        assert response.users[0].id == 1
        assert response.users[1].id == 2
    
    @patch('server.server.db_manager')
    def test_delete_user(self, mock_db):
        """测试DeleteUser方法"""
        # 模拟数据库返回True
        mock_db.delete_user.return_value = True
        
        # 创建服务实例
        service = UserService()
        
        # 创建请求
        request = DeleteUserRequest(id=1)
        
        # 模拟上下文
        context = MagicMock()
        
        # 调用方法
        response = service.DeleteUser(request, context)
        
        # 验证数据库调用
        mock_db.delete_user.assert_called_once_with(1)
        
        # 验证响应
        assert response.success == True
        assert "deleted successfully" in response.message
    
    @patch('server.server.db_manager')
    def test_delete_user_failed(self, mock_db):
        """测试删除用户失败"""
        # 模拟数据库返回False
        mock_db.delete_user.return_value = False
        
        # 创建服务实例
        service = UserService()
        
        # 创建请求
        request = DeleteUserRequest(id=999)
        
        # 模拟上下文
        context = MagicMock()
        
        # 调用方法
        response = service.DeleteUser(request, context)
        
        # 验证数据库调用
        mock_db.delete_user.assert_called_once_with(999)
        
        # 验证响应
        assert response.success == False
        assert "Failed to delete" in response.message
    
    @patch('server.server.db_manager')
    def test_create_user_exception(self, mock_db):
        """测试CreateUser方法抛出异常"""
        # 模拟数据库抛出异常
        mock_db.create_user.side_effect = Exception("Database error")
        
        # 创建服务实例
        service = UserService()
        
        # 创建请求
        request = CreateUserRequest(
            name="Test User",
            email="test@example.com",
            phone="123-456-7890"
        )
        
        # 模拟上下文
        context = MagicMock()
        
        # 调用方法
        response = service.CreateUser(request, context)
        
        # 验证数据库调用
        mock_db.create_user.assert_called_once()
        
        # 验证上下文调用
        context.set_code.assert_called_once()
        context.set_details.assert_called_once()