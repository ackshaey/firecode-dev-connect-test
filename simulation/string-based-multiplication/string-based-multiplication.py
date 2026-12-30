# String-Based Multiplication (Simulation, Medium)
# https://firecode.io/problems/py/string-based-multiplication?ref=gh

class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        cells = [0] * (len(num1) + len(num2))
        for i in range(len(num1)):
            for j in range(len(num2)):
                cells[i + j + 1] += int(num1[i]) * int(num2[j])
        for i in range(len(cells) - 1, 0, -1):
            cells[i - 1] += cells[i] // 10
            cells[i] %= 10
        if cells[0] == 0:
            cells = cells[1:]
        return "".join(str(digit) for digit in cells)
