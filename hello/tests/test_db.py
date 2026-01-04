import os
import pytest
import tempfile
from server.db import DatabaseManager

class TestDatabaseManager:
    """测试数据库操作层"""
    
    def setup_method(self):
        """在每个测试方法前创建临时数据库"""
        # 创建临时文件作为数据库
        self.temp_db = tempfile.mktemp(suffix='.db')
        # 创建数据库管理器实例
        self.db = DatabaseManager(self.temp_db)
    
    def teardown_method(self):
        """在每个测试方法后清理临时数据库"""
        # 关闭数据库连接
        self.db.close()
        # 删除临时文件
        if os.path.exists(self.temp_db):
            os.remove(self.temp_db)
    
    def test_init_db(self):
        """测试数据库初始化"""
        # 检查数据库文件是否创建
        assert os.path.exists(self.temp_db)
    
    def test_create_user(self):
        """测试创建用户"""
        # 创建用户
        user = self.db.create_user(
            name="Test User",
            email="test@example.com",
            phone="123-456-7890"
        )
        
        # 验证用户创建成功
        assert user is not None
        assert user['id'] is not None
        assert user['name'] == "Test User"
        assert user['email'] == "test@example.com"
        assert user['phone'] == "123-456-7890"
    
    def test_get_user(self):
        """测试获取单个用户"""
        # 先创建用户
        created_user = self.db.create_user(
            name="Test User",
            email="test@example.com",
            phone="123-456-7890"
        )
        
        # 获取用户
        retrieved_user = self.db.get_user(created_user['id'])
        
        # 验证用户信息一致
        assert retrieved_user is not None
        assert retrieved_user['id'] == created_user['id']
        assert retrieved_user['name'] == created_user['name']
        assert retrieved_user['email'] == created_user['email']
    
    def test_get_user_not_found(self):
        """测试获取不存在的用户"""
        # 获取不存在的用户
        user = self.db.get_user(999)
        
        # 验证返回None
        assert user is None
    
    def test_get_all_users(self):
        """测试获取所有用户"""
        # 创建两个用户
        self.db.create_user(
            name="User 1",
            email="user1@example.com",
            phone="111-111-1111"
        )
        self.db.create_user(
            name="User 2",
            email="user2@example.com",
            phone="222-222-2222"
        )
        
        # 获取所有用户
        users = self.db.get_all_users()
        
        # 验证返回两个用户
        assert len(users) == 2
    
    def test_delete_user(self):
        """测试删除用户"""
        # 先创建用户
        created_user = self.db.create_user(
            name="Test User",
            email="test@example.com",
            phone="123-456-7890"
        )
        
        # 删除用户
        success = self.db.delete_user(created_user['id'])
        
        # 验证删除成功
        assert success is True
        
        # 验证用户已删除
        deleted_user = self.db.get_user(created_user['id'])
        assert deleted_user is None
    
    def test_delete_user_not_found(self):
        """测试删除不存在的用户"""
        # 删除不存在的用户
        success = self.db.delete_user(999)
        
        # 验证返回False
        assert success is False
    
    def test_multiple_operations(self):
        """测试多个操作的组合"""
        # 创建用户
        user1 = self.db.create_user(
            name="User 1",
            email="user1@example.com",
            phone="111-111-1111"
        )
        
        user2 = self.db.create_user(
            name="User 2",
            email="user2@example.com",
            phone="222-222-2222"
        )
        
        # 获取所有用户
        users = self.db.get_all_users()
        assert len(users) == 2
        
        # 删除一个用户
        self.db.delete_user(user1['id'])
        
        # 验证只剩一个用户
        users = self.db.get_all_users()
        assert len(users) == 1
        assert users[0]['id'] == user2['id']
        
        # 获取剩余用户
        retrieved_user = self.db.get_user(user2['id'])
        assert retrieved_user is not None
        assert retrieved_user['name'] == "User 2"