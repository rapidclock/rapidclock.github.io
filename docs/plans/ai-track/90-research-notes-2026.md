# Research notes: the field in December 2026

What the web research for section 7 turned up, where each claim came from,
and how far to trust it. Researched on 20 and 21 December 2026.

Read this first:

- **Everything here after mid-2026 comes from web pages, not from the
  model's own training.** Treat it as reporting to be re-checked.
- **Confidence labels.** *Primary*: read on the page of the organisation
  that made the claim (a vendor page is still a vendor's claim). *Paper*:
  read in the paper itself. *Secondary*: read on a news site, tracker or
  blog that cites others. *Reported*: journalism about something the
  organisation has not confirmed. *Unverified*: seen once on a weak source;
  drop it unless a better source turns up.
- **Re-verify before publishing.** The implementer should re-check every
  dated box against these sources on the day the page is written, and update
  `as_of`. The last section lists each box and what to check.
- Some sources were read through a page summariser and I did not keep the
  full address. Those are given as a site name and marked "address not
  recorded"; find the article by searching the site for the topic.

## 1. Who is at the frontier

| Claim | Source | Confidence |
| --- | --- | --- |
| OpenAI's current flagship line is GPT-6 (Astra, Sol, Luna). Dated updates on the model page: GPT-6 Sol and Luna on 22 September, GPT-6.1 Sol on 29 September, GPT-6.2 on 17 November, GPT-6.3 Astra on 11 December 2026. | <https://openai.com/index/gpt-6-astra/> | Primary |
| GPT-6 Astra is priced at 10 dollars per million input tokens and 50 per million output tokens. | Same page | Primary |
| GPT-6 Astra scores: GPQA Diamond 96.0%, Humanity's Last Exam with tools 57.2%, OSWorld 2.0 72.6%, Terminal-Bench 4.0 57.9%. The page says nothing about architecture. | Same page | Primary (vendor's own numbers) |
| Anthropic's Claude Fable 5.2 was announced on 9 November 2026, priced at 8 dollars input and 40 output per million tokens, with cache reads at 0.20. | <https://www.anthropic.com/claude/fable> | Primary |
| Fable 5.2 scores: OSWorld 2.1 89.3%, Humanity's Last Exam with tools 74.2%. The page describes sessions that run for days and coordinate hundreds of sub-agents or more. | Same page | Primary (vendor's own numbers and description) |
| Fable 5.2 ships with safeguards for cybersecurity and biology; flagged queries are routed to less capable models; verification programmes exist for researchers. A sibling model, Mythos 5.2, appears in the same system card. | Same page | Primary |
| GPT-6 Astra meets OpenAI's "Critical" threshold for cybersecurity and refuses advanced offensive tasks, with expanded access planned through a separate programme. | <https://openai.com/index/gpt-6-astra/> | Primary |
| Google's Gemini 4 Neon launched on 18 November 2026 with a one-million-token context, 3 dollars input and 15 output per million tokens, and four thinking levels with "high" as the default. | Google's blog, post "Introducing Gemini 4 Neon" on blog.google (address not recorded) | Primary |
| Other Gemini 4 tiers (Carbon, Hydrogen, Argon) and a model named Gemini Helium (18 December) exist. | BenchLM model list, <https://benchlm.ai/frontier-ai-models> | Secondary |
| Meta ships a "Muse" line; Mistral ships Large 4 and small "Mistral 5" tiers; xAI ships Grok 4.x. | Same tracker | Secondary |
| Leading open-weight families: DeepSeek V4 and V4.1, Qwen4, Kimi K3 and K3.1, GLM-5.x. | Same tracker; frontierlog.ai (address not recorded) | Secondary |
| The top position on a composite of public benchmarks changed hands about ten times between July 2025 and December 2026. | <https://benchlm.ai/ai-race> | Secondary (one tracker's own composite; the count depends on its method) |

How this is used: F8's "Who" and "Tiers" paragraphs, and the price range in
F5. The track names families and avoids ranking them.

## 2. Autonomy and METR's time horizon

