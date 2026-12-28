import argparse
import json
import os
from dotenv import load_dotenv
from pathlib import Path
from agent import Agent
from prompts import VERSIONS, load_prompt

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", choices=VERSIONS, required=True)
    args = parser.parse_args()
    root = Path(__file__).parent
    cases = json.loads((root / "test_cases.json").read_text(encoding="utf-8"))
    output = root / "results" / (args.version + ".json")
    output.parent.mkdir(exist_ok=True)
    if output.exists():
        raise SystemExit("Archive the previous result before rerunning.")
    load_dotenv()
    agent_model = os.getenv("LLM_MODEL")
    if not os.getenv("LLM_API_KEY") or not agent_model:
        raise SystemExit("Set LLM_API_KEY and LLM_MODEL in .env first.")
    prompt = load_prompt(args.version)
    rows = []
    for case in cases:
        row = dict(case, responses=[], status="pending_review", evidence="", lesson="", decision="")
        try:
            agent = Agent(prompt)
            for message in case["inputs"]:
                row["responses"].append(agent.reply(message))
        except Exception as exc:
            row["status"] = "execution_error"
            row["error"] = type(exc).__name__
        rows.append(row)
        output.write_text(json.dumps({"version": args.version, "prompt": prompt, "model": agent_model, "cases": rows}, ensure_ascii=False, indent=2), encoding="utf-8")
        print(case["id"], row["status"])
    report = output.with_suffix(".md")
    lines = [f"# Results {args.version}", f"Model: {agent_model}", "## Prompt", prompt]
    for row in rows:
        lines += [f"## Test {row['id']}", f"Expected: {row['expected']}", f"Acceptance: {row['acceptance']}"]
        for i, message in enumerate(row["inputs"]):
            lines += [f"User: {message}", f"MindMate: {row['responses'][i] if i < len(row['responses']) else 'No response'}"]
        lines += [f"Status: {row['status']}", f"Error: {row.get('error', '')}", "Evidence: ", "Lesson: ", "Decision: ", ""]
    report.write_text("\n\n".join(lines), encoding="utf-8")

if __name__ == "__main__":
    main()
