# Submit RoboLab-120 results

[`SUBMIT.md`](../../SUBMIT.md) has the three steps and the files every benchmark shares. Read it first; this page adds what is particular to [RoboLab](https://research.nvidia.com/labs/srl/projects/robolab).

**We need your runs.** Online 3D replay is already fully supported for RoboLab-120, and the board is open for submissions. Once your results are here, others can look them up, replay them and cite your paper.

**Before you run,** add the [recorder](#states-and-scenes): `states/` and `scenes/` are recorded while the agent runs.

## How much to run

**1,200 samples:** 120 tasks × 10 runs. You can start with fewer runs of each task.

| | |
|---|---|
| **How often?** | 10 runs of each task: RoboLab asks for at least 10. If you made more, submit the first 10. |
| **Only a part of it?** | Yes, to start with: from 1 run of each task (120 samples), with the same runs for all 120 tasks. The board says how many of the 1,200 samples were run. |
| **Adding the other runs later?** | Only run what is missing. Name the new runs `01`, `02`, …, add them to the same dataset, raise `protocol.runs_per_task` and open a pull request with the new CSV. The runs you submitted stay as they are. |
| **Is the sampling seed fixed?** | Use another one for each run. Every run of a task starts from the same scene, so with the same seed the runs can repeat each other. |
| **The simulator or a server cut a run off?** | Make that run again. |
| **The agent failed, gave up or ran out of time?** | It is a failure. Do not run it again. |
| **Already ran it?** | No need to run the agent again. If you saved no states, [carry out the actions you logged](#states-and-scenes) once more and record them then. |

## Samples

A **sample** is `<task>-<run>`, e.g. `BananaInBowlTask-07`: one of RoboLab-120's 120 tasks by its class name, and a run from `00` to `09`, in the order you made them. The runs of a task differ in what the model samples and in small differences of the simulation.

[`example/robolab/`](../../example/robolab) has two real samples of PEAR-27B, one success and one failure, without their camera images. [`tasks.csv`](../../data/robolab/tasks.csv) lists the tasks.

## submission.json

Besides the [shared fields](../../SUBMIT.md#submissionjson):

| Field | |
|---|---|
| `protocol.runs_per_task` | how many runs of each task you submit, `10` for a full run |
| `protocol.instruction_type` | `"default"`, RoboLab's own wording. `"vague"` and `"specific"` are other experiments: they do not go on this board |
| `protocol.trained_on_eval_init_states` | `true` if training used RoboLab-120's scenes, else `false` |
| `software` | the commit of `robolab`, and the versions of `isaac_sim` and `isaac_lab` |

```json
{
  "benchmark": "robolab",
  "agent": {"name": "My-Agent", "params": "4B", "interface": "json", "links": {"paper": "...", "code": "...", "model": "..."}},
  "protocol": {
    "runs_per_task": 10,
    "instruction_type": "default",
    "sampling": {"temperature": 0.5, "top_p": 0.95},
    "trained_on_eval_init_states": false
  },
  "software": {
    "robolab": "ad45d4f974725d020f82c2b0d77d78533aeba2b3",
    "isaac_sim": "5.1.0",
    "isaac_lab": "2.3.2.post1"
  }
}
```

- If you changed a robot, camera, light, background or time limit, say so in `protocol.notes`.
- If the GPU that rendered the camera images has no RT cores (A100, H100), say so too: the images can differ.

## results.jsonl

```json
{"sample": "BananaInBowlTask-00", "success": true, "score": 1.0, "steps": 312, "turns": 14, "end_reason": "success"}
```

- `sample`, `success`, `score` and `steps` (control steps run, 15 per second) are required.
- `success` is what `env.get_env_results()` says at the end. An episode your agent gave up is a failure.
- `score` is 1 for a success, else RoboLab's subtask score, from 0 to 1.

## states and scenes

`states/<sample>.npz` holds everything that moves at every control step, `scenes/<task>.usdc` the task's scene, once for all its runs. [`recorder.py`](recorder.py) writes both. It works with any agent and only reads from the simulator:

```python
from recorder import Recorder

env.reset()
env.reset()                            # RoboLab's own loop resets twice
recorder = Recorder(env)               # before the first action
...
env.step(action)
recorder.step(action)                  # after every control step
...
recorder.save(f"states/{sample}.npz", f"scenes/{task}.usdc")
```

- **RoboLab's own runner:** put these lines into `run_episode` in `robolab/eval/episode.py`.
- **Parallel environments:** make one recorder for each, `Recorder(env, env_id=3)`. It stops by itself when its environment has ended.
- **States** hold the pose and velocity of every object and robot link, the joints and their targets, the actions and the subtask score. The head of `recorder.py` lists the arrays.
- **Scenes** refer to RoboLab's assets and hold none themselves. That is why we need the commit in `software.robolab`.

**Already ran without recording?** If you logged every action, carry them out again in the same version of RoboLab with the recorder on, and compare what you get with your log. Say so in `protocol.notes`. For a sample whose replay differs, add `"replay": {"calls_the_same": 12, "success": false}` to its line: how many calls came out as logged, and how the replay ended. `success` and `score` stay those of your own run.

## Scores

[`check.py`](../../check.py) prints the success rate and the score for all samples, as RoboLab reports them, and for its simple, moderate and complex tasks.

## How we verify success

Each recording has to start from its task's scene. We compare `results.jsonl` with the subtask score and the end that RoboLab gave in the recordings.

## Licences

Most of RoboLab's objects and scenes are CC BY-NC-SA 4.0. Your recordings only refer to them.
