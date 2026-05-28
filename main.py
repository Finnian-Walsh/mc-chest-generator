from container import (
    make_item,
    make_container_item,
    make_container_object,
    enchanted_components,
)

if __name__ == "__main__":
    gear_shulker_items = [
        make_item(
            "minecraft:netherite_helmet",
            enchanted_components(
                unbreakable=True,
                vanishing_curse=1,
                protection=6,
                aqua_affinity=1,
                respiration=10,
            ),
        ),
        make_item(
            "minecraft:netherite_chestplate",
            enchanted_components(unbreakable=True, vanishing_curse=1, protection=6),
        ),
        make_item(
            "minecraft:netherite_leggings",
            enchanted_components(
                unbreakable=True, vanishing_curse=1, protection=6, swift_sneak=4
            ),
        ),
        make_item(
            "minecraft:netherite_boots",
            enchanted_components(
                unbreakable=True,
                vanishing_curse=1,
                protection=6,
                feather_falling=10,
                depth_strider=4,
            ),
        ),
        make_item(
            "minecraft:elytra",
            enchanted_components(unbreakable=True, vanishing_curse=1),
        ),
        make_item(
            "minecraft:netherite_sword",
            enchanted_components(
                unbreakable=True,
                vanishing_curse=1,
                sharpness=10,
                knockback=2,
                fire_aspect=2,
                looting=3,
            ),
        ),
        make_item(
            "minecraft:netherite_pickaxe",
            enchanted_components(
                unbreakable=True, vanishing_curse=1, efficiency=10, fortune=10
            ),
        ),
        make_item(
            "minecraft:netherite_spear",
            enchanted_components(
                unbreakable=True,
                vanishing_curse=1,
                sharpness=5,
                knockback=2,
                fire_aspect=2,
                looting=3,
                lunge=4,
            ),
        ),
        make_item(
            "minecraft:mace",
            enchanted_components(
                unbreakable=True,
                vanishing_curse=1,
                density=6,
                breach=5,
                wind_burst=3,
            ),
        ),
        make_item(
            "minecraft:trident",
            enchanted_components(
                unbreakable=True,
                vanishing_curse=1,
                riptide=4,
                impaling=10,
            ),
        ),
        make_item(
            "minecraft:enchanted_golden_apple",
            enchanted_components(vanishing_curse=1),
            64,
        ),
        make_item(
            "minecraft:golden_carrot",
            {},
            64,
        ),
    ] + [make_item("totem_of_undying")] * 10

    gear_shulker = make_container_item(
        dict(enumerate(gear_shulker_items)),
        "minecraft:blue_shulker_box",
    )

    secondary_chest = make_container_item(
        dict(enumerate([gear_shulker] * 9 + [])), count=64
    )

    main_chest = make_container_object(dict(enumerate([secondary_chest] * 27)))

    print(f"give @a {main_chest} 64")
