"""Lab 02: Minimal PyTorch Flow Matching Action Expert (pi0-style Continuous Action Chunking).
Run: python3 lab02_flow_matching_vla.py
"""
try:
    import torch
    import torch.nn as nn
except ImportError:
    print("[Flow Matching VLA] PyTorch not installed in this lightweight container; script syntax ready for GPU env.")
    raise SystemExit(0)


class FlowMatchingActionExpert(nn.Module):
    def __init__(self, cond_dim: int = 128, horizon: int = 16, action_dim: int = 7, hidden: int = 256):
        super().__init__()
        self.horizon = horizon
        self.action_dim = action_dim
        in_dim = horizon * action_dim + cond_dim + 1
        self.net = nn.Sequential(
            nn.Linear(in_dim, hidden),
            nn.SiLU(),
            nn.Linear(hidden, hidden),
            nn.SiLU(),
            nn.Linear(hidden, horizon * action_dim),
        )

    def forward(self, x_t: torch.Tensor, t: torch.Tensor, cond: torch.Tensor) -> torch.Tensor:
        b = x_t.shape[0]
        v = self.net(torch.cat([x_t.reshape(b, -1), cond, t.view(b, 1)], dim=-1))
        return v.reshape(b, self.horizon, self.action_dim)

    def compute_loss(self, x_1: torch.Tensor, cond: torch.Tensor) -> torch.Tensor:
        b = x_1.shape[0]
        x_0 = torch.randn_like(x_1)
        t = torch.rand(b, device=x_1.device)
        x_t = (1.0 - t.view(b, 1, 1)) * x_0 + t.view(b, 1, 1) * x_1
        return torch.mean((self.forward(x_t, t, cond) - (x_1 - x_0)) ** 2)

    @torch.no_grad()
    def sample_chunk(self, cond: torch.Tensor, steps: int = 8) -> torch.Tensor:
        b = cond.shape[0]
        x = torch.randn(b, self.horizon, self.action_dim, device=cond.device)
        dt = 1.0 / steps
        for k in range(steps):
            x = x + dt * self.forward(x, torch.full((b,), k * dt, device=cond.device), cond)
        return x


if __name__ == "__main__":
    torch.manual_seed(0)
    expert = FlowMatchingActionExpert(cond_dim=64, horizon=16, action_dim=7)
    opt = torch.optim.AdamW(expert.parameters(), lr=3e-4)
    for _ in range(200):
        cond = torch.randn(32, 64)
        sign = torch.sign(cond[:, :1]).unsqueeze(-1)
        target = sign * torch.sin(3.14 * torch.linspace(0, 1, 16).view(1, 16, 1)).expand(32, 16, 7)
        loss = expert.compute_loss(target, cond)
        opt.zero_grad()
        loss.backward()
        opt.step()
    sample = expert.sample_chunk(torch.ones(1, 64), steps=8)
    print(f"[Flow Matching VLA] final loss: {loss.item():.4f}, sampled chunk shape: {tuple(sample.shape)}")
