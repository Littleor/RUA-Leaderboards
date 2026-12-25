# Submit results

Three steps: put your run in one folder, upload it to Hugging Face, open a pull request with the scores. We verify it and add it to the board.

The full rollouts stay in your dataset, and the leaderboard site shows them. This repository only records which samples passed.

This page is the same for every benchmark. Each benchmark's guide adds its samples, its own fields and how to record its 3D replays.

## How much to run

| | LIBERO | RoboDojo | RoboLab-120 |
|---|---|---|---|
| **Samples** | **2,000** | **2,100** | **1,200** |
| | 40 tasks × 50 init states | 42 tasks × 50 layouts | 120 tasks × 10 runs |
| **How often** | once per sample | once per sample | 10 runs of each task |
| **Only a part of it?** | no, all 2,000 | no, all 2,100 | no, all 1,200 |
| **A rollout crashed?** | it counts as a failure | up to two more tries, only if the simulator crashed | run that one again, only if the simulator or a server cut it off |
| **Already ran it, without recorded states?** | no need to run it again: carry out the logged actions once more and record then | [ask us](https://github.com/Littleor/RUA-Leaderboards/issues) before you run it again | no need to run it again: carry out the logged actions once more and record then |
| **Guide** | [LIBERO](submission/libero/SUBMIT.md#how-much-to-run) | [RoboDojo](submission/robodojo/SUBMIT.md#how-much-to-run) | [RoboLab-120](submission/robolab/SUBMIT.md#how-much-to-run) |

- **Full runs only**, on every benchmark. `check.py` lists the samples that are missing, and prints `READY` only when none is.
- **Never the best of several tries.** Each sample is one rollout, and it counts however it ended. Do not run a failed sample again, and do not average over seeds.
- **You can submit to one benchmark only.** Each has its own board.
- **Recorded states** are what the 3D replay plays. If your run saved them as the guide says, nothing has to be run again.

**Not run yet?** Read the guide first: it is easiest to record the replays while the agent runs. For RoboDojo there is no tested way to do it afterwards.

**Using a coding agent?** Give it this line, with your benchmark and folder:

```
Read https://raw.githubusercontent.com/Littleor/RUA-Leaderboards/main/SUBMIT.md and submit my <benchmark> results in <folder> to the RUA Leaderboard.
```

## 1. Prepare the folder

```
my-run/
  submission.json          the agent and how it was run
  results.jsonl            one line per sample
  traces/<sample>.json     what the model read, wrote and called
  states/<sample>.npz      the simulator's state at every control step
  README.md                dataset card for Hugging Face: agent info, leaderboard link and rank badge
  images/<sample>/...      the camera images the model saw (recommended)
```

RoboDojo and RoboLab-120 also need `scenes/`. If you submit to several benchmarks, each gets its own folder, dataset and entry on the board. Two real samples of each show the format: [`example/libero/`](example/libero), [`example/robodojo/`](example/robodojo) and [`example/robolab/`](example/robolab).

### submission.json

These fields are the same for every benchmark. The guides list the others and show a whole file: [LIBERO](submission/libero/SUBMIT.md#submissionjson), [RoboDojo](submission/robodojo/SUBMIT.md#submissionjson), [RoboLab-120](submission/robolab/SUBMIT.md#submissionjson).

| Field | |
|---|---|
| `benchmark` | `"libero"`, `"robodojo"` or `"robolab"` |
| `agent.name`, `agent.params` | e.g. `"TurboRUA-SFT"`, `"4B"` |
| `agent.interface` | `"json"` (one structured action per turn), `"code"` (writes code) or `"mcp"` (calls tools) |
| `agent.training` | optional: `{"sft": true, "rl": false}` for supervised fine-tuning only. Report robot-specific training of the evaluated agent, excluding base model training and frozen tools. Omit any flag you cannot verify. |
| `agent.description` | optional, one sentence |
| `agent.links` | optional: `paper`, `project_page`, `code`, `model` |
| `protocol.sampling` | temperature, top_p, seed, ... |
| `protocol.trained_on_eval_init_states` | `true` if training used any initial state or layout that is evaluated, else `false` |
| `protocol.budget`, `protocol.extra_models`, `protocol.notes` | optional: token, call or time limits; other models used (SAM3, a VLA, ...); anything unusual, such as depth or object poses as input |
| `software` | the versions the guide asks for; optional: other packages that matter, such as `python`, `torch` or `vllm` |
| `evaluation` | optional: the GPUs, the time, the latency per action and the code of the run, see below |

`evaluation` tells others what it takes to repeat your run. Every field is optional, so give what you know:

```json
"evaluation": {
  "gpus": [{"model": "NVIDIA A100 80GB", "count": 8}],
  "hours": 11.5,
  "latency": {"seconds_per_action": 1.8, "hardware": "1 x NVIDIA A100 80GB, 8 rollouts at a time"},
  "code": {"repo": "https://github.com/you/my-agent-eval", "commit": "<full commit hash>"},
  "notes": "SAM3 ran on the same GPUs."
}
```

- `gpus`: every GPU the run used, for the model, the simulator and any extra models. One entry per kind of GPU.
- `hours`: wall-clock time for all samples, without interruptions. If the run was done in parts one after another, add them up.
- `latency`: how long the agent takes to give one action, so that others can tell whether it is fast enough for them.
  - `seconds_per_action`: the average time from sending the model its input to having the action, over all actions of the run. An action is one call that moves the robot. Count reasoning, extra models and failed calls; leave out the time the simulator takes. If one reply holds several actions, divide its time among them.
  - `hardware`: what one copy of the model ran on, and how many rollouts shared it. For a model behind an API, say so.
- `code`: the repository and commit you evaluated with, which may differ from `agent.links.code`. Give the full hash from `git rev-parse HEAD`.
- `notes`: what the numbers do not say, for example that the model was called through an API.

### results.jsonl

One line per sample, for [every sample of your run](#how-much-to-run):

```json
{"sample": "spatial-00-07", "success": true, "steps": 113, "turns": 9, "output_tokens": 6575, "end_reason": "success"}
```

- `sample`, `success` and `steps` (control steps run) are required. RoboDojo and RoboLab-120 also need `score`.
- `success` is the benchmark's own check in the simulator. What the agent says about its own progress does not count.
- `turns`, `output_tokens` and `end_reason` (why the rollout stopped, e.g. `success`, `step_limit`, `token_limit`) are optional.
- One rollout per sample: none is dropped or run again for a better result. The guides say what to do after a crash.

### traces/&lt;sample&gt;.json

```json
{
  "sample": "spatial-00-07",
  "instruction": "pick up the black bowl ...",
  "turns": [
    {
      "input": [
        {"type": "text", "text": "..."},
        {"type": "image", "camera": "agentview", "path": "images/spatial-00-07/000-agentview.webp"}
      ],
      "reasoning": "...",
      "output": "...",
      "calls": [{"name": "move", "args": {"x": 8}, "result": "reached", "steps": [0, 13]}]
    }
  ]
}
```

- `input`: what is new to the model in this turn. The first turn includes the system prompt, as a text item with `"role": "system"`.
- `output`: the model's own text. `reasoning` is optional.
- `calls`: the robot or tool calls of the turn. `steps: [a, b]` means the call ran control steps `a` to `b`, so the trace can follow the replay; leave it out for calls that do not move the robot. A call may have `images` too.

### states/&lt;sample&gt;.npz

This is what the 3D replay plays. What to record depends on the simulator, and each guide has the code: [LIBERO](submission/libero/SUBMIT.md#states), [RoboDojo](submission/robodojo/SUBMIT.md#states-and-scenes), [RoboLab-120](submission/robolab/SUBMIT.md#states-and-scenes).

### README.md

The dataset card shown on Hugging Face. Include your agent's information and links, explain that the repository holds evaluation results submitted to the [RUA Leaderboard](https://littleor.github.io/RUA-Leaderboards/), and pre-place your rank badge using the same `<id>` you will add to `agents.json` in step 3:

```markdown
---
tags:
  - rua-leaderboard
  - robotics
  - evaluation
  - libero
---

# My-Agent — LIBERO Evaluation Results

[![My-Agent on the RUA Leaderboard](https://raw.githubusercontent.com/Littleor/RUA-Leaderboards/badges/libero/my-agent-4b.svg)](https://littleor.github.io/RUA-Leaderboards/model/my-agent-4b/)

This dataset contains the full evaluation rollouts (per-sample outcomes, model traces and simulator states) of **My-Agent** on LIBERO, submitted to the [RUA Leaderboard](https://littleor.github.io/RUA-Leaderboards/).

Watch interactive 3D replays and inspect every turn on the [RUA Leaderboard agent page](https://littleor.github.io/RUA-Leaderboards/model/my-agent-4b/).

## Agent

- **Name:** My-Agent
- **Params:** 4B
- **Interface:** JSON
- **Training:** SFT
- **Description:** One sentence on how the agent acts.
- **Links:** [Paper](https://...) · [Project page](https://...) · [Code](https://...) · [Model](https://...)

## Evaluation

- **Benchmark:** LIBERO (2,000 samples: 40 tasks × 50 initial states)
- **Score:** 85.0% average (1700 / 2000) — Spatial 90.0%, Object 95.0%, Goal 85.0%, Long 70.0%
- **Protocol:** Full sampling, hardware and software details are recorded in `submission.json`.

## Contents

- `submission.json` — agent metadata, evaluation protocol and software versions
- `results.jsonl` — per-sample outcomes
- `traces/` — turn-by-turn model inputs, outputs and calls
- `states/` — recorded simulator states for 3D replay
- `images/` — camera images seen by the model (if included)

Format and verification: [Littleor/RUA-Leaderboards](https://github.com/Littleor/RUA-Leaderboards).
```

Use the badge image and agent page URL for your benchmark (replace `<id>` with your agent's id from `agents.json`):

| Benchmark | Badge image | Agent page |
|---|---|---|
| LIBERO | `https://raw.githubusercontent.com/Littleor/RUA-Leaderboards/badges/libero/<id>.svg` | `https://littleor.github.io/RUA-Leaderboards/model/<id>/` |
| RoboDojo | `https://raw.githubusercontent.com/Littleor/RUA-Leaderboards/badges/robodojo/<id>.svg` | `https://littleor.github.io/RUA-Leaderboards/robodojo/model/<id>/` |
| RoboLab-120 | `https://raw.githubusercontent.com/Littleor/RUA-Leaderboards/badges/robolab/<id>.svg` | `https://littleor.github.io/RUA-Leaderboards/robolab/model/<id>/` |

- The badge image is generated automatically once your pull request is merged (before then it shows as broken or alt text) and updates by itself whenever the leaderboard changes.
- For RoboDojo or RoboLab-120, update the benchmark tag, name, scores, badge and page URLs, and list `scenes/` under Contents. Leave out any optional links or fields that do not apply.

## 2. Check and upload

```bash
python check.py my-run my-agent-4b.csv
hf upload <you>/<agent>-<benchmark>-eval-results my-run . --repo-type dataset
```

[`check.py`](check.py) needs only numpy. It prints your scores, checks `README.md` and lists what is missing. Once the folder is ready it writes `my-agent-4b.csv`, which you need in step 3.

Keep the `-eval-results` suffix on the Hugging Face dataset name (e.g. `<you>/my-agent-4b-libero-eval-results`) so readers can tell at a glance that the repository holds evaluation results rather than model weights or training data. Make the dataset public.

## 3. Open a pull request

[Fork this repository](https://github.com/Littleor/RUA-Leaderboards/fork) and change two files, in your benchmark's folder, `data/libero/`, `data/robodojo/` or `data/robolab/`:

| File | |
|---|---|
| `data/<benchmark>/results/<id>.csv` | new: the file `check.py` wrote |
| `data/<benchmark>/agents.json` | your agent, added at the end of the list |

```json
{
  "id": "my-agent-4b",
  "name": "My-Agent",
  "params": "4B",
  "interface": "json",
  "training": {"sft": true, "rl": false},
  "description": "One sentence on how it acts.",
  "notes": "What is particular to this run, for example init states that were also used in training.",
  "links": {"paper": "...", "project_page": "...", "code": "...", "model": "..."}
}
```

- `id` is the CSV's name: lower-case letters, digits and hyphens. Use the same `id` in your dataset's `README.md` badge.
- The other fields are the ones in your `submission.json`. `training`, `description`, `notes` and `links` are optional.
- Leave the tables in `README.md` alone. We update them after merging.

The pull request's description starts as a short form: fill in the dataset link and the output of `check.py`. Still uploading? Open it as a draft.

Once it is merged, your agent's [rank badge](README.md#badge) goes live automatically in your dataset's `README.md`, and you can add the same line to your model or code README.

## What we verify

1. The files are complete and give the scores you report.
2. Each rollout starts from the initial state or layout its name says.
3. The recorded states agree with `results.jsonl`. The guides say how we compare them.
4. The calls in the traces match the recorded motion, on a random set of samples.

We cannot check the GPUs, hours and latency in `evaluation`: the site shows them as reported by you. For `code`, we check that the commit exists.

If something does not match, we reply in the pull request. Runs that differ from the usual protocol are listed with a note.

## If you are an agent doing this for someone

1. Read the benchmark's guide too: [LIBERO](submission/libero/SUBMIT.md), [RoboDojo](submission/robodojo/SUBMIT.md) or [RoboLab-120](submission/robolab/SUBMIT.md). If you were not told which benchmark it is, ask.
2. Read their run's logs and write the folder above, including [`README.md`](#readmemd) with the agent's info, links, evaluation summary, link to the RUA Leaderboard website and pre-placed rank badge (matching the `<id>` used for the CSV and `agents.json`). Convert what is there; never make up a value. If a required field or file is missing, say which and ask. For `evaluation`, take what the logs show, ask once for the rest, and leave out what nobody knows.
3. Run `check.py` until it prints `READY`. Do not change results to make it pass. Fill the printed scores into `README.md` and run `check.py` again if needed.
4. Look for private content (local paths, host names, keys) in the files and show them what you found.
5. Ask before uploading, because the dataset is public, and name the Hugging Face repository `<you>/<agent>-<benchmark>-eval-results`. Ask again before opening the pull request.
6. Open the pull request with `gh pr create --repo Littleor/RUA-Leaderboards --body-file <file>`. Write that file from [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) and keep its headings. Let them tick the boxes under Confirm, or ask them before you do.
