# agent/executor.py
def run_actions(browser, actions):
    for action in actions:
        name, *args = action
        getattr(browser, name)(*args)

# agent/executor.py

def execute_action(browser, action):
    act = action["action"]

    if act == "type":
        browser.type(action["selector"], action["value"])

    elif act == "click":
        browser.click(action["selector"])

    elif act == "done":
        return True

    return False