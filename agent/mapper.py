# agent/mapper.py

def map_fields(fields, profile):
    actions = []

    for field in fields:
        placeholder = (field.get("placeholder") or "").lower()

        if "user" in placeholder:
            actions.append(("type", f'input[placeholder="{field["placeholder"]}"]', profile["email"]))

        elif "password" in placeholder:
            actions.append(("type", f'input[placeholder="{field["placeholder"]}"]', profile["password"]))

    return actions