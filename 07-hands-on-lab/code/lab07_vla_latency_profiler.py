"""Lab 07: End-to-End VLA Deployment Latency Profiler (P50 / P95 / P99 Budget Audit).
Simulates realistic camera capture, resize/encode, network jitter, and model inference stages.
Run: python3 lab07_vla_latency_profiler.py
"""
import numpy as np


def simulate_pipeline_latencies(n_iters: int = 1000, mode: str = "edge_hybrid", seed: int = 7) -> dict:
    rng = np.random.default_rng(seed)
    # 1. Global-shutter camera exposure + readout (ms)
    t_cam = rng.uniform(12.0, 18.0, size=n_iters)

    if mode == "naive_cloud_python":
        # Python PIL resize + office Wi-Fi jitter + uncompiled FP16 model
        t_pre = rng.normal(18.0, 4.0, size=n_iters).clip(8.0, 40.0)
        t_net = rng.lognormal(mean=np.log(28.0), sigma=0.55, size=n_iters)  # heavy tail Wi-Fi spikes!
        t_inf = rng.normal(95.0, 12.0, size=n_iters).clip(65.0, 180.0)
    elif mode == "edge_hybrid":
        # CUDA zero-copy resize + wired LAN + TensorRT FP8 + Flow Matching
        t_pre = rng.normal(2.2, 0.4, size=n_iters).clip(1.2, 5.0)
        t_net = rng.normal(3.5, 0.8, size=n_iters).clip(1.5, 9.0)
        t_inf = rng.normal(38.0, 3.0, size=n_iters).clip(30.0, 55.0)
    else:
        raise ValueError(f"Unknown mode: {mode}")

    t_bus = rng.uniform(1.5, 3.0, size=n_iters)
    total = t_cam + t_pre + t_net + t_inf + t_bus
    return {
        "mode": mode,
        "p50_ms": float(np.percentile(total, 50)),
        "p95_ms": float(np.percentile(total, 95)),
        "p99_ms": float(np.percentile(total, 99)),
        "max_ms": float(np.max(total)),
        "deadline_miss_100ms_pct": float(np.mean(total > 100.0) * 100.0),
    }


if __name__ == "__main__":
    for m in ["naive_cloud_python", "edge_hybrid"]:
        stats = simulate_pipeline_latencies(mode=m)
        print(
            f"[{stats['mode']:18s}] P50={stats['p50_ms']:6.1f}ms | P95={stats['p95_ms']:6.1f}ms | "
            f"P99={stats['p99_ms']:6.1f}ms | >100ms_miss={stats['deadline_miss_100ms_pct']:5.1f}%"
        )
