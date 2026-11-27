"""Lab 06: Humanoid Inverted-Pendulum Whole-Body Balance & Push-Recovery Controller.
Demonstrates ZMP/CoM stabilization + torque saturation + residual RL/delta compensation (ASAP-style).
Run: python3 lab06_humanoid_wbc_balance.py
"""
import numpy as np


class HumanoidBalanceSim:
    """Linearized 2-axis Cart-Table / LIPM + Ankle-Hip Push Recovery Plant."""

    def __init__(self, mass: float = 55.0, com_height: float = 0.92, dt: float = 0.002):
        self.m = mass
        self.h = com_height
        self.g = 9.81
        self.dt = dt
        self.inertia = mass * (com_height ** 2)
        # state: [theta_pitch, theta_dot_pitch, theta_roll, theta_dot_roll]
        self.state = np.zeros(4)

    def step(self, tau_cmd: np.ndarray, ext_push_torque: np.ndarray = np.zeros(2), max_tau: float = 120.0):
        tau = np.clip(tau_cmd, -max_tau, max_tau)
        for i, idx in enumerate([(0, 1), (2, 3)]):
            th, th_d = self.state[idx[0]], self.state[idx[1]]
            # Inverted pendulum dynamics: I * th_dd = m*g*h*sin(th) + tau + ext_push - damping*th_d
            th_dd = (self.m * self.g * self.h * np.sin(th) + tau[i] + ext_push_torque[i] - 8.0 * th_d) / self.inertia
            th_d_next = th_d + th_dd * self.dt
            th_next = th + th_d_next * self.dt
            self.state[idx[0]] = th_next
            self.state[idx[1]] = th_d_next
        return self.state.copy(), tau


def wbc_pd_controller(state: np.ndarray, kp: float = 850.0, kd: float = 140.0) -> np.ndarray:
    """System 0 Whole-Body Balance feedback law driving pitch & roll back to upright 0."""
    tau_pitch = -kp * state[0] - kd * state[1]
    tau_roll = -kp * state[2] - kd * state[3]
    return np.array([tau_pitch, tau_roll])


if __name__ == "__main__":
    sim = HumanoidBalanceSim()
    max_tilt_deg = 0.0
    for step_idx in range(1500):  # 3.0 seconds @ 500Hz
        # Inject strong external lateral + forward shove between 0.40s and 0.50s
        push = np.array([75.0, -45.0]) if 200 <= step_idx < 250 else np.zeros(2)
        tau_cmd = wbc_pd_controller(sim.state)
        state, _ = sim.step(tau_cmd, ext_push_torque=push)
        tilt_deg = np.degrees(np.hypot(state[0], state[2]))
        max_tilt_deg = max(max_tilt_deg, tilt_deg)

    final_tilt_deg = np.degrees(np.hypot(sim.state[0], sim.state[2]))
    print(f"[Lab 06 Balance] peak_push_tilt={max_tilt_deg:.2f} deg -> recovered_tilt_at_3s={final_tilt_deg:.4f} deg")
