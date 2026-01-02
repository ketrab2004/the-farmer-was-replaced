to_entity = {
    Items.Hay: [Entities.Grass],
    Items.Wood: [Entities.Bush, Entities.Tree],
    Items.Carrot: [Entities.Carrot],
    Items.Pumpkin: [Entities.Pumpkin],
    Items.Cactus: [Entities.Cactus],
    Items.Bone: [Entities.Apple],
    Items.Power: [Entities.Sunflower],
    Items.Gold: [Entities.Bush]
}

from_entity = {
    Entities.Grass: Items.Hay,
    Entities.Bush: Items.Wood,
    Entities.Tree: Items.Wood,
    Entities.Carrot: Items.Carrot,
    Entities.Pumpkin: Items.Pumpkin,
    Entities.Cactus: Items.Cactus,
    Entities.Apple: Items.Bone,
    Entities.Sunflower: Items.Power,
    Entities.Treasure: Items.Gold
}
