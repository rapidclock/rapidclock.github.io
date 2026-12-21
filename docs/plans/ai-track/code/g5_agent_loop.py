"""The agent loop: the model asks for tools, the program runs them and feeds results back.

The "model" here is a scripted stand-in so the example runs anywhere. Swap
`fake_model` for a real LLM API call and the loop does not change.
"""
import json

TOOLS = {
    "get_weather": lambda city: {"Paris": {"temp_c": 18, "sky": "rain"}, "Cairo": {"temp_c": 31, "sky": "clear"}}[city],
    "subtract": lambda a, b: a - b,
}


def fake_model(messages: list[dict]) -> dict:
    """Stands in for an LLM: decides the next action from the conversation so far."""
    results = [m for m in messages if m["role"] == "tool"]
    if len(results) == 0:
        return {"tool": "get_weather", "args": {"city": "Paris"}}
    if len(results) == 1:
        return {"tool": "get_weather", "args": {"city": "Cairo"}}
    if len(results) == 2:
        a, b = (json.loads(r["content"])["temp_c"] for r in results)
        return {"tool": "subtract", "args": {"a": b, "b": a}}
    return {"answer": f"Cairo is {results[2]['content']} degrees warmer than Paris, where it is raining."}


def run_agent(question: str, max_steps: int = 8) -> str:
    messages = [{"role": "user", "content": question}]
    for step in range(1, max_steps + 1):                   # always cap the loop
        action = fake_model(messages)
        if "answer" in action:
            return action["answer"]
        result = TOOLS[action["tool"]](**action["args"])   # the program, not the model, runs the tool
        print(f"step {step}: {action['tool']}({action['args']}) -> {result}")
        messages.append({"role": "assistant", "content": json.dumps(action)})
        messages.append({"role": "tool", "content": json.dumps(result)})
    return "Stopped: step limit reached."


def main() -> None:
    print(run_agent("How much warmer is Cairo than Paris right now?"))


if __name__ == "__main__":
    main()
