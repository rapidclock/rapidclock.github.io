"""Count the parameters of GPT-1, GPT-2 and GPT-3 from their published shapes."""


def gpt_params(vocab: int, context: int, d: int, layers: int, tied_output: bool = True) -> int:
    embeddings = vocab * d + context * d                 # token table + position table
    attention = 4 * (d * d + d)                          # Q, K, V and output projections (+ biases)
    mlp = (d * 4 * d + 4 * d) + (4 * d * d + d)          # widen 4x, then narrow back
    norms = 2 * 2 * d                                    # two LayerNorms, each a gain and a bias
    block = attention + mlp + norms
    final_norm = 2 * d
    output = 0 if tied_output else vocab * d             # GPT reuses the token table to predict
    return embeddings + layers * block + final_norm + output


def main() -> None:
    models = [
        ("GPT-1 (2018)", 40_478, 512, 768, 12),
        ("GPT-2 small (2019)", 50_257, 1024, 768, 12),
        ("GPT-2 XL (2019)", 50_257, 1024, 1600, 48),
        ("GPT-3 davinci (2020)", 50_257, 2048, 12_288, 96),
    ]
    for name, vocab, context, d, layers in models:
        n = gpt_params(vocab, context, d, layers)
        print(f"{name:21s} layers={layers:2d} width={d:5d} context={context:4d} params={n / 1e6:9.1f}M")

    n_small = gpt_params(50_257, 1024, 768, 12)
    print(f"GPT-2 small exactly: {n_small:,}")
    print(f"share of GPT-3's parameters inside the blocks: "
          f"{1 - (50_257 + 2048) * 12_288 / gpt_params(50_257, 2048, 12_288, 96):.1%}")


if __name__ == "__main__":
    main()
