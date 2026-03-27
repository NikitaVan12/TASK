class BigBell:
    def __init__(self):
        self.sounds = ["ding", "dong"]
        self.current = 0

    def sound(self):
        print(self.sounds[self.current])
        self.current = (self.current + 1) % len(self.sounds)


bell = BigBell()
bell.sound()
bell.sound()
bell.sound()
