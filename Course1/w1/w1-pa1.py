def karatsuba(x: int, y: int) -> int:
    # Base case: single-digit numbers
    if x < 10 or y < 10:
        return x * y

    # Find the size of the largest number
    n = max(len(str(x)), len(str(y)))
    half = n // 2

    # Split the numbers
    high_x, low_x = divmod(x, 10**half)
    high_y, low_y = divmod(y, 10**half)

    # Recursive multiplications
    z0 = karatsuba(low_x, low_y)
    z2 = karatsuba(high_x, high_y)
    z1 = karatsuba(low_x + high_x, low_y + high_y) - z2 - z0

    # Combine results
    return (z2 * 10**(2*half)) + (z1 * 10**half) + z0


# Test on the given numbers
x = 3141592653589793238462643383279502884197169399375105820974944592
y = 2718281828459045235360287471352662497757247093699959574966967627

product = karatsuba(x, y)
print(product)