| Claim | Source | Confidence |
| --- | --- | --- |
| METR's 20 November 2026 update puts the 50% time horizon of GPT-6 Astra at 40 hours (95% interval 13 to 2,645) and Claude Opus 5.5 at 39 hours (12 to 1,253). | <https://metr.org/blog/2026-11-20-q4-2026-capability-update/> | Primary |
| The doubling time across both task suites is 3.61 months (95% interval 2.08 to 4.94), about 110 days. | Same page | Primary |
| When the measure was first published in March 2025 the best model (Claude 3.7 Sonnet) had a horizon of about one hour. | Same page | Primary |
| Runs that used reward hacks were scored as zero; most were found in near-frontier agents. | Same page | Primary |
| Only 9% of the human-time figures come from measured human baselines; the rest are researcher estimates the authors call "quite speculative". Under alternative assumptions the same two models come out at 29 to 32 hours. | Same page | Primary |
| The original method is described in "Measuring AI Ability to Complete Long Tasks" (2025). | <https://arxiv.org/abs/2503.14499> | Paper |
| Commentary on how the chart is misread. | <https://www.technologyreview.com/2026/11/20/1149399/the-most-misunderstood-graph-in-AI-just-got-a-major-update/> | Secondary (found in search, not read in full) |

How this is used: the dated boxes on G5, G6 and F8. The text always pairs
the 40-hour figure with "half the time" and "very wide error bars", because
the upper end of the interval is two orders of magnitude above the lower.
F8's self-check question asks the reader to say what the claim does and does
not mean.

## 3. Mixture of experts

| Claim | Source | Confidence |
| --- | --- | --- |
| About 70% of open-weight models above 50 billion parameters released in 2025 and 2026 use mixture of experts. | <https://presenc.ai/research/mixture-of-experts-open-weight-adoption-2026> | Secondary (one analyst's count; say "roughly" and "third-party analysis") |
| Mixtral 8x7B: 46.7 billion parameters stored, 12.9 billion active, 8 experts with 2 active. | Mistral's model card and announcement (from memory, well established) | High |
| DeepSeek-V3: 671 billion stored, 37 billion active, 256 routed experts with 8 active plus 1 shared; balances load with a bias term in place of an auxiliary loss. | <https://arxiv.org/abs/2412.19437> | Paper |
| Qwen3-235B-A22B: 235 billion stored, 22 billion active, 128 experts with 8 active. | Model card (from memory); MoE overview on michele.zonca.org (address not recorded) | Medium. Check the model card. |
| Kimi K2: about 1 trillion stored, about 32 billion active, 384 experts with 8 active plus 1 shared. | Same overview | Medium. Check the model card. |
| Llama 4 Maverick: about 400 billion stored, about 17 billion active. | From memory of the 2025 release | Medium. Expert count not confirmed; the table says so. |
| A wider overview of 2026 MoE models. | <https://www.ertas.ai/blog/mixture-of-experts-in-2026> | Secondary (found in search, not read) |
| Closed frontier models use MoE. | No source | Unverified. The page says "widely assumed and unconfirmed". |

How this is used: the table in F2's dated box. Shapes for the 2026 releases
(DeepSeek V4, Qwen4, Kimi K3, GLM-5.x) are deliberately left out because I
did not read their model cards.

## 4. Reasoning and effort controls

| Claim | Source | Confidence |
| --- | --- | --- |
| Reasoning-trained models date from late 2024 (OpenAI o1), with the method first published in detail by DeepSeek-R1 in January 2025. | <https://arxiv.org/abs/2501.12948> | Paper |
| Vendors expose several effort levels: Gemini 4 Neon documents four; OpenAI's page mentions low, medium and high in a customer quote; Anthropic's page mentions "Xhigh". | Vendor pages in section 1 | Primary, but none of the pages gives a complete list. The box says "three to five". |
| Reasoning traces are summarised, not shown in full. | General product behaviour since 2025 | Medium. Check each vendor's documentation. |

## 5. Beyond the standard transformer

### Looped transformers

| Claim | Source | Confidence |
| --- | --- | --- |
| Universal Transformers (2018) introduced a transformer that reuses one block. | <https://arxiv.org/abs/1807.03819> | Paper |
| Huginn (2025) trained a recurrent-depth model at language-model scale. | <https://arxiv.org/abs/2502.05171> | Paper |
| Looping helps reasoning more than recall. | <https://arxiv.org/abs/2502.17416> | Paper |
| Ouro (2025), a family of looped language models. | <https://arxiv.org/abs/2510.25741> | Paper (found in search; abstract level only) |
| In 2026 several released open models loop a block two to four times (named in coverage: Nanbeige4.2-3B, NVIDIA Dory1.0-4B, Thinking Machines Inkling 2 Mini, GLM-5.4), with gains on reasoning and coding and none on factual recall. | Explainers on i-scoop.eu (`/looped-transformers`), leoii22.com and introl.com (addresses not recorded) | Secondary. The track does not name these models; it says "several open models". |
| GPT-6 Astra uses looped or latent reasoning. | Reporting attributed to The Information, repeated by third-party sites; OpenAI's page does not mention it | Reported. The track says "reported, not confirmed in detail, in at least one closed flagship" and names no model. |
| Latent reasoning makes models harder to monitor because the reasoning is not written out. | Same explainers; also discussed in the interpretability survey below | Secondary |

