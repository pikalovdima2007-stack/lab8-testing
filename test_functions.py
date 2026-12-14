import unittest
from functions import MathAndStringUtils as Utils

class TestUtils(unittest.TestCase):
    # 1.1 Сортировка
    def test_sort_array(self):
        self.assertEqual(Utils.sort_array([3, 1, 2]), [1, 2, 3])
        self.assertEqual(Utils.sort_array([]), [])
        self.assertEqual(Utils.sort_array([-5, 0, -10]), [-10, -5, 0])
        self.assertEqual(Utils.sort_array([1, 1, 1]), [1, 1, 1])

    # 1.2 Палиндром
    def test_is_palindrome(self):
        self.assertTrue(Utils.is_palindrome("А роза упала на лапу Азора"))
        self.assertTrue(Utils.is_palindrome("level"))
        self.assertFalse(Utils.is_palindrome("hello"))
        self.assertTrue(Utils.is_palindrome(""))

    # 1.3 Факториал
    def test_factorial(self):
        self.assertEqual(Utils.factorial(0), 1)
        self.assertEqual(Utils.factorial(1), 1)
        self.assertEqual(Utils.factorial(5), 120)
        with self.assertRaises(ValueError):
            Utils.factorial(-3)

    # 1.4 Фибоначчи
    def test_fibonacci(self):
        self.assertEqual(Utils.fibonacci(0), 0)
        self.assertEqual(Utils.fibonacci(1), 1)
        self.assertEqual(Utils.fibonacci(6), 8)
        with self.assertRaises(ValueError):
            Utils.fibonacci(-1)

    # 1.5 Поиск подстроки
    def test_find_substring(self):
        self.assertEqual(Utils.find_substring("hello world", "world"), 6)
        self.assertEqual(Utils.find_substring("hello", "xyz"), -1)
        self.assertEqual(Utils.find_substring("abc", ""), 0)
        self.assertEqual(Utils.find_substring("", "a"), -1)

    # 1.6 Простое число
    def test_is_prime(self):
        self.assertFalse(Utils.is_prime(1))
        self.assertTrue(Utils.is_prime(2))
        self.assertTrue(Utils.is_prime(17))
        self.assertFalse(Utils.is_prime(15))

    # 1.7 Реверс 32-битного числа
    def test_reverse_int(self):
        self.assertEqual(Utils.reverse_int(123), 321)
        self.assertEqual(Utils.reverse_int(-120), -21)
        self.assertEqual(Utils.reverse_int(0), 0)
        self.assertEqual(Utils.reverse_int(1534236469), 0)

    # 1.8 Римские цифры
    def test_to_roman(self):
        self.assertEqual(Utils.to_roman(3), "III")
        self.assertEqual(Utils.to_roman(58), "LVIII")
        self.assertEqual(Utils.to_roman(1994), "MCMXCIV")
        with self.assertRaises(ValueError):
            Utils.to_roman(0)

if __name__ == "__main__":
    unittest.main()
