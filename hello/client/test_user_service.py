import grpc
import sys
import os

# 添加generated目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), '../generated'))

from hello_pb2 import HelloRequest, CreateUserRequest, GetUserRequest, DeleteUserRequest
from hello_pb2_grpc import HelloServiceStub, UserServiceStub

def run_test():
    """自动测试用户管理功能"""
    print("=== Testing gRPC User Management Service ===")
    
    with grpc.insecure_channel('localhost:50051') as channel:
        user_stub = UserServiceStub(channel)
        
        # 1. 测试创建用户
        print("\n1. Testing CreateUser...")
        response = user_stub.CreateUser(CreateUserRequest(
            name="Alice",
            email="alice@example.com",
            phone="123-456-7890"
        ))
        print(f"   Result: User created with ID {response.user.id}")
        user_id = response.user.id
        
        # 2. 测试获取单个用户
        print("\n2. Testing GetUser...")
        response = user_stub.GetUser(GetUserRequest(id=user_id))
        print(f"   Result: User found - ID: {response.user.id}, Name: {response.user.name}")
        
        # 3. 测试获取所有用户
        print("\n3. Testing GetAllUsers...")
        response = user_stub.GetAllUsers(HelloRequest(name=''))
        print(f"   Result: Found {len(response.users)} users")
        for user in response.users:
            print(f"     ID: {user.id}, Name: {user.name}, Email: {user.email}")
        
        # 4. 测试删除用户
        print("\n4. Testing DeleteUser...")
        response = user_stub.DeleteUser(DeleteUserRequest(id=user_id))
        print(f"   Result: Success={response.success}, Message: {response.message}")
        
        # 5. 再次测试获取所有用户，确认用户已删除
        print("\n5. Testing GetAllUsers again...")
        response = user_stub.GetAllUsers(HelloRequest(name=''))
        print(f"   Result: Found {len(response.users)} users")
        
        print("\n=== All tests completed ===")

if __name__ == "__main__":
    run_test()