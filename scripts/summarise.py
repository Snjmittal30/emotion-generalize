"""Write results/summary.md: every condition, with paired differences from ERM."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from femo.metrics import paired_bootstrap  # noqa: E402

root = Path("results")
MODELS = ["audio", "video", "early", "late", "gated"]
METHODS = ["erm", "coral", "dann", "groupdro", "mixup", "wa"]
TITLES = {"speaker": "Unseen CREMA-D speakers, sex x age domains",
          "actor": "Unseen CREMA-D speakers, one domain per actor",
          "cross": "Trained on CREMA-D, tested on RAVDESS"}


def load(cond, name):
    return np.load(root / cond / f"{name}.npz")


def mean(cond, name):
    return json.loads((root / cond / f"{name}.json").read_text())["macro_f1_mean"]


def diff(a, b):
    d, lo, hi = paired_bootstrap(a["y"], a["pred"], b["pred"], a["speaker"])
    return d, lo, hi


lines = ["# Macro-F1, mean of five seeds", ""]
for feat in ["stats", "w2v"]:
    for kind, title in TITLES.items():
        cond = f"{feat}_{kind}"
        lines += [f"## {title} ({'276-d statistics' if feat == 'stats' else 'wav2vec 2.0'} audio)", "",
                  "| Model | Method | Macro-F1 | Minus ERM, 95% CI |", "| --- | --- | --- | --- |"]
        for m in MODELS:
            for how in METHODS:
                name = f"{m}_{how}"
                if not (root / cond / f"{name}.json").exists():
                    continue
                delta = "-"
                if how != "erm":
                    d, lo, hi = diff(load(cond, name), load(cond, f"{m}_erm"))
                    delta = f"{d:+.3f} [{lo:+.3f}, {hi:+.3f}]"
                lines.append(f"| {m} | {how} | {mean(cond, name):.3f} | {delta} |")
        lines.append("")
    lines += [f"## Model comparisons, ERM, {feat}", "",
              "| Condition | Comparison | Difference | 95% CI |", "| --- | --- | --- | --- |"]
    for kind in ["speaker", "cross"]:
        cond = f"{feat}_{kind}"
        for a, b in [("early", "late"), ("early", "gated"), ("gated", "late"),
                     ("early", "video"), ("early", "audio"), ("video", "audio")]:
            d, lo, hi = diff(load(cond, f"{a}_erm"), load(cond, f"{b}_erm"))
            lines.append(f"| {kind} | {a} - {b} | {d:+.3f} | [{lo:+.3f}, {hi:+.3f}] |")
    lines += ["", f"## Shared against unseen speakers, ERM, {feat}", "",
              "| Model | Shared | Unseen | RAVDESS |", "| --- | --- | --- | --- |"]
    for m in MODELS:
        lines.append(f"| {m} | " + " | ".join(
            f"{mean(f'{feat}_{k}', f'{m}_erm'):.3f}" for k in ["random", "speaker", "cross"]) + " |")
    lines.append("")
(root / "summary.md").write_text("\n".join(lines))
