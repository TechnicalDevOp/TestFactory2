#!/bin/bash

# Test Factory Docker Build and Run Script
echo "🔧 Building Test Factory Docker image..."

# Build the Docker image
docker build -t test-factory .

if [ $? -eq 0 ]; then
    echo "✅ Docker image built successfully!"
    echo ""
    echo "🚀 Running Test Factory..."
    echo "=================================="
    
    # Run the container
    docker run --rm test-factory
    
    echo ""
    echo "=================================="
    echo "✨ Test Factory execution completed!"
else
    echo "❌ Docker build failed!"
    exit 1
fi