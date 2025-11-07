#!/usr/bin/env python
"""
Simple test client for the gRPC server
"""
import grpc
from api.proto import hello_pb2, hello_pb2_grpc


def test_unary_call():
    """Test unary RPC call"""
    channel = grpc.insecure_channel('localhost:50051')
    stub = hello_pb2_grpc.GreeterStub(channel)
    
    try:
        response = stub.SayHello(hello_pb2.HelloRequest(name='World'))
        print(f"Unary Response: {response.message}")
    except grpc.RpcError as e:
        print(f"Error: {e.code()} - {e.details()}")
    finally:
        channel.close()


def test_streaming_call():
    """Test streaming RPC call"""
    channel = grpc.insecure_channel('localhost:50051')
    stub = hello_pb2_grpc.GreeterStub(channel)
    
    try:
        print("\nStreaming Responses:")
        responses = stub.SayHelloStream(hello_pb2.HelloRequest(name='World'))
        for response in responses:
            print(f"  - {response.message}")
    except grpc.RpcError as e:
        print(f"Error: {e.code()} - {e.details()}")
    finally:
        channel.close()


if __name__ == '__main__':
    print("Testing gRPC server...")
    print("=" * 50)
    
    test_unary_call()
    test_streaming_call()
    
    print("=" * 50)
    print("Tests completed!")


