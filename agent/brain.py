# agent/brain.py
def decide_action(state):
    instruction = state["task"]

    if "login" in instruction:
        return [
        ("type", 'input[placeholder="Username"]', "your_email"),
        ("type", 'input[placeholder="Password"]', "your_password"),
        ("click", 'button:has-text("Login")')
        ]

    return []