"""
gRPC service implementations
"""
import grpc
from concurrent import futures
from grpc_reflection.v1alpha import reflection
from django.conf import settings
from api.proto import hello_pb2, hello_pb2_grpc


class GreeterService(hello_pb2_grpc.GreeterServicer):
    """
    Greeter service implementation
    """
    
    def SayHello(self, request, context):
        """
        Unary RPC: Send a single greeting
        """
        return hello_pb2.HelloReply(
            message=f'Hello, {request.name}!'
        )
    
    def SayHelloStream(self, request, context):
        """
        Server streaming RPC: Send multiple greetings
        """
        for i in range(5):
            yield hello_pb2.HelloReply(
                message=f'Hello {request.name}! Message #{i+1}'
            )


def grpc_hook(server):
    """
    Register gRPC services with the server
    """
    hello_pb2_grpc.add_GreeterServicer_to_server(
        GreeterService(), server
    )


def create_grpc_server():
    """
    Create and configure the gRPC server
    """
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10),
        options=settings.GRPC_SERVER.get('options', [])
    )
    
    # Register services
    grpc_hook(server)
    
    # Enable gRPC reflection for service discovery
    # This allows clients to discover services without providing proto files
    SERVICE_NAMES = (
        'api.Greeter',  # Full service name: package.Service
        reflection.SERVICE_NAME,
    )
    reflection.enable_server_reflection(SERVICE_NAMES, server)
    
    # Add port
    server.add_insecure_port('[::]:50051')
    
    return server

