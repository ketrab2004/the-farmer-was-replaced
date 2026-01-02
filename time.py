def measure(func):
    time = get_time()
    ticks = get_tick_count()
    func()
    ticks = get_tick_count() - ticks
    time = get_time() - time
    return ticks - 1, time

def wait_ticks(ticks):
    # starting the loop takes 1 tick
    # range() takes 1 tick
    # return takes 1 tick
    for _ in range(ticks-3):
        pass

if __name__ == "__main__":
    import to_simulate
    simulate(
        "to_simulate",
        to_simulate.sim_unlocks,
        to_simulate.sim_items,
        to_simulate.sim_globals,
        to_simulate.seed,
        to_simulate.speedup
    )
