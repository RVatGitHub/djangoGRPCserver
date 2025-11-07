# Django gRPC Server

A Django server with gRPC support for building high-performance microservices.

## Features

- Django 4.2+ integration
- gRPC service implementation
- Example Greeter service with unary and streaming RPCs
- Easy to extend with new services

## Setup

### 1. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Generate proto files

First, make the script executable:
```bash
chmod +x generate_proto.sh
./generate_proto.sh
```

Or manually:
```bash
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. api/proto/hello.proto
```

### 4. Run Django migrations

```bash
python manage.py migrate
```

### 5. Start the gRPC server

```bash
python run_grpc_server.py
```

The server will start on port `50051`.

### 6. Expose server with Ngrok (for mobile testing)

To expose your local gRPC server to the internet (useful for testing with mobile devices):

**Install Ngrok globally:**
```bash
npm install -g ngrok
```

**In a different terminal, expose the gRPC server:**
```bash
ngrok http --app-protocol=http2 50051
```

Ngrok will provide you with a public URL (e.g., `https://xxxx.ngrok-free.app`) that you can use to connect from your mobile app or external clients.

## Project Structure

```
django_grpc_server/
├── api/                    # API app
│   ├── proto/             # Proto file definitions
│   │   └── hello.proto
│   ├── services.py        # gRPC service implementations
│   └── ...
├── django_grpc_server/    # Main Django project
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── manage.py
├── requirements.txt
├── run_grpc_server.py     # Script to run gRPC server
└── generate_proto.sh      # Script to generate proto files
```

## Adding New gRPC Services

1. **Define your proto file** in `api/proto/your_service.proto`

2. **Generate Python code**:
   ```bash
   python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. api/proto/your_service.proto
   ```

3. **Implement the service** in `api/services.py`:
   ```python
   class YourService(Service):
       def YourMethod(self, request, context):
           return your_pb2.YourReply(...)
   ```

4. **Register the service** in `grpc_hook()` function in `api/services.py`:
   ```python
   your_pb2_grpc.add_YourServiceServicer_to_server(
       YourService(), server
   )
   ```

## Testing the gRPC Server

You can test the server using `grpcurl`:

```bash
# Install grpcurl if needed
# macOS: brew install grpcurl
# Linux: https://github.com/fullstorydev/grpcurl/releases

# List services
grpcurl -plaintext localhost:50051 list

# Call SayHello
grpcurl -plaintext -d '{"name": "World"}' localhost:50051 api.Greeter/SayHello

# Call SayHelloStream
grpcurl -plaintext -d '{"name": "World"}' localhost:50051 api.Greeter/SayHelloStream
```

Or create a Python client:

```python
import grpc
from api.proto import hello_pb2, hello_pb2_grpc

channel = grpc.insecure_channel('localhost:50051')
stub = hello_pb2_grpc.GreeterStub(channel)

# Unary call
response = stub.SayHello(hello_pb2.HelloRequest(name='World'))
print(response.message)

# Streaming call
responses = stub.SayHelloStream(hello_pb2.HelloRequest(name='World'))
for response in responses:
    print(response.message)
```

## Development

- Django admin is available at `/admin/`
- Make sure to regenerate proto files after modifying `.proto` files
- The gRPC server runs independently from Django's development server

## Production Considerations

- Change `SECRET_KEY` in `settings.py`
- Set `DEBUG = False`
- Configure proper `ALLOWED_HOSTS`
- Use secure gRPC channels (TLS) in production
- Set up proper logging and monitoring
- Use a process manager like systemd or supervisor


