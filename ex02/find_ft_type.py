def all_thing_is_obj(object: any) -> int:
    if object.__class__.__name__ in ["list", "tuple", "set", "dict"]:
        print(f"{object.__class__.__name__.capitalize()} : {object.__class__}")
    elif object.__class__.__name__ == "str":
        print(f"{object} is in the kitchen : {object.__class__}")
    else:
        print("Type not found")
    return 42
