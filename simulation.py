import simpy
import json
from config import *
from models import *

def water_simulation(env, tank, consumers, log):
    while True:
        hour = env.now % 24
        total_demand = sum(c.demand(hour) for c in consumers)

        tank.level -= total_demand
        tank.level -= LEAK_RATE

        if tank.level < 0:
            tank.level = 0

        log.append({
            "hour": env.now,
            "water_level": tank.level,
            "demand": total_demand
        })

        yield env.timeout(1)

def run_simulation():   # 🔴 THIS WAS MISSING / MISNAMED
    env = simpy.Environment()
    tank = Tank(TANK_CAPACITY)
    consumers = [
        Consumer("Hostel A", 120),
        Consumer("Hostel B", 100),
        Consumer("Mess", 200)
    ]

    log = []
    env.process(water_simulation(env, tank, consumers, log))
    env.run(until=SIM_TIME)

    return log