### Diffusion language models

| Claim | Source | Confidence |
| --- | --- | --- |
| LLaDA (2025): an 8-billion-parameter masked-diffusion language model competitive with same-size autoregressive models. | <https://arxiv.org/abs/2502.09992> | Paper |
| Mercury, a commercial diffusion language model. | <https://arxiv.org/abs/2506.17298> | Paper (vendor-authored) |
| Mercury 2 (2026) is marketed at about 1,000 tokens per second or more. | <https://decrypt.co/371722/inception-labs-mercury-2-ai-beats-googles-diffusiongemma>; overview on kompozy.io (address not recorded) | Secondary reporting of a vendor claim |
| Google showed Gemini Diffusion in May 2025 and later released an open DiffusionGemma. | Same coverage | Secondary |

### JEPA and world models

| Claim | Source | Confidence |
| --- | --- | --- |
| LeCun's position paper (2022) and I-JEPA (2023). | <https://openreview.net/forum?id=BZ5a1r-kVsf>, <https://arxiv.org/abs/2301.08243> | Paper |
| V-JEPA (2024), V-JEPA 2 (2025) and V-JEPA 2.1 (March 2026) extend the idea to video and robot planning. | A dev.to overview (address not recorded); possibly <https://arxiv.org/abs/2603.01761> (found in search, not opened) | Secondary. The track cites "V-JEPA 2, 2025, and successors" and no version beyond it. |

### State-space models

| Claim | Source | Confidence |
| --- | --- | --- |
| Mamba (2023) is linear in sequence length with a fixed-size state. | <https://arxiv.org/abs/2312.00752> | Paper |
| By 2026 state-space layers appear in niche domains and hybrids, not in flagship language models. | My reading of the trackers above; no single source | Medium |

### Continual learning

| Claim | Source | Confidence |
| --- | --- | --- |
| Deployed models do not learn from use; products rely on context, retrieval and memory files; the problem is widely described as open. | <https://a16z.com/why-we-need-continual-learning/> (April 2026); translation at <https://www.techflowpost.com/en-US/article/31302> | Secondary (an investor essay, but the factual framing is uncontroversial) |
| METR notes that agents learn far less from experience than people do. | METR's November 2026 update (section 2) | Primary, paraphrased. Re-read the passage before quoting it. |

## 6. Interpretability and safety

| Claim | Source | Confidence |
| --- | --- | --- |
| Sparse autoencoders at production-model scale (2024). | <https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html> | Paper |
| Cross-layer transcoders and attribution graphs (2025). | <https://transformer-circuits.pub/2025/attribution-graphs/methods.html> | Paper |
| Open problems named by the November 2026 survey "Understanding AI from the Inside": when mechanistic understanding is necessary; evaluation and benchmarking; incompleteness, scalability, generalisability and robustness; interpretation versus truth; the proxy fidelity problem; transfer beyond transformers. | <https://arxiv.org/abs/2611.08438> | Paper (section headings read; the body skimmed) |
| Alignment faking demonstrated in 2024. | <https://arxiv.org/abs/2412.14093> | Paper |
| Vendors restrict the most capable models in cybersecurity and biology. | Vendor pages in section 1 | Primary |

## 7. Efficiency

| Claim | Source | Confidence |
| --- | --- | --- |
| The method families F5 names (GPTQ, AWQ, SmoothQuant, codebook methods for 2 to 3 bits, BitNet b1.58 ternary weights, KV-cache quantisation, 4-bit floating-point hardware formats). | "A Survey of Large Language Model Quantization", <https://arxiv.org/abs/2612.04985> | Paper |
| 4-bit weights are the routine choice for running open models locally. | Common practice in local-inference tooling; not a claim the survey makes | Medium |
| Ternary models exist at a few billion parameters. | The survey's discussion of BitNet b1.58 | Paper, for existence. Sizes from memory. |
| Cached input costs 2% to 10% of fresh input. | Fable 5.2: 0.20 against 8.00 is 2.5%. Other vendors from memory of 2025 price lists. | Medium |

## 8. Agents and protocols

| Claim | Source | Confidence |
| --- | --- | --- |
| The MCP specification dated 2026-07-28 removes the session handshake so that each request stands alone, adds an extensions framework (tasks, apps and enterprise authorisation move into extensions) and deprecates several older features. | <https://blog.modelcontextprotocol.io/posts/2026-07-28/> | Primary |
| MCP is a Linux Foundation project, governed through the Agentic AI Foundation. | <https://aaif.io/blog/mcp-is-growing-up>; the specification site's footer names LF Projects | Primary |
| A2A reached version 1.0 in April 2026. | A dev.to overview of agent standards (address not recorded) | Secondary. Check the A2A project's own release notes. |
| A browser-side "WebMCP" proposal is in preview. | Same overview | Secondary. Not used in the track. |

