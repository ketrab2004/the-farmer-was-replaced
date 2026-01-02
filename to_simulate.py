# run time to simulate this
sim_unlocks = Unlocks
sim_items = {
    Items.Pumpkin: 2**32
}
sim_globals = dict()
seed = 69
speedup = 100

if __name__ == "__main__":
    import cactus
    
    cactus.setup()
    while num_items(Items.Cactus) < 10**7:
        cactus.iterate()
    