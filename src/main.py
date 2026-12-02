from .services.calculator import (
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers
)

from .utils.logger import log_message


def main():

    log_message("Application started")

    a = 20
    b = 10

    print("Addition:", add_numbers(a, b))

    print("Subtraction:", subtract_numbers(a, b))

    print("Multiplication:", multiply_numbers(a, b))

    print("Division:", divide_numbers(a, b))

    log_message("Application completed")


if __name__ == "__main__":
    main()