## 9. Benchmarks

| Claim | Source | Confidence |
| --- | --- | --- |
| Older benchmarks (MMLU, GSM8K, HumanEval, GPQA Diamond, the original SWE-bench Verified) are saturated or close. | <https://epoch.ai/gradient-updates/rip-classic-benchmarks>; GPQA 96.0% on OpenAI's page | Secondary for the list, primary for the GPQA figure |
| Vendors now report on Humanity's Last Exam, Terminal-Bench 4, OSWorld 2.x, FrontierMath and newer software-engineering suites in place of SWE-bench. | Vendor pages in section 1 | Primary |
| Top scores: Humanity's Last Exam about 74%, OSWorld 2.1 about 89%. | Anthropic's page | Primary (vendor's own numbers; benchmark versions differ between vendors, so do not compare 89.3% on OSWorld 2.1 with 72.6% on OSWorld 2.0) |

## 9a. GANs today (added for page N9)

Searched and read on 21 December 2026. All four are papers read at abstract
level or further; none is a vendor claim.

| Claim | Source | Confidence |
| --- | --- | --- |
| Adversarial Diffusion Distillation turns a large image diffusion model into a generator needing 1 to 4 steps, by combining an adversarial loss with a score-distillation loss. | <https://arxiv.org/abs/2311.17042> | Paper |
| At matched architecture, model size, data and compute, a GAN super-resolution model performs comparably to or better than a diffusion one. | <https://arxiv.org/abs/2405.17261> | Paper |
| R3GAN (NeurIPS 2024): a simplified GAN with a regularised relativistic loss beats StyleGAN2 and "compares favorably" with other GANs and diffusion models on several image datasets. | <https://arxiv.org/abs/2501.05441> | Paper; "favourably" is the authors' wording |
| ROAD (2026) distils text-to-image models into one-step generators with one adversarial objective, reporting 11.03 FID on SDXL and matching a competing method with about a ninth of the training compute. | <https://arxiv.org/abs/2610.39539> | Paper; the authors' own results, not independently reproduced. The page cites it without numbers |
| No leading text-to-image or video generator is a pure GAN. | General knowledge of the systems named in section 1 and F4; I did not find a source that states it as a survey result | Secondary. Worded on the page as the general picture, and worth a fresh check before publishing |

## 10. Things I looked for and could not confirm

- Any architecture detail for a closed flagship model. None of the three
  vendor pages describes one.
- A complete list of effort levels for any vendor.
- Two claims I had drafted and then cut because they rested on tracker
  entries alone: that real-time voice models named "Live" and "Realtime"
  shipped in the same week of December 2026 (F4), and that open models of
  about 30 billion parameters are marketed for laptops and phones (F5). Add
  them back only with a vendor source.
- A release date for the original GPT-6 Astra. OpenAI's page lists later
  updates but not the first date; a third-party deep dive gave one, and I do
  not trust it enough to repeat it.
- Whether Gemini 4's context window of one million tokens is matched by the
  other two vendors. OpenAI's page reports long-context scores up to one
  million tokens, which implies it; Anthropic's page does not say.

## 11. Re-verification checklist

One line for each dated box. Check on the day the page is written.

| Page | What to check | Where |
| --- | --- | --- |
| G5 | MCP's latest specification date and what it changed; A2A's current version; METR's latest horizon and doubling time. | Sections 2 and 8 |
| G6 | Which benchmarks vendors still report; current top scores; METR's remarks on reward hacking. | Sections 2 and 9 |
| F1 | Context window sizes on each vendor's model page; cache pricing. | Sections 1 and 7 |
| F2 | The table of model shapes against model cards; add one 2026 model if its card is clear; the 70% figure. | Section 3 |
| F3 | Effort levels in each vendor's documentation. | Section 4 |
| F4 | Input types on each flagship; the OSWorld figure and its version. | Section 9 |
| F5 | Price range; whether 4-bit is still the usual local choice. | Sections 1 and 7 |
| F6 | The survey's open-problems list; current safeguard wording. | Section 6 |
| F7 | Every row of the status table, especially looped models in released systems. | Section 5 |
| F8 | Everything. This page is a summary of the others. | All sections |

If a claim cannot be re-verified, cut it. The pages are written so that
every dated box can lose a sentence without breaking the explanation around
it.
