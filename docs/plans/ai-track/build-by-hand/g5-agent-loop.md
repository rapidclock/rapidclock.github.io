# Build it by hand: G5. Tools and agents

Program: `code/g5_agent_loop.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A working agent loop in forty lines: a model that asks for tools, a program that runs them, and a hard limit on how long it may continue.

**Before you start.** G2. Uses only Python's standard library.

## Build 1: Tools are ordinary functions

```python
TOOLS = {
    "get_weather": lambda city: {"Paris": {"temp_c": 18, "sky": "rain"}, "Cairo": {"temp_c": 31, "sky": "clear"}}[city],
    "subtract": lambda a, b: a - b,
}
```

A **tool** is a function the model may ask to have run. The model never executes anything. It writes a request; your program decides whether and how to run it.

## Build 2: A stand-in for the model

```python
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
```

So that the example runs anywhere, the "model" is a script that looks at the conversation and returns the next action: either a tool request, as structured data naming the tool and its arguments, or a final answer. A real LLM produces exactly this kind of output, having been shown descriptions of the available tools.

## Build 3: The loop

```python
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
```

Ask the model. If it gives an answer, stop. Otherwise run the requested tool, append both the request and the result to the conversation, and ask again. That loop is what the word **agent** means: a model, tools, and a program that keeps feeding results back. The model's only memory of what it has done is the growing message list. `max_steps` is not optional.

## Build 4: Run it

```python
def main() -> None:
    print(run_agent("How much warmer is Cairo than Paris right now?"))
```

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
step 1: get_weather({'city': 'Paris'}) -> {'temp_c': 18, 'sky': 'rain'}
step 2: get_weather({'city': 'Cairo'}) -> {'temp_c': 31, 'sky': 'clear'}
step 3: subtract({'a': 31, 'b': 18}) -> 13
Cairo is 13 degrees warmer than Paris, where it is raining.
```

Three tool calls, then an answer that uses all three results.

**Break it on purpose.** Change `def run_agent(question: str, max_steps: int = 8) -> str:` to `def run_agent(question: str, max_steps: int = 2) -> str:` and run it again. These lines change:

```text
Stopped: step limit reached.
```

With a budget of two steps the loop ends before the model has what it needs. That is the limit doing its job. The worse failure is the opposite one: a loop with no limit and a model that keeps calling tools.

## Take it further

- Make a tool raise an error (ask for the weather in a city that is not in the table). Catch it and return the error text as the tool result, so the model can react.
- Before running a tool, check its name and arguments against an allow-list. Which tools would you require a person to approve?
- Swap `fake_model` for a call to a real LLM API with tool definitions. The loop should not need to change.
- Log every step with its inputs and outputs. When an agent misbehaves, that trace is the only way to find out why.
