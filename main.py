from tools.browser import BrowserTool
from agent.llm_brain import decide_next_action
from agent.executor import execute_action
from profile import profile
from agent.state import state

browser = BrowserTool()

# ✅ ADD YOUR WEBSITE HERE
browser.go(state["url"])

MAX_STEPS = 10

for step in range(MAX_STEPS):
    print(f"\n--- Step {step} ---")

    observation = browser.observe()
    print("Observation:", observation)

    action = decide_next_action(state, observation, profile)
    print("Action:", action)

    done = execute_action(browser, action)

    state["history"].append(action)

    if done:
        print("✅ Task completed")
        browser.close()
        break

input("Press Enter to exit...")
