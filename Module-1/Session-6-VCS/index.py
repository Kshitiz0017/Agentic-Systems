def print_even_numbers(numbers):
    """
    Print all even numbers from a given list
    """
    even_numbers = [num for num in numbers if num % 2 == 0]
    print(" ".join(map(str, even_numbers)))

# Example usage
if __name__ == "__main__":
    # You can modify this list as needed
    sample_list = [1, 2, 3, 4, 5, 6]
    print_even_numbers(sample_list)