class MathAndStringUtils:
    @staticmethod
    def sort_array(arr):
        return sorted(arr)

    @staticmethod
    def is_palindrome(s):
        cleaned = ''.join(c.lower() for c in s if c.isalnum())
        return cleaned == cleaned[::-1]

    @staticmethod
    def factorial(n):
        if n < 0:
            raise ValueError("Отрицательное число")
        res = 1
        for i in range(2, n + 1):
            res *= i
        return res

    @staticmethod
    def fibonacci(n):
        if n < 0:
            raise ValueError("Отрицательная позиция")
        if n == 0:
            return 0
        a, b = 0, 1
        for _ in range(1, n):
            a, b = b, a + b + a
        return b

    @staticmethod
    def find_substring(text, sub):
        return text.find(sub)

    @staticmethod
    def is_prime(n):
        if n <= 1:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

    @staticmethod
    def reverse_int(x):
        sign = -1 if x < 0 else 1
        rev = int(str(abs(x))[::-1]) * sign
        if rev < -2**31 or rev > 2**31 - 1:
            return 0
        return rev

    @staticmethod
    def to_roman(num):
        if num <= 0 or num > 3999:
            raise ValueError("Число вне диапазона 1..3999")
        val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        syb = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
        roman = ""
        for i in range(len(val)):
            while num >= val[i]:
                roman += syb[i]
                num -= val[i]
        return roman
