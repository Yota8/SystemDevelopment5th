"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_add_boundary_values(self):
        """Test adding at exact minimum and maximum valid boundaries."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        assert calc.add(1000000, 0) == 1000000
        assert calc.add(0, 1000000) == 1000000
        assert calc.add(-1000000, 0) == -1000000
        assert calc.add(0, -1000000) == -1000000

    def test_add_out_of_range_raises_exception(self):
        """Test adding values outside valid range raises InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException, match="Input value out of range"):
            calc.add(1000001, 1)
        with pytest.raises(InvalidInputException, match="Input value out of range"):
            calc.add(1, 1000001)
        with pytest.raises(InvalidInputException, match="Input value out of range"):
            calc.add(-1000001, 1)
        with pytest.raises(InvalidInputException, match="Input value out of range"):
            calc.add(1, -1000001)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 10
        b = 3
        expected = 7

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    def test_subtract_negative_numbers(self):
        """Test subtracting two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -2

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    def test_subtract_resulting_in_negative(self):
        """Test subtracting a larger number from a smaller number."""
        # Arrange
        calc = Calculator()
        a = 3
        b = 10
        expected = -7

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    def test_subtract_with_zero(self):
        """Test subtracting zero and from zero."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        assert calc.subtract(5, 0) == 5
        assert calc.subtract(0, 5) == -5

    def test_subtract_floats(self):
        """Test subtracting floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 5.5
        b = 2.2
        expected = 3.3

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_subtract_boundary_values(self):
        """Test subtracting at exact valid boundary values."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        assert calc.subtract(1000000, 0) == 1000000
        assert calc.subtract(-1000000, 0) == -1000000
        assert calc.subtract(0, 1000000) == -1000000
        assert calc.subtract(0, -1000000) == 1000000

    def test_subtract_out_of_range_raises_exception(self):
        """Test subtracting values outside valid range raises InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.subtract(1000001, 0)
        with pytest.raises(InvalidInputException):
            calc.subtract(0, 1000001)
        with pytest.raises(InvalidInputException):
            calc.subtract(-1000001, 0)
        with pytest.raises(InvalidInputException):
            calc.subtract(0, -1000001)


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 4
        b = 5
        expected = 20

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    def test_multiply_negative_numbers(self):
        """Test multiplying two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -4
        b = -5
        expected = 20

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    def test_multiply_positive_and_negative(self):
        """Test multiplying positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 4
        b = -5
        expected = -20

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    def test_multiply_by_zero(self):
        """Test multiplying with zero."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        assert calc.multiply(5, 0) == 0
        assert calc.multiply(0, 5) == 0

    def test_multiply_floats(self):
        """Test multiplying floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 4.0
        expected = 10.0

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_multiply_boundary_values(self):
        """Test multiplying at exact valid boundary values."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        assert calc.multiply(1000000, 1) == 1000000
        assert calc.multiply(-1000000, 1) == -1000000
        assert calc.multiply(1, 1000000) == 1000000
        assert calc.multiply(1, -1000000) == -1000000

    def test_multiply_out_of_range_raises_exception(self):
        """Test multiplying values outside valid range raises InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.multiply(1000001, 2)
        with pytest.raises(InvalidInputException):
            calc.multiply(2, 1000001)
        with pytest.raises(InvalidInputException):
            calc.multiply(-1000001, 2)
        with pytest.raises(InvalidInputException):
            calc.multiply(2, -1000001)


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 10
        b = 2
        expected = 5.0

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    def test_divide_non_integer_result(self):
        """Test dividing numbers that produce a float result."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 2
        expected = 2.5

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_divide_by_one(self):
        """Test dividing by one."""
        # Arrange
        calc = Calculator()
        a = 7
        b = 1
        expected = 7.0

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    def test_divide_negative_numbers(self):
        """Test dividing negative numbers."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        assert calc.divide(-10, 2) == -5.0
        assert calc.divide(10, -2) == -5.0
        assert calc.divide(-10, -2) == 5.0

    def test_divide_zero_numerator(self):
        """Test dividing zero by a non-zero number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 0.0

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    def test_divide_by_zero_raises_value_error(self):
        """Test dividing by zero raises ValueError."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calc.divide(10, 0)

    def test_divide_boundary_values(self):
        """Test dividing at exact valid boundary values."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        assert calc.divide(1000000, 1) == 1000000.0
        assert calc.divide(-1000000, 1) == -1000000.0
        assert calc.divide(1000000, 1000000) == 1.0
        assert calc.divide(1000000, -1000000) == -1.0

    def test_divide_out_of_range_raises_exception(self):
        """Test dividing values outside valid range raises InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.divide(1000001, 2)
        with pytest.raises(InvalidInputException):
            calc.divide(2, 1000001)
        with pytest.raises(InvalidInputException):
            calc.divide(-1000001, 2)
        with pytest.raises(InvalidInputException):
            calc.divide(2, -1000001)
