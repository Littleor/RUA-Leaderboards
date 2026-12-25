"""Records everything that moves in a RoboLab episode, at full precision, so that it can be shown again in 3D without
the simulator.

    recorder = Recorder(env)          # RobolabEnv, after the last reset, before the first action
    recorder.step(action)             # after every env.step(action)
    recorder.save("states/BananaInBowlTask-00.npz", "scenes/BananaInBowlTask.usdc")

With several parallel environments, use one recorder for each: Recorder(env, env_id=3). It stops by itself once its
environment has ended, which RoboLab then holds still.

``scene`` (USD) is the task's scene: every object, light, camera and material, with references into RoboLab's own
assets. It is the same for every episode of a task, so one file per task is enough. ``states`` (npz) is where things
are. Row 0 is the start, row t the state after control step t (15 Hz, the rate RoboLab acts at). Nothing is rounded:
poses are PhysX's own float32 values. Positions count from the environment's own origin, as in RoboLab's HDF5 files.

    bodies            (B,)          prim path of every rigid body, robot links included, as in the scene
    poses             (T+1, B, 7)   position (m) and orientation (w, x, y, z)
    velocities        (T+1, B, 6)   linear and angular velocity
    joints/<i>/...                  per articulation: root, names, positions, velocities and position targets
    actions           (T, A)        what env.step() was given
    scores            (T+1,)        RoboLab's subtask score so far, 0 to 1
    task, instruction, hz, ended    the task's name, its instruction, control steps per second, and how RoboLab ended the
                                    episode: "success", "time_limit" or "" if the agent stopped before that

The recorder only reads. It is never shown to the agent.
"""
from __future__ import annotations

import os
from pathlib import Path

import numpy as np


def _numpy(x):
    if hasattr(x, "detach"):
        x = x.detach().cpu()
    return np.array(x.numpy() if hasattr(x, "numpy") else x)


class Recorder:
    def __init__(self, env, env_id=0):
        import omni.usd
        from isaacsim.core.simulation_manager import SimulationManager
        from pxr import UsdPhysics

        self.env, self.env_id = env, env_id
        self.stage = omni.usd.get_context().get_stage()
        self.origin = _numpy(env.scene.env_origins[env_id]).astype(np.float32)
        self.prefix, self.own = f"/World/envs/env_{env_id}/", "/World/envs/env_0/"  # every environment is written as env_0
        view = SimulationManager.get_physics_sim_view()

        bodies, roots = [], []
        for prim in self.stage.Traverse():
            path = prim.GetPath().pathString
            if not path.startswith(self.prefix):
                continue
            if prim.HasAPI(UsdPhysics.RigidBodyAPI) and UsdPhysics.RigidBodyAPI(prim).GetRigidBodyEnabledAttr().Get() is not False:
                bodies.append(path)
            if prim.HasAPI(UsdPhysics.ArticulationRootAPI):
                roots.append(path)
        self.body_view = view.create_rigid_body_view(bodies)
        self.bodies = list(self.body_view.prim_paths)
        if sorted(self.bodies) != sorted(bodies):
            raise RuntimeError(f"PhysX has no body for {sorted(set(bodies) - set(self.bodies))}")
        self.articulations = []
        for root in roots:
            joints = view.create_articulation_view(root)
            if joints is not None and joints.count == 1 and joints.max_dofs > 0:
                self.articulations.append((root, list(joints.shared_metatype.dof_names), joints))

        self.poses, self.velocities, self.actions, self.scores = [], [], [], []
        self.joints = [{"positions": [], "velocities": [], "targets": []} for _ in self.articulations]
        self.ended = ""
        self._read()

    def _score(self):
        from robolab.core.logging.results import get_all_env_subtask_infos

        infos = get_all_env_subtask_infos(self.env) or []
        score = infos[self.env_id].get("score") if len(infos) > self.env_id else None
        return float("nan") if score is None else float(score)

    def _read(self):
        pose = _numpy(self.body_view.get_transforms()).reshape(-1, 7).astype(np.float32)
        pose[:, :3] -= self.origin
        self.poses.append(pose[:, [0, 1, 2, 6, 3, 4, 5]])  # PhysX gives x, y, z, w
        self.velocities.append(_numpy(self.body_view.get_velocities()).reshape(-1, 6).astype(np.float32))
        for (_, _, view), log in zip(self.articulations, self.joints):
            log["positions"].append(_numpy(view.get_dof_positions()).reshape(-1).astype(np.float32))
            log["velocities"].append(_numpy(view.get_dof_velocities()).reshape(-1).astype(np.float32))
            log["targets"].append(_numpy(view.get_dof_position_targets()).reshape(-1).astype(np.float32))
        self.scores.append(self._score())

    def step(self, action):
        if self.ended:
            return
        self.actions.append(_numpy(action).reshape(self.env.num_envs, -1)[self.env_id].astype(np.float32))
        self._read()
        success = self.env.get_env_results()[self.env_id]["success"]  # None while the episode runs
        if success is not None:
            self.ended = "success" if success else "time_limit"
            if success:
                self.scores[-1] = 1.0

    def arrays(self):
        name = lambda path: self.own + path[len(self.prefix):]  # noqa: E731
        cfg = self.env.cfg
        out = {
            "bodies": np.array([name(p) for p in self.bodies]), "poses": np.array(self.poses), "velocities": np.array(self.velocities),
            "actions": np.array(self.actions, dtype=np.float32), "scores": np.array(self.scores), "hz": np.array(1.0 / self.env.step_dt),
            "task": np.array(str(getattr(cfg, "_task_name", type(cfg).__name__))), "instruction": np.array(str(cfg.instruction)), "ended": np.array(self.ended),
        }
        for i, ((root, names, _), log) in enumerate(zip(self.articulations, self.joints)):
            out[f"joints/{i}/root"], out[f"joints/{i}/names"] = np.array(name(root)), np.array(names)
            for key, rows in log.items():
                out[f"joints/{i}/{key}"] = np.array(rows)
        return out

    def save(self, states_path, scene_path=None):
        """Writes the states, and the task's scene unless it is there already."""
        states_path = Path(states_path)
        states_path.parent.mkdir(parents=True, exist_ok=True)
        part = states_path.with_name(states_path.name + ".part")
        with open(part, "wb") as f:
            np.savez_compressed(f, **self.arrays())
        os.replace(part, states_path)
        if scene_path is not None and not Path(scene_path).exists():
            save_scene(self.stage, scene_path)


def save_scene(stage, path):
    """The stage's own layers as one, its references kept and made relative to RoboLab's folder: "assets/..."."""
    import robolab.constants
    from pxr import Gf, UsdUtils

    assets = os.path.realpath(os.path.join(os.path.dirname(robolab.constants.__file__), "..", "assets")) + "/"
    layer = UsdUtils.FlattenLayerStack(stage)
    envs = layer.GetPrimAtPath("/World/envs")
    for name in [p.name for p in envs.nameChildren if p.name != "env_0"]:  # the same scene again, for the parallel environments
        del envs.nameChildren[name]
    place = layer.GetAttributeAtPath("/World/envs/env_0.xformOp:translate")
    if place is not None:  # with parallel environments env_0 stands off the origin that the poses count from
        place.default = Gf.Vec3d(0, 0, 0)

    def portable(p):
        full = os.path.realpath(p) if p.startswith("/") else p
        return "assets/" + full[len(assets):] if full.startswith(assets) else p

    UsdUtils.ModifyAssetPaths(layer, portable)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_name(f"part{os.getpid()}.{path.name}")  # the extension names the format
    layer.Export(str(part))
    os.replace(part, path)
