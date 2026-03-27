class OddEvenSeparator:
    def __init__(self):
        self.even_numbers = []
        self.odd_numbers = []

    def add_number(self, num):
        if num % 2 == 0:
            self.even_numbers.append(num)
        else:
            self.odd_numbers.append(num)

    def even(self):
        return self.even_numbers

    def odd(self):
        return self.odd_numbers


separator = OddEvenSeparator()
separator.add_number(1)
separator.add_number(5)
separator.add_number(6)
separator.add_number(8)
separator.add_number(3)
print(' '.join(map(str, separator.even())))
print(' '.join(map(str, separator.odd())))
