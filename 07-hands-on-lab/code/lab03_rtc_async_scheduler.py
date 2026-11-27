"""Lab 03: Real-Time Chunking (RTC) Prefix-Constrained Async Chunk Blending.
Run: python3 lab03_rtc_async_scheduler.py
"""
import numpy as np


def naive_async_switch(chunk_a: np.ndarray, chunk_b: np.ndarray, switch_idx: int) -> np.ndarray:
    return np.concatenate([chunk_a[:switch_idx], chunk_b], axis=0)


def rtc_inpainted_chunk(committed_prefix: np.ndarray, new_raw_chunk: np.ndarray, blend_steps: int = 6) -> np.ndarray:
    p_len = len(committed_prefix)
    guided = new_raw_chunk.copy()
    guided[:p_len] = committed_prefix
    err = committed_prefix[-1] - new_raw_chunk[p_len - 1]
    for k in range(blend_steps):
        if p_len + k < len(guided):
            guided[p_len + k] += (1.0 - (k + 1) / (blend_steps + 1)) * err
    return guided


def max_jerk_jump(traj: np.ndarray) -> float:
    return float(np.max(np.linalg.norm(np.diff(np.diff(traj, axis=0), axis=0), axis=-1)))


if __name__ == "__main__":
    t = np.linspace(0, 1.0, 20)[:, None]
    chunk_1 = np.sin(2.0 * np.pi * t) * np.ones((1, 7))
    chunk_2_raw = np.sin(2.0 * np.pi * (t + 0.12)) * np.ones((1, 7)) + 0.18
    switch_idx, committed_len = 10, 5
    naive_traj = naive_async_switch(chunk_1, chunk_2_raw, switch_idx)
    rtc_c2 = rtc_inpainted_chunk(chunk_1[switch_idx - committed_len : switch_idx], chunk_2_raw)
    rtc_traj = np.concatenate([chunk_1[: switch_idx - committed_len], rtc_c2], axis=0)
    print(f"[Naive Async] max acceleration jump: {max_jerk_jump(naive_traj):.4f}")
    print(f"[RTC Smooth ] max acceleration jump: {max_jerk_jump(rtc_traj):.4f}")
