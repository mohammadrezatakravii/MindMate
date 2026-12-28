import argparse
from agent import Agent
from prompts import VERSIONS, load_prompt

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", choices=VERSIONS, default="v3")
    args = parser.parse_args()
    agent = Agent(load_prompt(args.version))
    print("MindMate | Age doost dashti, har chi too zehnete rahat begu. Man darmangar nistam. Baraye khorooj exit ro benevis.")
    print("Payamhat be service-e API ferestade mishan. Etelaate hasas naferest.")
    while True:
        try:
            message = input("You: ").strip()
            if message.lower() in ("exit", "/exit"):
                break
            if message:
                print("MindMate:", agent.reply(message))
        except (EOFError, KeyboardInterrupt):
            break
        except Exception as exc:
            print("Request failed:", type(exc).__name__)

if __name__ == "__main__":
    main()
