# Test Factory

A simple Python project that generates test results with randomly generated test IDs.

## Overview

This project creates a basic test runner that:

- Executes a set of predefined test cases
- Generates unique test IDs for each test run
- Returns test results (PASSED/FAILED)
- Provides detailed execution information

## Features

- **Random Test Results**: Some tests randomly pass or fail to simulate real testing scenarios
- **Unique Test IDs**: Each test execution gets a unique 8-character ID
- **Exception Handling**: Captures and reports test exceptions
- **Formatted Output**: Clean, readable test result display
- **Test Summary**: Shows total passed/failed counts

## Usage

### Option 1: Direct Python Execution

Simply run the main script:

```bash
python main.py
```

### Option 2: Docker (Recommended)

#### Quick Start with Script

The easiest way to run with Docker:

```bash
./run.sh
```

#### Manual Docker Commands

Build and run manually:

```bash
# Build the Docker image
docker build -t test-factory .

# Run the container
docker run --rm test-factory
```

#### Using Docker Compose

Alternative method using docker-compose:

```bash
# Run with docker-compose
docker-compose up

# Run once and remove
docker-compose up --rm test-factory
```

## Test Cases Included

1. **Basic Math Test** - Randomly passes or fails
2. **String Operations Test** - Randomly passes or fails  
3. **List Operations Test** - Randomly passes or fails
4. **Always Pass Test** - Always passes (for validation)
5. **Always Fail Test** - Always fails (for validation)
6. **Exception Test** - May throw exceptions randomly

## Sample Output

```text
================================================================================
TEST FACTORY RESULTS
================================================================================

✅ Test ID: a1b2c3d4
   Name: Basic Math Test
   Description: Tests basic mathematical operations
   Result: PASSED
   Executed: 2024-10-20 14:30:15

❌ Test ID: e5f6g7h8
   Name: String Operations Test
   Description: Tests string manipulation functions
   Result: FAILED
   Executed: 2024-10-20 14:30:15

================================================================================
SUMMARY: 3 PASSED, 3 FAILED
================================================================================
```

## Project Structure

```text
TestFactory2/
├── main.py              # Main test runner script
├── README.md            # Project documentation
├── requirements.txt     # Python dependencies (empty - uses stdlib only)
├── Dockerfile           # Docker container configuration
├── docker-compose.yml   # Docker Compose configuration
├── .dockerignore        # Docker ignore patterns
└── run.sh              # Quick build and run script
```

## Requirements

- **Python**: 3.13+ (or Docker)
- **Dependencies**: None (uses Python standard library only)
- **Docker**: Optional but recommended for easy deployment
