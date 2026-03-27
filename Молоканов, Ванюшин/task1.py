class SmartLamp:
    def __init__(self):
        self.modes = ["off", "white", "color"]
        self.current = 0

    def switch(self):
        self.current = (self.current + 1) % len(self.modes)

    def current_state(self):
        print(self.modes[self.current])


lamp = SmartLamp()
lamp.current_state()
lamp.switch()
lamp.current_state()
lamp.switch()
lamp.current_state()
lamp.switch()
lamp.current_state()
