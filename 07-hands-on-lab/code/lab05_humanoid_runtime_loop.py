"""Lab 05: Full-Stack AGI Humanoid Runtime Blueprint (System 2 + System 1 RTC + System 0).
Run: python3 lab05_humanoid_runtime_loop.py
"""
import numpy as np
from lab03_rtc_async_scheduler import rtc_inpainted_chunk
from lab04_system0_safety_shield import System0SafetyShield


class MockSystem2Brain:
    def __init__(self):
        self.subtasks = ["approach_mug", "grasp_mug", "place_on_tray"]
        self.idx = 0

    def step(self, step_count: int) -> str:
        if step_count > 0 and step_count % 200 == 0 and self.idx < len(self.subtasks) - 1:
            self.idx += 1
        return self.subtasks[self.idx]


class MockSystem1Cerebellum:
    def infer_chunk(self, q_curr: np.ndarray, subtask: str) -> np.ndarray:
        goal_offset = {"approach_mug": 0.3, "grasp_mug": 0.6, "place_on_tray": 0.1}[subtask]
        t = np.linspace(0, 1, 16)[:, None]
        return q_curr[None, :] + t * (goal_offset - q_curr[None, :])


def run_humanoid_simulation(total_ms: int = 600):
    brain = MockSystem2Brain()
    cerebellum = MockSystem1Cerebellum()
    shield = System0SafetyShield(np.full(7, -2.5), np.full(7, 2.5), np.full(7, 4.0), dt=0.001)
    q_curr = np.zeros(7)
    current_subtask = brain.step(0)
    active_chunk = cerebellum.infer_chunk(q_curr, current_subtask)
    chunk_cursor, last_vla_ms, statuses = 0, 0, {}

    for ms in range(total_ms):
        if ms % 200 == 0:
            current_subtask = brain.step(ms)
        if ms % 20 == 0:
            if chunk_cursor >= 10:
                committed = active_chunk[chunk_cursor - 3 : chunk_cursor]
                active_chunk = rtc_inpainted_chunk(committed, cerebellum.infer_chunk(q_curr, current_subtask), blend_steps=4)
                chunk_cursor, last_vla_ms = 3, ms
            target_q = active_chunk[min(chunk_cursor, len(active_chunk) - 1)]
            chunk_cursor += 1
        ext_torque = 55.0 if 350 <= ms < 355 else 4.0
        q_safe, status = shield.step(q_curr, target_q, (ms - last_vla_ms) / 1000.0, ext_torque)
        statuses[status] = statuses.get(status, 0) + 1
        q_curr = 0.85 * q_curr + 0.15 * q_safe

    print(f"[Full Runtime 600ms] final subtask='{current_subtask}', final q[0]={q_curr[0]:.3f}, status_counts={statuses}")


if __name__ == "__main__":
    run_humanoid_simulation()
