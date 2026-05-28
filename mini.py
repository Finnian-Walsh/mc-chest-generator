from container import make_item, make_container_object, enchanted_components

if __name__ == "__main__":
    shulker_items = [
        make_item(
            "minecraft:netherite_sword",
            enchanted_components(unbreakable=True, sharpness=255),
        ),
    ]

    shulker = make_container_object(
        dict(enumerate(shulker_items)),
        "minecraft:shulker_box",
    )

    print(shulker)
