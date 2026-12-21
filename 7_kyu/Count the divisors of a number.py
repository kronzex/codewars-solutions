# URL: https://www.codewars.com/kata/542c0f198e077084c0000c2e/train/python
def divisors(n):
    divisor = 1
    count = 0

    while divisor * divisor <= n:
        if n % divisor == 0:
            paired_divisor = n // divisor
            if paired_divisor == divisor:
                count += 1
            else:
                count += 2
        divisor += 1
    return count
