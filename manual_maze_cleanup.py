while move(West):
    pass
if can_harvest() and get_entity_type() == Entities.Treasure:
    harvest()