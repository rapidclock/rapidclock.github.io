"""Two pieces of turning a text predictor into an assistant: the chat format and a reward model's loss."""
import numpy as np


def render(messages: list[dict[str, str]]) -> str:
    """A chat is flattened into one string with role markers; the model just continues it."""
    parts = [f"<|{m['role']}|>\n{m['content']}<|end|>\n" for m in messages]
    return "".join(parts) + "<|assistant|>\n"            # the cue: your turn


def preference_loss(reward_chosen: float, reward_rejected: float) -> float:
    """A human preferred answer A over B. The reward model is wrong to the
    degree it fails to score A above B (Bradley-Terry / logistic loss)."""
    return float(-np.log(1 / (1 + np.exp(-(reward_chosen - reward_rejected)))))


def main() -> None:
    chat = [
        {"role": "system", "content": "You are a concise assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ]
    print(render(chat))

    print("reward model's loss on one human comparison:")
    for chosen, rejected in ((2.0, -1.0), (0.0, 0.0), (-1.0, 2.0)):
        print(f"  scores chosen={chosen:+.1f} rejected={rejected:+.1f} loss={preference_loss(chosen, rejected):.3f}")


if __name__ == "__main__":
    main()
