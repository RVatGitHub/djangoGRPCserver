#!/usr/bin/env python
"""
Script to run the gRPC server
"""
import os
import sys
import django

# Setup Django
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_grpc_server.settings')
django.setup()

from api.services import create_grpc_server
import signal


def signal_handler(sig, frame):
    """Handle shutdown signals"""
    print('\nShutting down gRPC server...')
    server.stop(0)
    sys.exit(0)


if __name__ == '__main__':
    # Create and start server
    server = create_grpc_server()
    server.start()
    
    print('gRPC server started on [::]:50051')
    print('Press Ctrl+C to stop the server')
    
    # Register signal handlers
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        signal_handler(None, None)


