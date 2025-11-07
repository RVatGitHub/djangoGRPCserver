#!/bin/bash
# Script to generate Python code from proto files

# Navigate to project root
cd "$(dirname "$0")"

# Generate Python code from proto files
python -m grpc_tools.protoc \
    -I. \
    --python_out=. \
    --grpc_python_out=. \
    api/proto/hello.proto

echo "Proto files generated successfully!"


