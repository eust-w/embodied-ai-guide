"""Lab 04: Deterministic 1000Hz System 0 Safety Shield (Clamping, Slew-Rate, Watchdog, Impedance).
Run: python3 lab04_system0_safety_shield.py
"""
import numpy as np


class System0SafetyShield:
    def __init__(self, q_min: np.ndarray, q_max: np.ndarray, max_vel: np.ndarray, dt: float = 0.001, watchdog_timeout_sec: float = 0.15):
        self.q_min = q_min
        self.q_max = q_max
        self.max_vel = max_vel
        self.dt = dt
        self.watchdog_timeout_sec = watchdog_timeout_sec
        self.last_cmd = None

    def step(self, q_curr: np.ndarray, q_target_raw: np.ndarray, time_since_last_vla_sec: float, ext_torque_norm: float, torque_limit: float = 45.0):
        if time_since_last_vla_sec > self.watchdog_timeout_sec:
            return (q_curr if self.last_cmd is None else self.last_cmd), "WATCHDOG_HOLD"
        if ext_torque_norm > torque_limit:
            compliant_q = 0.9 * q_curr + 0.1 * q_target_raw
            self.last_cmd = compliant_q
            return compliant_q, "COMPLIANCE_YIELD"
        q_clamped = np.clip(q_target_raw, self.q_min, self.q_max)
        ref = q_curr if self.last_cmd is None else self.last_cmd
        q_safe = ref + np.clip(q_clamped - ref, -self.max_vel * self.dt, self.max_vel * self.dt)
        self.last_cmd = q_safe
        return q_safe, "OK"


if __name__ == "__main__":
    shield = System0SafetyShield(np.full(7, -2.5), np.full(7, 2.5), np.full(7, 3.0), dt=0.001)
    q_curr = np.zeros(7)
    q_safe, status = shield.step(q_curr, np.full(7, 10.0), 0.02, 5.0)
    print(f"[Hallucination Test] status={status}, max_step={np.max(np.abs(q_safe)):.4f} rad")
    q_hold, status2 = shield.step(q_safe, np.full(7, 1.0), 0.20, 5.0)
    print(f"[Watchdog Test]      status={status2}, held_at={q_hold[0]:.4f}")
    _, status3 = shield.step(q_safe, np.full(7, 1.0), 0.01, 62.0)
    print(f"[Collision Test]     status={status3}")
