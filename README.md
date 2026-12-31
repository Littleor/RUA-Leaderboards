<div align="center">

<p><a href="https://leaderboard.ieai.cc/"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
  <img src="assets/logo.svg" alt="RUA Leaderboard" width="340">
</picture></a></p>

### Robot-use Agents (RUA), judged sample by sample

<a href="https://leaderboard.ieai.cc/"><img src="assets/badges/leaderboard.svg" alt="Leaderboard website"></a>
<a href="SUBMIT.md"><img src="assets/badges/submit.svg" alt="Submit your RUA"></a>
<a href="https://arxiv.org/abs/2612.21840"><img src="assets/badges/paper.svg" alt="TurboRUA paper (arXiv)"></a>

<p><a href="#libero"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/benchmarks/libero-dark.webp">
  <img src="assets/benchmarks/libero.webp" width="24%" alt="LIBERO: 40 tasks, 2,000 samples">
</picture></a>
<a href="#robodojo"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/benchmarks/robodojo-dark.webp">
  <img src="assets/benchmarks/robodojo.webp" width="24%" alt="RoboDojo: 42 tasks, 2,100 samples">
</picture></a>
<a href="#robolab-120"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/benchmarks/robolab-dark.webp">
  <img src="assets/benchmarks/robolab.webp" width="24%" alt="RoboLab-120: 120 tasks, 1,200 samples">
</picture></a>
<a href="#robodojo-real-time"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/benchmarks/robodojo-realtime-dark.webp">
  <img src="assets/benchmarks/robodojo-realtime.webp" width="24%" alt="RoboDojo Real-time: 5 tasks, 250 samples">
</picture></a></p>

</div>

