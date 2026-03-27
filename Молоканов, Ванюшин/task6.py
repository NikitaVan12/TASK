class MinMaxWordFinder:
    def __init__(self):
        self.words = []

    def add_sentence(self, sentence):
        words_in_sentence = sentence.split()
        self.words.extend(words_in_sentence)

    def shortest_words(self):
        if not self.words:
            return []

        min_length = min(len(word) for word in self.words)
        shortest = [word for word in self.words if len(word) == min_length]
        return sorted(shortest)

    def longest_words(self):
        if not self.words:
            return []

        max_length = max(len(word) for word in self.words)
        longest = list(set(word for word in self.words if len(word) == max_length))
        return sorted(longest)


finder = MinMaxWordFinder()
# finder.add_sentence('hello abc world')
# finder.add_sentence('def asdf qwert')
finder.add_sentence('hello')
finder.add_sentence('  abc     def    ')
finder.add_sentence('world')
finder.add_sentence('            abc          ')
finder.add_sentence('asdf')
finder.add_sentence('qwert')
print(' '.join(finder.shortest_words()))
print(' '.join(finder.longest_words()))
