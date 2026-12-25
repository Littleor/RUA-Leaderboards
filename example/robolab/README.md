# Example: PEAR-27B

Two real RoboLab-120 episodes of [PEAR-27B](https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only), which we ran and recorded, in the format that [SUBMIT.md](../../SUBMIT.md) and the [RoboLab-120 guide](../../submission/robolab/SUBMIT.md) ask for. A full submission has all 1,200.

| Sample | Task | Result |
|---|---|---|
| `PickUpBluePitcherTask-00` | Pick up the large blue pitcher | success after 68 steps, 6 turns |
| `BowlStackingLeftOnRightTask-00` | Stack the left bowl on the right bowl | failure after 300 steps, 21 turns, with a subtask score of 0 |

| File | |
|---|---|
| [`submission.json`](submission.json) | the agent and how it was run |
| [`results.jsonl`](results.jsonl) | one line per sample |
| [`traces/`](traces) | what the model read, wrote and called, turn by turn |
| [`states/`](states) | everything that moves, at every control step |
| [`scenes/`](scenes) | each task's scene, once for all its runs |

**The camera images are left out**: this run did not keep them. The traces still mark where the model saw one (`over_shoulder`, `wrist`), but without a `path`. Include yours.
