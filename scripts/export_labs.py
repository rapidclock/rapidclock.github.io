#!/usr/bin/env python3
"""Write the downloadable copies of the lab projects from the programs on their pages.

    python3 scripts/export_labs.py            write assets/labs/*.py
    python3 scripts/export_labs.py --check    fail if a copy differs from its page (CI)
"""

from page_program import ROOT, program_source, write_or_check

LABS = {
    "training_dynamics.py": "_docs/ai/llms/training-dynamics.md",
    "synthetic_reports.py": "_docs/ai/llms/synthetic-data.md",
    "llm/probe_audit.py": "_docs/ai/abliteration/testing-a-probe.md",
    "llm/mixtures.py": "_docs/ai/abliteration/testing-mixtures.md",
    "llm/background.py": "_docs/ai/abliteration/preserving-the-background.md",
    "llm/edit_requests.py": "_docs/ai/abliteration/editing-associations.md",
    "llm/trace_blocks.py": "_docs/ai/abliteration/testing-an-intervention.md",
    "llm/cache_edit.py": "_docs/ai/abliteration/stale-activations.md",
    "llm/expert_routes.py": "_docs/ai/abliteration/routing-an-edit.md",
    "llm/agreement.py": "_docs/ai/abliteration/pretrained-model.md",
    "llm/heads.py": "_docs/ai/abliteration/attention-heads.md",
    "llm/routes.py": "_docs/ai/abliteration/path-patching.md",
    "llm/mediate.py": "_docs/ai/abliteration/four-way-mediation.md",
    "llm/erase.py": "_docs/ai/abliteration/returning-signal.md",
    "llm/dictionary.py": "_docs/ai/abliteration/feature-audit.md",
    "llm/replicate.py": "_docs/ai/abliteration/reproducing-superposition.md",
    "llm/story_model.py": "_docs/ai/abliteration/decoder-intervention.md",
    "llm/shift.py": "_docs/ai/abliteration/intervention-drift.md",
    "llm/retune.py": "_docs/ai/abliteration/fine-tuning-an-edit.md",
    "llm/paired_audit.py": "_docs/ai/abliteration/paired-audit.md",
    "llm/attention_student.py": "_docs/ai/distillation/matching-relations.md",
    "llm/rollouts.py": "_docs/ai/distillation/sampling-the-student.md",
    "llm/token_budget.py": "_docs/ai/distillation/token-budget.md",
    "llm/workers.py": "_docs/ai/distillation/two-workers.md",
    "llm/tail_cache.py": "_docs/ai/distillation/caching-teacher-scores.md",
    "llm/feedback.py": "_docs/ai/distillation/different-feedback.md",
    "llm/trajectories.py": "_docs/ai/distillation/verifying-trajectories.md",
    "llm/corpus.py": "_docs/ai/distillation/auditing-a-corpus.md",
    "llm/different_tokens.py": "_docs/ai/distillation/different-tokenizers.md",
    "llm/pupil.py": "_docs/ai/distillation/pretrained-teacher.md",
    "llm/capacity.py": "_docs/ai/distillation/student-capacity.md",
    "llm/pack_student.py": "_docs/ai/distillation/packing-a-student.md",
    "llm/transfer_run.py": "_docs/ai/distillation/transfer-pipeline.md",
    "llm/serve_suffix.py": "_docs/ai/distillation/shadow-replay.md",
    "llm/canary.py": "_docs/ai/distillation/canary-release.md",
    "llm/temperature_study.py": "_docs/ai/distillation/reproducing-distillation.md",
    "llm/story_student.py": "_docs/ai/distillation/generative-student.md",
    "llm/refresh.py": "_docs/ai/distillation/refreshing-prefixes.md",
    "digits.py": "_docs/ai/distillation/handwritten-digits.md",
    "llm/missing_three.py": "_docs/ai/distillation/missing-digit.md",
    "llm/device_grid.py": "_docs/ai/distillation/device-budget.md",
    "handwriting/extra_view.py": "_docs/ai/distillation/privileged-inputs.md",
    "llm/spoken.py": "_docs/ai/distillation/spoken-digits.md",
    "llm/fusion.py": "_docs/ai/distillation/voice-and-ink.md",
    "handwriting/update_digits.py": "_docs/ai/distillation/updating-a-student.md",
    "handwriting/escalation.py": "_docs/ai/distillation/review-threshold.md",
    "llm/service_cost.py": "_docs/ai/distillation/service-economics.md",
    "llm/router.py": "_docs/ai/distillation/release-workshop.md",
    "llm/field_trial.py": "_docs/ai/distillation/field-assessment.md",
    "image_generator.py": "_docs/ai/images/build-an-image-generator.md",
    "vision_language_model.py": "_docs/ai/multimodal/build-a-vision-language-model.md",
}
# The capstone is one project in several files, a file per page. Its pages carry `lab: llm` in their front
# matter, so that check_examples.py runs each program with this folder on the import path.
CAPSTONE = {
    "budget.py": "the-plan",
    "data.py": "the-data",
    "tokenizer.py": "the-tokenizer",
    "model.py": "the-model",
    "train.py": "pre-training",
    "chat.py": "chat",
    "evaluate.py": "testing",
    "safety.py": "safeguards",
    "eyes.py": "eyes",
    "adapt.py": "make-it-yours",
    "experts.py": "experts",
    "thinking.py": "thinking",
    "tools.py": "books-and-tools",
}
LABS.update({f"llm/{name}": f"_docs/ai/capstone/{page}.md" for name, page in CAPSTONE.items()})


def main() -> int:
    (ROOT / "assets/labs/llm").mkdir(exist_ok=True)
    (ROOT / "assets/labs/handwriting").mkdir(exist_ok=True)
    return max(write_or_check(ROOT / "assets/labs" / name, program_source(ROOT / page), "scripts/export_labs.py")
               for name, page in LABS.items())


if __name__ == "__main__":
    raise SystemExit(main())
