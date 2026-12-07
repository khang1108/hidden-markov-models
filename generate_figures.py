"""Generate publication-quality figures for Presenter 2's HMM slides."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Palette aligned with theme.tex (CambridgeUS / UFT adaptation)
BLUE = "#005484"   # UFTblue / Rain / primary
TEAL = "#00897C"   # UFTgreen / Particles / Update
GOLD = "#FDB92E"   # UFTyellow / Sun / Landmarks
GRAY = "#848688"   # UFTgray / grid / annotations
CORAL = "#D94F3D"  # Highlight / Naive explosion / True robot
INK = "#182429"
PALE = "#F5F7F8"

OUT_DIR = Path(__file__).resolve().parent / "slide" / "img" / "generated"

plt.rcParams.update(
    {
        "font.sans-serif": ["DejaVu Sans", "Arial", "sans-serif"],
        "axes.edgecolor": GRAY,
        "axes.linewidth": 0.9,
        "axes.labelcolor": INK,
        "xtick.color": INK,
        "ytick.color": INK,
        "text.color": INK,
    }
)


def run_weather_filtering(observations):
    """Return list of (day, obs, prior_rain, posterior_rain) for Weather HMM."""
    A = np.array([[0.7, 0.3], [0.3, 0.7]])
    B = np.array([[0.9, 0.1], [0.2, 0.8]])
    b = np.array([0.5, 0.5])
    steps = []
    for t, obs in enumerate(observations):
        if t > 0:
            b = b @ A
        prior = b.copy()
        b = b * B[:, obs]
        b = b / b.sum()
        steps.append((t + 1, obs, float(prior[0]), float(b[0])))
    return steps


def plot_weather_filtering():
    observations = [0, 0, 1, 0, 0]  # 0 = Co o, 1 = Khong o
    obs_labels = ["Day 1\n(Thấy ô)", "Day 2\n(Thấy ô)", "Day 3\n(Không ô)", "Day 4\n(Thấy ô)", "Day 5\n(Thấy ô)"]
    steps = run_weather_filtering(observations)

    fig, ax = plt.subplots(figsize=(8.6, 3.65), dpi=300)
    fig.patch.set_facecolor("white")
    ax.set_facecolor(PALE)

    ax.axhline(0.5, color=GRAY, linestyle=":", linewidth=1.2, zorder=1)
    ax.text(1.05, 0.48, "50% (cân bằng)", fontsize=8.5, color=GRAY, va="top", ha="left")

    xs_pred, ys_pred = [], []
    xs_upd, ys_upd = [], []

    for idx, (day, _obs, prior_r, post_r) in enumerate(steps):
        x_p = day - 0.45
        x_u = float(day)
        xs_pred.append(x_p)
        ys_pred.append(prior_r)
        xs_upd.append(x_u)
        ys_upd.append(post_r)

        if idx > 0:
            # Transition drift from previous posterior to current predict
            ax.plot(
                [xs_upd[idx - 1], x_p],
                [ys_upd[idx - 1], prior_r],
                linestyle="--",
                color=GOLD,
                linewidth=2.0,
                zorder=2,
            )
        # Observation update from predict to posterior
        ax.plot(
            [x_p, x_u],
            [prior_r, post_r],
            linestyle="-",
            color=BLUE,
            linewidth=2.5,
            zorder=3,
        )

    ax.scatter(
        xs_pred,
        ys_pred,
        s=58,
        facecolor="white",
        edgecolor=GOLD,
        linewidth=2.2,
        zorder=4,
        label="Predict (trước khi xem ô)",
    )
    ax.scatter(
        xs_upd,
        ys_upd,
        s=70,
        facecolor=BLUE,
        edgecolor="white",
        linewidth=1.2,
        zorder=5,
        label="Update (sau khi có evidence)",
    )

    # Carefully placed value labels so no label touches markers or lines
    pred_offsets = [
        (0.0, -14, "center", "top"),     # Day 1 prior 50.0%
        (-0.04, -12, "right", "top"),    # Day 2 predict 62.7%
        (0.03, 9, "left", "bottom"),     # Day 3 predict 65.3%
        (0.05, -11, "left", "top"),      # Day 4 predict 37.6%
        (-0.03, -19, "center", "top"),    # Day 5 predict 59.2%
    ]
    upd_offsets = [
        (0.0, 9, "center", "bottom"),    # Day 1 post 81.8%
        (0.0, 9, "center", "bottom"),    # Day 2 post 88.3%
        (0.0, -13, "center", "top"),     # Day 3 post 19.1%
        (0.0, 9, "center", "bottom"),    # Day 4 post 73.1%
        (0.0, 9, "center", "bottom"),    # Day 5 post 86.7%
    ]

    for idx, (xp, yp, xu, yu) in enumerate(zip(xs_pred, ys_pred, xs_upd, ys_upd)):
        dx_p, dy_p, ha_p, va_p = pred_offsets[idx]
        ax.annotate(
            f"{yp * 100:.1f}%",
            xy=(xp, yp),
            xytext=(dx_p, dy_p),
            textcoords="offset points",
            ha=ha_p,
            va=va_p,
            fontsize=8.5,
            fontweight="bold",
            color="#B37B00",
        )
        dx_u, dy_u, ha_u, va_u = upd_offsets[idx]
        ax.annotate(
            f"{yu * 100:.1f}%",
            xy=(xu, yu),
            xytext=(dx_u, dy_u),
            textcoords="offset points",
            ha=ha_u,
            va=va_u,
            fontsize=9.0,
            fontweight="bold",
            color=BLUE,
        )

    ax.set_xticks([1, 2, 3, 4, 5])
    ax.set_xticklabels(obs_labels, fontsize=9.2, fontweight="bold")
    ax.set_xlim(0.32, 5.32)
    ax.set_ylim(0.0, 1.06)
    ax.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax.set_yticklabels(["0%", "25%", "50%", "75%", "100%"], fontsize=9)
    ax.set_ylabel("Xác suất mưa $P(\\mathrm{Rain} \\mid e_{1:t})$", fontsize=9.8, fontweight="bold")
    ax.set_title("Quỹ đạo niềm tin (Belief) qua 5 ngày quan sát Weather HMM", fontsize=11, fontweight="bold", color=BLUE, pad=8)

    ax.grid(axis="y", color="#DCE2E6", linewidth=0.8, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#D0D7DC", fontsize=8.8)

    plt.tight_layout()
    out_path = OUT_DIR / "weather_filtering.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    print(f"Saved {out_path}")


def plot_forward_complexity():
    T = np.arange(1, 16)
    naive_n2 = 2.0 ** T
    naive_n10 = 10.0 ** T
    dp_n2 = T * (2.0 ** 2)
    dp_n10 = T * (10.0 ** 2)

    fig, ax = plt.subplots(figsize=(5.6, 3.8), dpi=300)
    fig.patch.set_facecolor("white")
    ax.set_facecolor(PALE)

    ax.semilogy(T, naive_n10, color=CORAL, linewidth=2.4, linestyle="-", marker="o", markersize=4, label="Naive $N^T$ ($N=10$)")
    ax.semilogy(T, naive_n2, color=GOLD, linewidth=2.2, linestyle="--", marker="s", markersize=4, label="Naive $N^T$ ($N=2$)")
    ax.semilogy(T, dp_n10, color=BLUE, linewidth=2.5, linestyle="-", marker="^", markersize=4.5, label="Forward DP $T\\cdot N^2$ ($N=10$)")
    ax.semilogy(T, dp_n2, color=TEAL, linewidth=2.2, linestyle="-.", marker="d", markersize=4, label="Forward DP $T\\cdot N^2$ ($N=2$)")

    # Annotate gap at T=15, N=10
    ax.annotate(
        "",
        xy=(15, dp_n10[-1]),
        xytext=(15, naive_n10[-1]),
        arrowprops=dict(arrowstyle="<->", color=INK, lw=1.4, shrinkA=4, shrinkB=4),
    )
    ax.text(
        14.35,
        3e6,
        "Tại $T=15, N=10$:\n$10^{15}$ vs $1{,}500$ phép tính!",
        ha="right",
        va="center",
        fontsize=8.5,
        fontweight="bold",
        color=INK,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor=CORAL, linewidth=1.1),
    )

    ax.set_xlim(1, 15.6)
    ax.set_ylim(1, 3e15)
    ax.set_xticks([1, 3, 5, 7, 9, 11, 13, 15])
    ax.set_xlabel("Độ dài chuỗi quan sát $T$", fontsize=9.8, fontweight="bold")
    ax.set_ylabel("Số phép tính (thang log)", fontsize=9.8, fontweight="bold")
    ax.set_title("So sánh chi phí: Naive vs. Forward DP", fontsize=10.8, fontweight="bold", color=BLUE, pad=8)

    ax.grid(True, which="major", color="#DCE2E6", linewidth=0.8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#D0D7DC", fontsize=8.2)

    plt.tight_layout()
    out_path = OUT_DIR / "forward_complexity.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    print(f"Saved {out_path}")


def simulate_robot_pf(n_particles=200, n_steps=12, seed=42):
    """Run 2D robot localization with 4 landmarks using Particle Filtering."""
    rng = np.random.default_rng(seed)
    landmarks = np.array([[1.5, 1.5], [8.5, 1.5], [8.5, 8.5], [1.5, 8.5]])
    sigma_motion = 0.22
    sigma_obs = 0.80

    # Smooth curved trajectory across [0, 10]^2
    true_pos = np.array([2.0, 2.0])
    controls = []
    for t in range(n_steps):
        angle = 0.22 + 0.10 * t
        controls.append(np.array([0.62 * np.cos(angle * 0.65), 0.62 * np.sin(angle * 0.75)]))

    # Initial uniform particle cloud at t=0
    particles = rng.uniform(0.0, 10.0, size=(n_particles, 2))
    history = []

    def dists_to_landmarks(pts):
        # pts: (..., 2) -> (..., 4)
        diff = pts[..., None, :] - landmarks
        return np.linalg.norm(diff, axis=-1)

    est0 = particles.mean(axis=0)
    err0 = float(np.linalg.norm(est0 - true_pos))
    history.append(
        {
            "t": 0,
            "true_pos": true_pos.copy(),
            "particles": particles.copy(),
            "est": est0.copy(),
            "err": err0,
        }
    )

    for t, u in enumerate(controls, start=1):
        # True robot moves & emits noisy landmark distances
        true_pos = np.clip(true_pos + u + rng.normal(0.0, 0.08, size=2), 0.4, 9.6)
        z = dists_to_landmarks(true_pos) + rng.normal(0.0, sigma_obs, size=len(landmarks))

        # 1. Propagate
        particles = particles + u + rng.normal(0.0, sigma_motion, size=particles.shape)
        particles = np.clip(particles, 0.0, 10.0)

        # 2. Weight
        pred_z = dists_to_landmarks(particles)
        log_w = -0.5 * np.sum(((pred_z - z) / sigma_obs) ** 2, axis=1)
        log_w -= np.max(log_w)
        weights = np.exp(log_w)
        w_sum = np.sum(weights)
        if w_sum <= 1e-300 or not np.isfinite(w_sum):
            weights = np.full(n_particles, 1.0 / n_particles)
        else:
            weights /= w_sum

        # 3. Systematic resampling
        positions = (rng.random() + np.arange(n_particles)) / n_particles
        cumsum = np.cumsum(weights)
        cumsum[-1] = 1.0
        idx = np.searchsorted(cumsum, positions)
        particles = particles[idx]

        est = particles.mean(axis=0)
        err = float(np.linalg.norm(est - true_pos))
        history.append(
            {
                "t": t,
                "true_pos": true_pos.copy(),
                "particles": particles.copy(),
                "est": est.copy(),
                "err": err,
            }
        )

    return landmarks, history


def plot_robot_pf_steps():
    landmarks, history = simulate_robot_pf(n_particles=200, n_steps=12, seed=42)
    chosen_steps = [
        (0, "t = 0: Khởi tạo ngẫu nhiên"),
        (2, "t = 2: Thu hẹp theo sensor"),
        (5, "t = 5: Hội tụ quanh robot"),
        (10, "t = 10: Bám sát quỹ đạo"),
    ]

    fig, axes = plt.subplots(1, 4, figsize=(10.6, 3.3), dpi=300, sharex=True, sharey=True)
    fig.patch.set_facecolor("white")

    trail = np.array([h["true_pos"] for h in history])

    for ax_idx, (t_step, title_prefix) in enumerate(chosen_steps):
        ax = axes[ax_idx]
        state = history[t_step]
        pts = state["particles"]
        true_p = state["true_pos"]
        est_p = state["est"]

        ax.set_facecolor(PALE)
        ax.grid(True, color="#DCE2E6", linewidth=0.6, zorder=0)

        # True path up to t_step
        ax.plot(trail[: t_step + 1, 0], trail[: t_step + 1, 1], "--", color=CORAL, linewidth=1.3, alpha=0.75, zorder=2)

        # Particles
        ax.scatter(
            pts[:, 0],
            pts[:, 1],
            s=14,
            color=TEAL,
            alpha=0.55,
            edgecolors="none",
            zorder=3,
            label="Particles ($M=200$)" if ax_idx == 0 else None,
        )
        # Landmarks
        ax.scatter(
            landmarks[:, 0],
            landmarks[:, 1],
            marker="s",
            s=62,
            color=GOLD,
            edgecolors=INK,
            linewidth=0.9,
            zorder=4,
            label="Landmarks (4 góc)" if ax_idx == 0 else None,
        )
        # True robot
        ax.scatter(
            [true_p[0]],
            [true_p[1]],
            marker="*",
            s=145,
            color=CORAL,
            edgecolors="white",
            linewidth=0.7,
            zorder=6,
            label="Vị trí thật" if ax_idx == 0 else None,
        )
        # Estimated mean
        ax.scatter(
            [est_p[0]],
            [est_p[1]],
            marker="^",
            s=65,
            color=BLUE,
            edgecolors="white",
            linewidth=0.7,
            zorder=5,
            label="Ước lượng trung bình" if ax_idx == 0 else None,
        )

        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.set_aspect("equal")
        ax.set_xticks([0, 5, 10])
        ax.set_yticks([0, 5, 10])
        ax.tick_params(labelsize=8)
        ax.set_title(f"{title_prefix}\nSai số: {state['err']:.2f} m", fontsize=8.8, fontweight="bold", color=BLUE, pad=5)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="lower center",
        ncol=4,
        frameon=True,
        facecolor="white",
        edgecolor="#D0D7DC",
        fontsize=8.5,
        bbox_to_anchor=(0.5, 0.01),
    )
    plt.tight_layout(rect=(0.01, 0.13, 0.99, 0.96))

    out_path = OUT_DIR / "robot_pf_steps.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    print(f"Saved {out_path}")


# ---------------------------------------------------------------------------
# Exact filtering for a robot on a small grid (bridge between Weather HMM and
# Particle Filtering). 4 x 5 board, 4 blocked cells -> 16 hidden states.
# ---------------------------------------------------------------------------
GRID_R, GRID_C = 4, 5
GRID_BLOCKED = {(1, 1), (1, 3), (2, 1), (3, 3)}
GRID_DIRS = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
GRID_EPS = 0.1      # each wall bit is wrong with probability 0.1
GRID_P_MOVE = 0.8   # commanded move succeeds with 0.8, else robot stays
GRID_START = (3, 1)
GRID_ACTIONS = ["E", "N"]
GRID_ACTION_VN = {"N": "Bắc", "E": "Đông", "S": "Nam", "W": "Tây"}


def _grid_free(r, c):
    return 0 <= r < GRID_R and 0 <= c < GRID_C and (r, c) not in GRID_BLOCKED


def _grid_sense(cell):
    """Wall bits (N, E, S, W): 1 if that neighbour is a wall/obstacle."""
    return tuple(int(not _grid_free(cell[0] + dr, cell[1] + dc)) for dr, dc in GRID_DIRS.values())


def run_grid_filtering():
    """Return list of steps: action, true cell, observation, predict board, update board."""
    cells = [(r, c) for r in range(GRID_R) for c in range(GRID_C) if _grid_free(r, c)]
    index = {cell: i for i, cell in enumerate(cells)}

    def transition(action):
        A = np.zeros((len(cells), len(cells)))
        dr, dc = GRID_DIRS[action]
        for cell in cells:
            nxt = (cell[0] + dr, cell[1] + dc)
            if _grid_free(*nxt):
                A[index[cell], index[nxt]] += GRID_P_MOVE
                A[index[cell], index[cell]] += 1 - GRID_P_MOVE
            else:
                A[index[cell], index[cell]] = 1.0
        return A

    def likelihood(obs):
        mism = np.array([sum(a != b for a, b in zip(_grid_sense(cell), obs)) for cell in cells])
        return GRID_EPS**mism * (1 - GRID_EPS) ** (4 - mism)

    def to_board(vec):
        board = np.full((GRID_R, GRID_C), np.nan)
        for cell, p in zip(cells, vec):
            board[cell] = p
        return board

    b = np.full(len(cells), 1.0 / len(cells))
    pos = GRID_START
    steps = []
    for action in [None] + GRID_ACTIONS:
        if action is not None:
            b = b @ transition(action)
            dr, dc = GRID_DIRS[action]
            if _grid_free(pos[0] + dr, pos[1] + dc):
                pos = (pos[0] + dr, pos[1] + dc)
        pred = b.copy()
        obs = _grid_sense(pos)
        b = b * likelihood(obs)
        b = b / b.sum()
        steps.append({"action": action, "pos": pos, "obs": obs,
                      "pred": to_board(pred), "post": to_board(b)})
    return steps


def _draw_board(ax, board, true_pos=None, path=None):
    from matplotlib.colors import LinearSegmentedColormap
    from matplotlib.patches import Rectangle

    cmap = LinearSegmentedColormap.from_list("belief", ["#FFFFFF", "#9CC3DA", BLUE])
    for r in range(GRID_R):
        for c in range(GRID_C):
            if (r, c) in GRID_BLOCKED:
                ax.add_patch(Rectangle((c, r), 1, 1, facecolor="#4A555A", edgecolor="white", lw=1.2))
                continue
            p = board[r, c]
            ax.add_patch(Rectangle((c, r), 1, 1, facecolor=cmap(min(p / 0.6, 1.0)),
                                   edgecolor="#C9D2D7", lw=0.8))
            if p >= 0.005:
                txt = f"{p * 100:.0f}" if p >= 0.095 else f"{p * 100:.1f}"
                ax.text(c + 0.5, r + 0.55, txt, ha="center", va="center", fontsize=8.6,
                        fontweight="bold", color="white" if p > 0.33 else INK)
    if path is not None and len(path) > 1:
        ys = [p[0] + 0.5 for p in path]
        xs = [p[1] + 0.5 for p in path]
        ax.plot(xs, ys, "--", color=CORAL, lw=1.4, zorder=3)
    if true_pos is not None:
        ax.add_patch(Rectangle((true_pos[1] + 0.04, true_pos[0] + 0.04), 0.92, 0.92,
                               fill=False, edgecolor=CORAL, lw=2.4, zorder=4))
    ax.set_xlim(0, GRID_C)
    ax.set_ylim(GRID_R, 0)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_edgecolor(GRAY)


def _obs_text(obs):
    names = [d for d, bit in zip("NESW", obs) if bit]
    return "tường " + ", ".join(names) if names else "không tường"


def plot_grid_filtering_steps():
    steps = run_grid_filtering()
    fig, axes = plt.subplots(2, len(steps), figsize=(7.6, 4.3), dpi=300)
    fig.patch.set_facecolor("white")
    path = []
    for col, step in enumerate(steps):
        path.append(step["pos"])
        if step["action"] is None:
            head = f"t = 1   (chưa di chuyển)\nCảm biến: {_obs_text(step['obs'])}"
            pred_title = "Prior: đều 1/16 = 6.25%"
        else:
            head = (f"t = {col + 1}   lệnh: {GRID_ACTION_VN[step['action']]}\n"
                    f"Cảm biến: {_obs_text(step['obs'])}")
            pred_title = f"Predict (dịch về phía {GRID_ACTION_VN[step['action']]})"
        _draw_board(axes[0, col], step["pred"])
        axes[0, col].set_title(f"{head}\n{pred_title}", fontsize=8.4, color=BLUE,
                               fontweight="bold", pad=4)
        _draw_board(axes[1, col], step["post"], true_pos=step["pos"], path=list(path))
        best = np.nanmax(step["post"])
        axes[1, col].set_title(f"Update: ô cao nhất {best * 100:.1f}%", fontsize=8.4,
                               color=TEAL, fontweight="bold", pad=4)
    fig.text(0.006, 0.70, "Predict", rotation=90, va="center", fontsize=10, fontweight="bold", color=GOLD)
    fig.text(0.006, 0.24, "Update", rotation=90, va="center", fontsize=10, fontweight="bold", color=TEAL)
    plt.tight_layout(rect=(0.02, 0.0, 1.0, 1.0), h_pad=1.4, w_pad=0.3)
    out_path = OUT_DIR / "grid_filtering_steps.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    print(f"Saved {out_path}")


def plot_grid_map():
    """Board layout with coordinates, obstacles and the true path."""
    from matplotlib.patches import Rectangle

    steps = run_grid_filtering()
    fig, ax = plt.subplots(figsize=(3.3, 2.75), dpi=300)
    for r in range(GRID_R):
        for c in range(GRID_C):
            blocked = (r, c) in GRID_BLOCKED
            ax.add_patch(Rectangle((c, r), 1, 1, facecolor="#4A555A" if blocked else PALE,
                                   edgecolor="white" if blocked else "#C9D2D7", lw=1.0))
    path = [s["pos"] for s in steps]
    ax.annotate("", xy=(path[1][1] + 0.5, path[1][0] + 0.5), xytext=(path[0][1] + 0.5, path[0][0] + 0.5),
                arrowprops=dict(arrowstyle="-|>", color=CORAL, lw=2))
    ax.annotate("", xy=(path[2][1] + 0.5, path[2][0] + 0.5), xytext=(path[1][1] + 0.5, path[1][0] + 0.5),
                arrowprops=dict(arrowstyle="-|>", color=CORAL, lw=2))
    for k, (r, c) in enumerate(path):
        ax.text(c + 0.5, r + 0.5 + (0.32 if k != 2 else -0.32), f"t={k + 1}", ha="center",
                va="center", fontsize=7.5, fontweight="bold", color=CORAL)
    ax.set_xlim(0, GRID_C)
    ax.set_ylim(GRID_R, 0)
    ax.set_aspect("equal")
    ax.set_xticks(np.arange(GRID_C) + 0.5)
    ax.set_xticklabels([str(i) for i in range(GRID_C)], fontsize=7)
    ax.set_yticks(np.arange(GRID_R) + 0.5)
    ax.set_yticklabels([str(i) for i in range(GRID_R)], fontsize=7)
    ax.tick_params(length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)
    plt.tight_layout()
    out_path = OUT_DIR / "grid_map.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    plot_weather_filtering()
    plot_forward_complexity()
    plot_robot_pf_steps()
    plot_grid_filtering_steps()
    plot_grid_map()
