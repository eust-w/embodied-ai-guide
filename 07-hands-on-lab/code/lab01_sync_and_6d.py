"""Lab 01: Hardware Time-Sync Compensation, Idle-Frame Trimming, 6D Rotation & Quantile Norm.
Run: python3 lab01_sync_and_6d.py
"""
import numpy as np


def rotmat_to_6d(R: np.ndarray) -> np.ndarray:
    return np.concatenate([R[..., :, 0], R[..., :, 1]], axis=-1)


def rot6d_to_rotmat(d6: np.ndarray) -> np.ndarray:
    a1, a2 = d6[..., :3], d6[..., 3:6]
    b1 = a1 / (np.linalg.norm(a1, axis=-1, keepdims=True) + 1e-8)
    b2 = a2 - np.sum(b1 * a2, axis=-1, keepdims=True) * b1
    b2 = b2 / (np.linalg.norm(b2, axis=-1, keepdims=True) + 1e-8)
    b3 = np.cross(b1, b2, axis=-1)
    return np.stack([b1, b2, b3], axis=-1)


def align_camera_to_joints(cam_ts: np.ndarray, joint_ts: np.ndarray, joints: np.ndarray, cam_lag_sec: float = 0.065) -> np.ndarray:
    true_exposure_ts = cam_ts - cam_lag_sec
    aligned = np.empty((len(true_exposure_ts), joints.shape[1]), dtype=np.float64)
    for d in range(joints.shape[1]):
        aligned[:, d] = np.interp(true_exposure_ts, joint_ts, joints[:, d])
    return aligned


def trim_idle_frames(actions: np.ndarray, delta_thresh: float = 1e-3, min_idle_run: int = 10) -> np.ndarray:
    norms = np.linalg.norm(np.diff(actions, axis=0, prepend=actions[:1]), axis=-1)
    is_idle = norms < delta_thresh
    keep = np.ones(len(actions), dtype=bool)
    run_start = None
    for i, idle in enumerate(is_idle):
        if idle and run_start is None:
            run_start = i
        elif not idle and run_start is not None:
            if i - run_start >= min_idle_run:
                keep[run_start:i] = False
            run_start = None
    if run_start is not None and len(actions) - run_start >= min_idle_run:
        keep[run_start:] = False
    return keep


def quantile_normalize(x: np.ndarray, q_low: float = 1.0, q_high: float = 99.0):
    lo = np.percentile(x, q_low, axis=0)
    hi = np.percentile(x, q_high, axis=0)
    scale = np.maximum(hi - lo, 1e-6)
    return np.clip(2.0 * (x - lo) / scale - 1.0, -1.5, 1.5), lo, hi


if __name__ == "__main__":
    rng = np.random.default_rng(42)
    q, _ = np.linalg.qr(rng.normal(size=(5, 3, 3)))
    for i in range(len(q)):
        if np.linalg.det(q[i]) < 0:
            q[i, :, 0] *= -1
    max_err = np.max(np.abs(q - rot6d_to_rotmat(rotmat_to_6d(q))))
    print(f"[6D Rotation] round-trip max error: {max_err:.2e}")

    joint_ts = np.linspace(0, 5.0, 1001)
    joints = np.stack([np.sin(2.0 * joint_ts), np.cos(1.5 * joint_ts)], axis=-1)
    cam_ts = np.linspace(0.1, 4.9, 145)
    aligned = align_camera_to_joints(cam_ts, joint_ts, joints, cam_lag_sec=0.065)
    print(f"[Time Sync] aligned {len(aligned)} camera frames to true exposure timestamps.")

    traj = np.cumsum(rng.normal(scale=0.02, size=(120, 7)), axis=0)
    traj[40:65] = traj[39]
    traj[90, 0] += 50.0
    keep_mask = trim_idle_frames(traj, delta_thresh=1e-4, min_idle_run=10)
    normed, _, _ = quantile_normalize(traj[keep_mask])
    print(f"[Data CI] kept {keep_mask.sum()}/{len(traj)} active frames; normed range: [{normed.min():.2f}, {normed.max():.2f}]")