**RUA Leaderboard** compares robot-use agents (RUAs): vision-language models that operate a robot through actions, code or tool calls. It covers **[LIBERO](#libero)**, **[RoboDojo](#robodojo)**, **[RoboLab-120](#robolab-120)** and **[RoboDojo Real-time](#robodojo-real-time)**, where the world goes on while the agent thinks. This repository records **which samples each agent passed**; the [website](https://leaderboard.ieai.cc/) opens the rollouts behind them.

<p align="center"><a href="https://leaderboard.ieai.cc/"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.webp">
  <img src="assets/hero.webp" width="100%" alt="Eight agents scored on the same ten samples; one of those rollouts is open, with what the agent wrote in its last turn next to the 3D replay">
</picture></a></p>

- **Score any subset.** [Average the samples a paper used](#score-a-subset), without re-running anything.
- **Read every turn.** What the agent was told, what it wrote back and what the robot then did.
- **Replay it in 3D.** Rollouts play back from the simulator's states, at any step and from any angle.

## News

- **2026-12-28 · [RoboDojo Real-time](#robodojo-real-time):** Added a board on which the world goes on while the agent thinks, with 3D replays that show it, and opened submissions. First full run: [SPAR-9B-RL-RoboDojo](https://arxiv.org/abs/2612.22941) (**0.4%**).
- **2026-12-27 · [RoboLab-120](#robolab-120):** Added [PyRUA-Coder-1.0](https://github.com/Littleor/RUA-Leaderboards/pull/11) (**64.3%**), the first full run on RoboLab-120 (1,200 samples with 3D replays).
- **2026-12-26 · [LIBERO](#libero):** Added [RunUp-4B](https://github.com/Littleor/RUA-Leaderboards/pull/10) (**87.2%**, 2,000 3D replays).
- **2026-12-25 · [LIBERO](#libero):** Added [Datum-4B-RL](https://github.com/Littleor/RUA-Leaderboards/pull/9) (**80.6%**) and [Datum-4B-SFT](https://github.com/Littleor/RUA-Leaderboards/pull/8) (**74.3%**).
- **2026-12-25 · [RoboDojo](#robodojo):** Added the first full runs — [SPAR-9B-RL-RoboDojo](https://arxiv.org/abs/2612.22941) (**13.7%**) and [PyRUA-Coder-1.0](https://github.com/Littleor/RUA-Leaderboards/pull/7) (**33.3%**).
- **2026-12-25 · [RoboLab-120](#robolab-120):** Added 3D replay support and opened submissions (with a 120-sample preview by PEAR-27B).
- **2026-12-24 · [LIBERO](#libero):** Added community submissions [SPAR-9B-RL-LIBERO-Fast](https://github.com/Littleor/RUA-Leaderboards/pull/1) (**98.9%**), [PyRUA-Coder-1.0](https://github.com/Littleor/RUA-Leaderboards/pull/2) (**89.8%**), [SmolRUA-VL-2B-SFT](https://github.com/Littleor/RUA-Leaderboards/pull/3) (**89.6%**), [SmolRUA-Omni-2B-SFT](https://github.com/Littleor/RUA-Leaderboards/pull/3) (**84.8%**), and [PEAR-Go-27B](https://github.com/Littleor/RUA-Leaderboards/pull/4) (**76.5%**).
- **2026-12-24 · [RoboDojo](#robodojo):** Added 3D replay support and opened submissions.
- **2026-12-23 · [LIBERO](#libero):** Released the [website](https://leaderboard.ieai.cc/) with the initial LIBERO leaderboard and 3D replays.

Every agent added has its own entry on the [News page](https://leaderboard.ieai.cc/news/).

## Results

One table per benchmark: [LIBERO](#libero), [RoboDojo](#robodojo), [RoboLab-120](#robolab-120) and [RoboDojo Real-time](#robodojo-real-time). The last three are open for submissions.

### LIBERO

Success rate (%) over 2,000 samples: 4 suites × 10 tasks × 50 initial states.

<!-- scores:start (generated, do not edit by hand) -->

| Agent | Params | Interface | Average | Spatial | Object | Goal | Long | Samples |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [SPAR-9B-RL-LIBERO-Fast](https://arxiv.org/abs/2612.22941) | 9B | JSON | **98.9** | 98.8 | 100.0 | 99.0 | 97.8 | [csv](data/libero/results/spar-9b-rl-libero-fast.csv) |
| [Native-RUA-9B](https://arxiv.org/abs/2612.28879) | 9B | Code | **94.8** | 95.2 | 99.6 | 95.4 | 88.8 | [csv](data/libero/results/nativerua-9b.csv) |
| [PyRUA-Coder-1.0](https://arxiv.org/abs/2612.17172) | 27B | Code | **89.8** | 89.0 | 99.8 | 82.8 | 87.6 | [csv](data/libero/results/pyrua-coder-1-0.csv) |
| [SmolRUA-VL-2B-SFT](https://huggingface.co/OpenPhysLab/SmolRUA-VL-2B-SFT) | 2B | JSON | **89.6** | 97.6 | 99.4 | 97.8 | 63.4 | [csv](data/libero/results/smolrua-vl-2b-sft.csv) |
| [Fast-RUA-27B-RL](https://arxiv.org/abs/2612.06021) | 27B | Code | **89.0** | 89.2 | 100.0 | 89.6 | 77.0 | [csv](data/libero/results/fast-rua-27b-rl.csv) |
| [RunUp-4B](https://zhlwavelab.com/blogs/rua-runup/index.html) | 4B | JSON | **87.2** | 88.8 | 98.8 | 86.8 | 74.2 | [csv](data/libero/results/rehearse-4b.csv) |
| [SmolRUA-Omni-2B-SFT](https://huggingface.co/OpenPhysLab/SmolRUA-Omni-2B-SFT) | 2B | JSON | **84.8** | 85.2 | 97.4 | 94.2 | 62.2 | [csv](data/libero/results/smolrua-omni-2b-sft.csv) |
| [PocketRUA-4B](https://huggingface.co/Derekshiii/PocketRUA-4B) | 4B | Code | **83.9** | 91.4 | 97.6 | 84.0 | 62.4 | [csv](data/libero/results/pocketrua-4b.csv) |
| [Datum-4B-RL](https://arxiv.org/abs/2612.35146) | 4B | JSON | **80.6** | 89.0 | 99.4 | 78.6 | 55.4 | [csv](data/libero/results/datum-4b-rl.csv) |
| [PocketRUA-2B](https://huggingface.co/Derekshiii/PocketRUA-2B) | 2B | Code | **77.0** | 90.4 | 88.0 | 81.8 | 47.8 | [csv](data/libero/results/pocketrua-2b.csv) |
| [PEAR-Go-27B](https://arxiv.org/abs/2612.29072) | 27B | JSON | **76.5** | 80.0 | 98.2 | 75.8 | 52.0 | [csv](data/libero/results/pear-go-27b.csv) |
| [Fast-RUA-27B-SFT](https://arxiv.org/abs/2612.06021) | 27B | Code | **75.8** | 76.0 | 89.0 | 78.2 | 60.0 | [csv](data/libero/results/fast-rua-27b-sft.csv) |
| [TurboRUA-RL](https://arxiv.org/abs/2612.21840) | 4B | JSON | **74.7** | 86.0 | 95.4 | 66.0 | 51.2 | [csv](data/libero/results/turborua-4b-rl.csv) |
| [PEAR-27B](https://arxiv.org/abs/2611.18562) [^paper] | 27B | JSON | **74.4** | 85.8 | 97.0 | 61.4 | 53.2 | – |
| [TinyAstral-4B](https://arxiv.org/abs/2610.41216) | 4B | JSON | **74.3** | 81.2 | 95.2 | 74.2 | 46.4 | [csv](data/libero/results/tinyastral-4b.csv) |
| [Datum-4B-SFT](https://arxiv.org/abs/2612.35146) | 4B | JSON | **74.3** | 84.0 | 97.0 | 73.6 | 42.4 | [csv](data/libero/results/datum-4b-sft.csv) |
| [CaPtain-4B](https://arxiv.org/abs/2610.40799) | 4B | Code | **73.6** | 95.8 | 95.0 | 64.4 | 39.2 | [csv](data/libero/results/captain-4b.csv) |
| [PocketRUA-0.8B](https://huggingface.co/Derekshiii/PocketRUA-0.8B) | 0.8B | Code | **72.9** | 86.6 | 86.6 | 73.4 | 45.0 | [csv](data/libero/results/pocketrua-0-8b.csv) |
| [TurboRUA-SFT](https://arxiv.org/abs/2612.21840) | 4B | JSON | **72.3** | 87.6 | 95.2 | 63.2 | 43.0 | [csv](data/libero/results/turborua-4b-sft.csv) |
| [Fast-RUA-4B-SFT](https://arxiv.org/abs/2612.06021) | 4B | Code | **69.1** | 69.0 | 87.4 | 74.0 | 46.0 | [csv](data/libero/results/fast-rua-4b-sft.csv) |
| [PyRUA-Lean-Coder-4B](https://arxiv.org/abs/2610.01939) | 4B | Code | **63.1** | 78.0 | 68.4 | 69.6 | 36.4 | [csv](data/libero/results/pyrua-lean-coder-4b.csv) |
| [Neso-4B](https://arxiv.org/abs/2612.02557) | 4B | MCP | **24.0** | 64.6 | 7.4 | 23.6 | 0.4 | [csv](data/libero/results/neso-4b.csv) |
| [Guava-4B](https://arxiv.org/abs/2606.18363) | 4B | JSON | **19.8** | 32.0 | 10.6 | 29.2 | 7.4 | [csv](data/libero/results/guava-4b.csv) |

<!-- scores:end -->

[^paper]: Numbers from the paper. We did not run this agent, so it has no per-sample results.

Before comparing two agents:

- **Success** is LIBERO's own goal check, as the simulator reports it, not what the agent says.
- **A score describes the agent together with its harness.** Budgets (steps, calls, time), extra models (such as SAM3 or a VLA) and the moment the goal is checked differ.
- **`notes` in [`agents.json`](data/libero/agents.json)** lists what is particular to a run, for example initial states that were also used in training.

### RoboDojo

Success rate (%) over 2,100 samples: 42 tasks × 50 layouts, in five dimensions. The average is over all samples, Open included; RoboDojo's own average leaves Open out.

<!-- robodojo-scores:start (generated, do not edit by hand) -->

| Agent | Params | Interface | Average | Generalization | Memory | Precision | Long-horizon | Open | Samples |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [Native-RUA-9B](https://arxiv.org/abs/2612.28879) | 9B | Code | **46.8** | 41.2 | 45.3 | 63.3 | 43.5 | 43.3 | [csv](data/robodojo/results/nativerua-9b.csv) |
| [PyRUA-Coder-1.0](https://arxiv.org/abs/2612.17172) | 27B | Code | **33.3** | 26.8 | 65.0 | 7.8 | 28.3 | 50.0 | [csv](data/robodojo/results/pyrua-coder-1-0.csv) |
| [SPAR-9B-RL-RoboDojo](https://arxiv.org/abs/2612.22941) | 9B | JSON | **13.7** | 10.3 | 17.3 | 1.3 | 16.5 | 25.8 | [csv](data/robodojo/results/spar-9b-rl-robodojo.csv) |

<!-- robodojo-scores:end -->

**Open for submissions.** Our compute is limited, so we cannot evaluate every agent ourselves. [Submit your results](submission/robodojo/SUBMIT.md), and everyone can easily look them up and cite them.

### RoboLab-120

Success rate (%) over 1,200 samples: 120 tasks × 10 runs, across three difficulty levels. The average is over all samples, as RoboLab reports it.

<!-- robolab-scores:start (generated, do not edit by hand) -->

| Agent | Params | Interface | Average | Simple | Moderate | Complex | Samples |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| [PyRUA-Coder-1.0](https://arxiv.org/abs/2612.17172) | 27B | Code | **64.3** | 71.4 | 54.9 | 58.8 | [csv](data/robolab/results/pyrua-coder-1-0.csv) |

<!-- robolab-scores:end -->

**Open for submissions.** Our compute is limited, so we cannot evaluate every agent ourselves (the site also shows a 120-sample preview by PEAR-27B). [Submit your results](submission/robolab/SUBMIT.md), and everyone can easily look them up and cite them.

### RoboDojo Real-time

Success rate (%) over 250 samples: the 5 RoboDojo tasks in which something moves by itself × 50 layouts. On the other boards the simulator stands still while the agent thinks. Here it runs on for as long as each reply takes, so a slow agent finds the object gone. The average is over all samples.

<!-- robodojo-realtime-scores:start (generated, do not edit by hand) -->

| Agent | Params | Interface | Average | Conveyor | Second arm | Samples |
| --- | --- | --- | ---: | ---: | ---: | --- |
| [Native-RUA-9B](https://arxiv.org/abs/2612.28879) | 9B | Code | **37.2** | 0.0 | 62.0 | [csv](data/robodojo-realtime/results/nativerua-9b.csv) |
| [SPAR-9B-RL-RoboDojo](https://arxiv.org/abs/2612.22941) | 9B | JSON | **0.4** | 0.0 | 0.7 | [csv](data/robodojo-realtime/results/spar-9b-rl-robodojo.csv) |

<!-- robodojo-realtime-scores:end -->

A score depends on what the agent ran on: `notes` in [`agents.json`](data/robodojo-realtime/agents.json) says so. It is not comparable with the RoboDojo table, which has all 42 tasks.

**Open for submissions.** Our compute is limited, so we cannot evaluate every agent ourselves. [Submit your results](submission/robodojo-realtime/SUBMIT.md), and everyone can easily look them up and cite them.

## Data

```text
data/<benchmark>/
  results/<agent>.csv   one row per sample: 1 passed, 0 failed
  agents.json           name, size, interface, links and notes of each agent
  tasks.csv             the tasks
```

```csv
sample,success
spatial-00-00,1
spatial-00-01,1
```

Prompts, model outputs and 3D replays are on the [website](https://leaderboard.ieai.cc/), where you can open the rollouts one by one. Here, only the samples in [`example/`](example) have traces and states.

A sample is `<suite>-<task>-<initial state>`. `spatial-00-07` is LIBERO-Spatial, task 0, initial state 7, in LIBERO's default task order and with its own init-state files.

| Suite | In LIBERO |
|---|---|
| `spatial` | `libero_spatial` |
| `object` | `libero_object` |
| `goal` | `libero_goal` |
| `long` | `libero_10` |

For RoboDojo, a sample is `<config>-<layout>`: `stack_bowls-07` is layout 7 of `stack_bowls`. [`tasks.csv`](data/robodojo/tasks.csv) has all 54 configs and their dimensions.

For RoboLab-120, a sample is `<task>-<run>`: `BananaInBowlTask-07` is run 7 of `BananaInBowlTask`. [`tasks.csv`](data/robolab/tasks.csv) has all 120 tasks and their difficulty.

For RoboDojo Real-time, samples are named as for RoboDojo. [`tasks.csv`](data/robodojo-realtime/tasks.csv) has its 5 tasks.

### Score a subset

Pick the samples a paper used and average them. This scores initial states 11–16 of every task:

```python
import csv

def load(agent):
    with open(f"data/libero/results/{agent}.csv") as f:
        return {row["sample"]: int(row["success"]) for row in csv.DictReader(f)}

results = load("captain-4b")
subset = [s for s in results if 11 <= int(s.split("-")[2]) <= 16]
print(f"{100 * sum(results[s] for s in subset) / len(subset):.1f}% of {len(subset)}")
```

## Submit

Put your run in one folder, upload it to Hugging Face and [open a pull request](SUBMIT.md#3-open-a-pull-request) with the scores. We verify it, then add it here and to the site.

| Benchmark | Samples to submit | |
|---|---:|---|
| [LIBERO](submission/libero/SUBMIT.md) | **2,000** | 40 tasks × 50 init states, once each |
| [RoboDojo](submission/robodojo/SUBMIT.md) | **2,100** | 42 tasks × 50 layouts, once each |
| [RoboLab-120](submission/robolab/SUBMIT.md) | **1,200** | 120 tasks × 10 runs |
| [RoboDojo Real-time](submission/robodojo-realtime/SUBMIT.md) | **250** | 5 tasks × 50 layouts, once each |

**Full runs only:** we do not take a part of a benchmark. Already ran it, or did a rollout crash? [How much to run](SUBMIT.md#how-much-to-run) says what has to be run again.

| | |
|---|---|
| [`SUBMIT.md`](SUBMIT.md) | the steps and the files, the same for every benchmark; a coding agent can follow it too |
| [`submission/libero/SUBMIT.md`](submission/libero/SUBMIT.md) | LIBERO: its samples, its own fields and how to record its states |
| [`submission/robodojo/SUBMIT.md`](submission/robodojo/SUBMIT.md) | the same for RoboDojo, with the [recorder](submission/robodojo/recorder.py) for its 3D replays |
| [`submission/robolab/SUBMIT.md`](submission/robolab/SUBMIT.md) | the same for RoboLab-120, with its own [recorder](submission/robolab/recorder.py) |
| [`submission/robodojo-realtime/SUBMIT.md`](submission/robodojo-realtime/SUBMIT.md) | what is different from RoboDojo, with [`realtime.py`](submission/robodojo-realtime/realtime.py), which times each reply and lets the world go on |
| [`check.py`](check.py) | checks the folder you submit, prints its scores and writes the CSV for the pull request |
| [`example/`](example) | two real samples each of [LIBERO](example/libero), [RoboDojo](example/robodojo) and [RoboLab-120](example/robolab) in the submission format |

Found a wrong result? [Open an issue](https://github.com/Littleor/RUA-Leaderboards/issues) with the agent and the sample id.

## Badge

Every agent with results here has a badge with its rank. Put it in your README with one line, using your agent's `id` from [`agents.json`](data/libero/agents.json):

[![TurboRUA-RL on the RUA Leaderboard](https://raw.githubusercontent.com/Littleor/RUA-Leaderboards/badges/libero/turborua-4b-rl.svg)](https://leaderboard.ieai.cc/model/turborua-4b-rl/)

```markdown
[![TurboRUA-RL on the RUA Leaderboard](https://raw.githubusercontent.com/Littleor/RUA-Leaderboards/badges/libero/turborua-4b-rl.svg)](https://leaderboard.ieai.cc/model/turborua-4b-rl/)
```

There are two more, with the rank among the agents of the same size and among those of the same type. Add `/size` or `/type` after the `id`, and link them to the board with that filter on:

[![TurboRUA-RL on the RUA Leaderboard (4B models)](https://raw.githubusercontent.com/Littleor/RUA-Leaderboards/badges/libero/turborua-4b-rl/size.svg)](https://leaderboard.ieai.cc/?size=4B#board)
[![CaPtain-4B on the RUA Leaderboard (Code as policy)](https://raw.githubusercontent.com/Littleor/RUA-Leaderboards/badges/libero/captain-4b/type.svg)](https://leaderboard.ieai.cc/?type=code#board)

```markdown
[![TurboRUA-RL on the RUA Leaderboard (4B models)](https://raw.githubusercontent.com/Littleor/RUA-Leaderboards/badges/libero/turborua-4b-rl/size.svg)](https://leaderboard.ieai.cc/?size=4B#board)
```

- [**All badges**](https://github.com/Littleor/RUA-Leaderboards/tree/badges#readme), each with its line to copy. Your agent's page on the website has them too.
- The rank updates by itself when the leaderboard changes.
- It follows the reader's light or dark theme.

## Citation

If you use the RUA Leaderboard, please cite [TurboRUA](https://arxiv.org/abs/2612.21840), the work it was released with.

```bibtex
@misc{zhang2026thinkfasteractbetter,
  title         = {Think Faster, Act Better: Scaling Down Tool-Free Robot-Use Agents},
  author        = {Dengming Zhang and Jun-Tao Tang and Kengyi Wang and Xiru Hu and Chenyu Wang and Minghao Liu and Enrong Xie and Yilin Yang and Mingda Chen},
  year          = {2026},
  eprint        = {2612.21840},
  archivePrefix = {arXiv},
  primaryClass  = {cs.RO},
  url           = {https://arxiv.org/abs/2612.21840}
}
```
