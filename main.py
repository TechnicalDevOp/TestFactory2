#!/usr/bin/env python3
"""
Simple Test Factory - A basic test runner that generates random test results
"""

import random
import uuid
from datetime import datetime
from dataclasses import dataclass
from typing import List, Callable
from enum import Enum


class TestResult(Enum):
    PASSED = "PASSED"
    FAILED = "FAILED"


@dataclass
class TestCase:
    """Represents a single test case"""
    name: str
    description: str
    test_function: Callable[[], bool]
    
    
@dataclass
class TestExecutionResult:
    """Represents the result of a test execution"""
    test_id: str
    test_name: str
    description: str
    result: TestResult
    execution_time: str
    error_message: str = None


class TestFactory:
    """Simple test factory that runs tests and generates results"""
    
    def __init__(self):
        self.test_cases: List[TestCase] = []
        
    def add_test(self, name: str, description: str, test_function: Callable[[], bool]):
        """Add a test case to the factory"""
        self.test_cases.append(TestCase(name, description, test_function))
        
    def run_single_test(self) -> TestExecutionResult:
        """Run a single random test and return result with random test ID"""
        if not self.test_cases:
            raise ValueError("No test cases available to run")
            
        
        test_case = random.choice(self.test_cases)
        test_id = str(uuid.uuid4())[:8] 
        execution_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        try:
            passed = test_case.test_function()
            result = TestResult.PASSED if passed else TestResult.FAILED
            error_message = None
        except Exception as e:
            result = TestResult.FAILED
            error_message = str(e)
            
        return TestExecutionResult(
            test_id=test_id,
            test_name=test_case.name,
            description=test_case.description,
            result=result,
            execution_time=execution_time,
            error_message=error_message
        )
    
    def print_result(self, result: TestExecutionResult):
        """Print a single test result in a formatted way"""
        print("=" * 80)
        print("TEST FACTORY RESULT")
        print("=" * 80)
        
        status_symbol = "✅" if result.result == TestResult.PASSED else "❌"
        print(f"\n{status_symbol} Test ID: {result.test_id}")
        print(f"   Name: {result.test_name}")
        print(f"   Description: {result.description}")
        print(f"   Result: {result.result.value}")
        print(f"   Executed: {result.execution_time}")
        
        if result.error_message:
            print(f"   Error: {result.error_message}")
            
        print("\n" + "=" * 80)


# Sample test functions that return random results
def test_basic_math():
    """Test basic mathematical operations - randomly passes or fails"""
    return random.choice([True, False])


def test_string_operations():
    """Test string operations - randomly passes or fails"""
    return random.choice([True, False])


def test_list_operations():
    """Test list operations - randomly passes or fails"""
    return random.choice([True, False])


def test_always_pass():
    """A test that always passes"""
    return True


def test_always_fail():
    """A test that always fails"""
    return False


def test_with_exception():
    """A test that randomly throws an exception"""
    if random.choice([True, False]):
        raise ValueError("Random test exception occurred!")
    return True


def main():
    """Main function to run the test factory"""
    # Create test factory instance
    factory = TestFactory()
    
    # Add test cases
    factory.add_test("Basic Math Test", "Tests basic mathematical operations", test_basic_math)
    factory.add_test("String Operations Test", "Tests string manipulation functions", test_string_operations)
    factory.add_test("List Operations Test", "Tests list manipulation functions", test_list_operations)
    factory.add_test("Always Pass Test", "A test designed to always pass", test_always_pass)
    factory.add_test("Always Fail Test", "A test designed to always fail", test_always_fail)
    factory.add_test("Exception Test", "A test that may throw exceptions", test_with_exception)
    
    # Run a single random test and display result
    result = factory.run_single_test()
    factory.print_result(result)
    
    return result


if __name__ == "__main__":
    main()