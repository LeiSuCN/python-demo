import grpc
import sys
import os
from concurrent.futures import ThreadPoolExecutor

# 添加generated目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), '../generated'))
# 添加agents目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), '../'))

from hello_pb2 import HelloResponse, UserResponse, UserListResponse, SuccessResponse, User
from hello_pb2_grpc import (
    HelloServiceServicer, add_HelloServiceServicer_to_server, 
    UserServiceServicer, add_UserServiceServicer_to_server
)

# 导入数据库操作层
from .db import db_manager
# 导入agents
from agents.validation import ValidationAgent
from agents.logging import logging_agent

class HelloService(HelloServiceServicer):
    def SayHello(self, request, context):
        logging_agent.info(f"Received SayHello request with name: {request.name}")
        response = HelloResponse(message=f"Hello, {request.name}!")
        logging_agent.info(f"Sent SayHello response: {response.message}")
        return response

class UserService(UserServiceServicer):
    def CreateUser(self, request, context):
        try:
            logging_agent.info(f"Received CreateUser request: name={request.name}, email={request.email}")
            
            # 验证用户数据
            is_valid, msg = ValidationAgent.validate_user_data(
                request.name, request.email, request.phone
            )
            if not is_valid:
                logging_agent.warning(f"Invalid user data: {msg}")
                context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
                context.set_details(f"Validation error: {msg}")
                return UserResponse()
            
            user = db_manager.create_user(request.name, request.email, request.phone)
            if user:
                logging_agent.info(f"User created successfully: ID {user['id']}")
                return UserResponse(user=User(
                    id=user['id'],
                    name=user['name'],
                    email=user['email'],
                    phone=user['phone']
                ))
            else:
                logging_agent.error("Failed to create user")
                context.set_code(grpc.StatusCode.INTERNAL)
                context.set_details("Failed to create user")
                return UserResponse()
        except Exception as e:
            logging_agent.exception(f"Error in CreateUser: {str(e)}")
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(f"Error: {str(e)}")
            return UserResponse()

    def GetUser(self, request, context):
        logging_agent.info(f"Received GetUser request for ID: {request.id}")
        user = db_manager.get_user(request.id)
        if user:
            logging_agent.info(f"User found: ID {user['id']}")
            return UserResponse(user=User(
                id=user['id'],
                name=user['name'],
                email=user['email'],
                phone=user['phone']
            ))
        else:
            logging_agent.warning(f"User not found: ID {request.id}")
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details(f"User with id {request.id} not found")
            return UserResponse()

    def GetAllUsers(self, request, context):
        logging_agent.info("Received GetAllUsers request")
        users = db_manager.get_all_users()
        logging_agent.info(f"Returning {len(users)} users")
        return UserListResponse(users=[
            User(
                id=user['id'],
                name=user['name'],
                email=user['email'],
                phone=user['phone']
            ) for user in users
        ])

    def DeleteUser(self, request, context):
        logging_agent.info(f"Received DeleteUser request for ID: {request.id}")
        success = db_manager.delete_user(request.id)
        if success:
            logging_agent.info(f"User deleted successfully: ID {request.id}")
            return SuccessResponse(success=True, message=f"User {request.id} deleted successfully")
        else:
            logging_agent.warning(f"Failed to delete user: ID {request.id}")
            return SuccessResponse(success=False, message=f"Failed to delete user {request.id}")

def serve():
    logging_agent.info("Starting gRPC server...")
    server = grpc.server(ThreadPoolExecutor(max_workers=10))
    add_HelloServiceServicer_to_server(HelloService(), server)
    add_UserServiceServicer_to_server(UserService(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    logging_agent.info("gRPC server started, listening on port 50051")
    print("gRPC server started, listening on port 50051")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()