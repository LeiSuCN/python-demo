import grpc
import sys
import os

# 添加generated目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), '../generated'))

from hello_pb2 import HelloRequest, CreateUserRequest, GetUserRequest, DeleteUserRequest
from hello_pb2_grpc import HelloServiceStub, UserServiceStub

def run_hello():
    """运行Hello服务测试"""
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = HelloServiceStub(channel)
        response = stub.SayHello(HelloRequest(name='World'))
        print(f"HelloService Response: {response.message}")

def run_create_user():
    """创建新用户"""
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = UserServiceStub(channel)
        name = input("Enter user name: ")
        email = input("Enter user email: ")
        phone = input("Enter user phone: ")
        
        response = stub.CreateUser(CreateUserRequest(
            name=name,
            email=email,
            phone=phone
        ))
        print(f"CreateUser Response: User created with ID {response.user.id}")
        print(f"  Name: {response.user.name}")
        print(f"  Email: {response.user.email}")
        print(f"  Phone: {response.user.phone}")

def run_get_user():
    """获取单个用户"""
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = UserServiceStub(channel)
        user_id = int(input("Enter user ID: "))
        
        try:
            response = stub.GetUser(GetUserRequest(id=user_id))
            print(f"GetUser Response: User found")
            print(f"  ID: {response.user.id}")
            print(f"  Name: {response.user.name}")
            print(f"  Email: {response.user.email}")
            print(f"  Phone: {response.user.phone}")
        except grpc.RpcError as e:
            print(f"Error: {e.details()}")

def run_get_all_users():
    """获取所有用户"""
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = UserServiceStub(channel)
        response = stub.GetAllUsers(HelloRequest(name=''))
        print(f"GetAllUsers Response: Found {len(response.users)} users")
        for user in response.users:
            print(f"  ID: {user.id}, Name: {user.name}, Email: {user.email}, Phone: {user.phone}")

def run_delete_user():
    """删除用户"""
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = UserServiceStub(channel)
        user_id = int(input("Enter user ID to delete: "))
        
        response = stub.DeleteUser(DeleteUserRequest(id=user_id))
        print(f"DeleteUser Response: Success={response.success}")
        print(f"  Message: {response.message}")

def show_menu():
    """显示菜单"""
    print("\n=== gRPC Client Menu ===")
    print("1. Test Hello Service")
    print("2. Create User")
    print("3. Get User")
    print("4. Get All Users")
    print("5. Delete User")
    print("0. Exit")
    print("====================")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")
        
        if choice == '0':
            print("Exiting...")
            break
        elif choice == '1':
            run_hello()
        elif choice == '2':
            run_create_user()
        elif choice == '3':
            run_get_user()
        elif choice == '4':
            run_get_all_users()
        elif choice == '5':
            run_delete_user()
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()