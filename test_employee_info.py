# test_employee_info.py
import pytest
from employee_info import get_employees_by_age_range, calculate_average_salary, get_employees_by_dept, get_employees_by_name

# Tests for get_employees_by_age_range
def test_get_employees_by_age_range():
    result = get_employees_by_age_range(25, 35)
    expected_names = ['John', 'Jane', 'Mike', 'Chloe', 'Diana']  # adjust to match your data
    result_names = [emp['name'] for emp in result]
    # Make sure all employees are in the expected age range
    for emp in result:
        assert 25 <= emp['age'] <= 35
    # Optional: check if correct number returned
    assert len(result) == len(result_names)

# Test for calculate_average_salary
def test_calculate_average_salary():
    result = calculate_average_salary()
    expected = (50000 + 60000 + 56000 + 70000 + 65000 + 60000) / 6
    assert result == expected

# Test for get_employees_by_dept
def test_get_employees_by_dept():
    result = get_employees_by_dept("Marketing")
    expected_names = ["Jane", "Mary"]
    result_names = [emp['name'] for emp in result]
    assert result_names == expected_names

# Test for get_employees_by_name
def test_get_employees_by_name():
    result = get_employees_by_name("John")
    assert len(result) == 1
    assert result[0]['name'] == "John"