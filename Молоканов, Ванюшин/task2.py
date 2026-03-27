class StepCounter:
    def __init__(self):
        self.steps = 0

    def add_steps(self, n):
        self.steps += n

    def get_steps(self):
        return self.steps

    def reset(self):
        self.steps = 0


pedometer = StepCounter()
pedometer.add_steps(500)
pedometer.add_steps(600)
print(pedometer.get_steps())

