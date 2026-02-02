class Tank:
    def __init__(self, capacity):
        self.capacity = capacity
        self.level = capacity * 0.8

class Consumer:
    def __init__(self, name, base_demand):
        self.name = name
        self.base_demand = base_demand

    def demand(self, hour):
        if hour in [7,8,9,18,19,20]:
            return self.base_demand * 1.5
        return self.base_demand
