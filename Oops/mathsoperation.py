"""You are tasked with designing a Python class MathOperations to perform advanced mathematical operations on a list of integers. 
The class should include the following methods:

- square_and_sort(numbers): Computes the square of each number in the list and returns them in sorted order.
= reverse_and_multiply(numbers): Reverses the order of numbers in the list and multiplies each number by its index position.
- ind_second_largest(numbers): Finds and returns the second largest number in the list.
- product_of_odd_numbers(numbers): Computes the product of all odd numbers in the list.

Note: Do not write code to take input or to call or print the output; the same is implemented in the backend."""

# Solution

class MathOperations:
    @staticmethod
    def square_and_sort(numbers):
        return sorted([x*x for x in numbers])

    @staticmethod
    def reverse_and_multiply(numbers):
        numbers = numbers[::-1]
        numbers = [i * n for i ,n in enumerate(numbers)]
        return numbers

    @staticmethod
    def find_second_largest(numbers):
        return sorted(set(numbers))[-2]

    @staticmethod
    def product_of_odd_numbers(numbers):
        product = 1
        for i in numbers:
            if i % 2 != 0:
                product *= i
        return product
