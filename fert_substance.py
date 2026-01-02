clear()
change_hat(Hats.Purple_Hat)

while True:
    #plant(Entities.Tree)
    
    while num_items(Items.Fertilizer) <= 0:
        pass
    use_item(Items.Fertilizer)
    
    while not can_harvest():
        pass
    harvest()
