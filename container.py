Components = dict[str, str | int]


def make_item(id: str, components: Components = {}, count: int = 1):
    return (
        "{"
        f'id:"{id}",'
        f"count:{count},"
        f"components:{{{','.join(f'"{key}":{value}' for key, value in components.items())}}}"
        "}"
    )


def make_container_component(items: dict[int, str] = {}) -> str:
    return (
        f"[{','.join(f'{{slot:{slot},item:{item}}}' for slot, item in items.items())}]"
    )


def make_container_item(
    items: dict[int, str] = {},
    id: str = "minecraft:chest",
    other_components: Components | None = None,
    count: int = 1,
):
    components = Components() if other_components is None else other_components
    components["minecraft:container"] = make_container_component(items)

    return make_item(
        id=id,
        count=count,
        components=components,
    )


def make_container_object(
    items: dict[int, str] = {},
    id: str = "minecraft:chest",
    other_components: Components | None = None,
):
    components = Components() if other_components is None else other_components
    components["minecraft:container"] = make_container_component(items)

    return f"{id}[{','.join(f'{key}={value}' for key, value in components.items())}]"


def enchanted_components(unbreakable: bool = False, **enchantments: int) -> Components:
    components = {}

    if unbreakable:
        components["unbreakable"] = "{}"

    components["enchantments"] = (
        f"{{{','.join(f'{name}:{level}' for name, level in enchantments.items())}}}"
    )

    return components
