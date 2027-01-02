<div align="center">

# 🤖 SwarmX

**Decentralized, Heterogeneous Multi-Agent Robotics Framework for Extreme & GPS-Denied Environments**

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Rust](https://img.shields.io/badge/Rust-Mesh%20Networking-orange?logo=rust)](rust_mesh/src)
[![C++17](https://img.shields.io/badge/C%2B%2B-Core%20Engine-00599C?logo=c%2B%2B)](cpp_core)
[![ROS 2](https://img.shields.io/badge/ROS%202-Compatible-22314E?logo=ros)](ros2)
[![Docker](https://img.shields.io/badge/docker-containerized-2496ED.svg?logo=docker&logoColor=white)](Dockerfile)
[![CI](https://github.com/Asmit-Singh-01/SwarmX/actions/workflows/simulation.yml/badge.svg)](https://github.com/Asmit-Singh-01/SwarmX)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[Overview](#-overview) • [Architecture](#-system-architecture) • [Modules](#-core-technical-modules) • [Usage](#-quick-start--usage) • [Config](#-configuration--telemetry) • [Roadmap](#-roadmap)

</div>

![SwarmX Demo](assets/demo.gif)


---

## 🚀 Overview

SwarmX is a multi-agent simulation framework focused on GPS-denied indoor and disaster-zone mapping using **LAND** and **AIR** scout agents, with A* pathfinding, market auctions, and ROS 2 telemetry. Experimental modules (underground/underwater domains and native C++/Rust bridges) are kept outside the primary validated path.


- **Decentralized Task Allocation:** Capability-aware Contract Net Protocol (CNP) market auctions with zero single point of failure.
- **Conflict-Free Space-Time Planning:** Conflict-Based Search (CBS) paired with Space-Time A* for narrow corridors and tunnels.
- **Reactive Safety:** Real-time Velocity Obstacles (VO) + Reynolds' flocking for dynamic obstacles.
- **State Estimation & 3D Maps:** Extended Kalman Filtering (EKF) over noisy sensors + 3D volumetric voxel occupancy grids.
- **Edge & Hardware Bridges:** High-throughput `cpp_core`, peer-to-peer `rust_mesh/src`, and `ros2` HAL wrappers.

## Operational Scenarios

Primary validated focus: **GPS-denied indoor & disaster-zone mapping (`LAND` + `AIR`)**. Other domains are experimental/future work.

| Scenario | Status | Primary Hazards | Swarm Mix |
| --- | --- | --- | --- |
| Disaster Zones (Indoor / Rubble) | Primary focus | Rubble, zero central server, narrow paths | `LAND` units + `AIR` relays |
| Subterranean Mines | Experimental | Shaft deadlocks, dust-degraded LiDAR | `LAND` rovers + `AIR` mappers |
| Planetary Caves (Lunar / Martian) | Future / Planned | GPS denial, RF latency, darkness | `AIR` scouts + `LAND` rovers |
| Deep-Sea Trenches | Future / Planned | Acoustic links, attenuation, drift | `UNDERWATER` AUVs (planned) |

---

## 🏗️ System Architecture

```mermaid
flowchart TB
    CFG["config.yaml & config.py"] --> ORCH["main.py (Simulation Orchestrator)"]

    subgraph CORE["core/ (Agent Runtime & World State)"]
        RA["robot_agent.py (State & Ray-Casting)"]
        SF["sensor_fusion.py (EKF & Noise Model)"]
        VG["voxel_grid_3d.py (3D Voxel Map)"]
        BS["behavior_states.py (FSM Controller)"]
        TL["telemetry_logger.py (JSON Blackbox)"]
    end

    subgraph ALGOS["algos/ (Swarm Intelligence Layer)"]
        FD["frontier_detector.py (Exploration)"]
        MA["market_auction.py (CNP Auction)"]
        ASTAR["a_star_planner.py (Optimal A*)"]
        CBS["mapf_cbs.py (Space-Time CBS)"]
        VO["velocity_obstacles.py (Dynamic VO)"]
        FL["flocking.py (Reynolds Controller)"]
    end

    ORCH --> CORE
    ORCH --> ALGOS
    SF --> RA
    RA --> VG
    VG --> FD
    FD --> MA
    MA --> CBS
    CBS --> ASTAR
    ASTAR --> VO
    VO --> FL
    FL --> BS
    BS --> RA
    RA --> TL
```

### Repository Layout

```text
SwarmX/
├── .github/workflows/        # CI simulation pipelines
├── algos/                    # A*, CBS, VO, Flocking, Frontier, CNP Auction
├── core/                     # EKF, 3D Voxel Grid, FSM, Telemetry, LiveVisualizer
├── cpp_core/                 # Native C++ performance modules
├── ros2/                     # ROS 2 hardware abstraction wrappers
├── rust_mesh/src/            # Decentralized P2P mesh node
├── sim/                      # Scenarios & dashboard visualizers
├── tests/                    # Automated pytest suite
├── config.yaml               # World, sensor, and swarm parameters
├── config.py                 # Typed YAML loader
├── main.py                   # Entry point & simulation loop
├── Dockerfile                # Single-node container build
├── docker-compose.yml        # Multi-node mesh stack
└── requirements.txt          # Python dependencies
```

---

## 🧠 Core Technical Modules

- **Market Auction (`algos/market_auction.py`):** Filters agents by domain (`AIR`, `LAND`, `UNDERGROUND`, `UNDERWATER`) and runs peer-to-peer re-bidding on failures.
- **Space-Time MAPF (`algos/mapf_cbs.py`):** Resolves vertex and swap conflicts over $(x, y, t)$ using CBS + Space-Time A*.
- **Dynamic Avoidance (`algos/velocity_obstacles.py`):** Projects velocity cones for moving obstacles and picks the closest safe vector.
- **Frontier & Flocking (`algos/frontier_detector.py`, `algos/flocking.py`):** Extracts unexplored voxels and balances separation, alignment, and cohesion.
- **Sensor Fusion & Mapping (`core/sensor_fusion.py`, `core/voxel_grid_3d.py`):** Fuses noisy odometry/LiDAR via EKF and tracks multi-level 3D occupancy.
- **Audit Telemetry (`core/telemetry_logger.py`, `core/LiveVisualizer`):** Streams JSON blackbox snapshots for replay and metric inspection.

---

## 🛠️ Quick Start & Usage

### 1. Local Environment

```bash
git clone https://github.com/Asmit-Singh-01/SwarmX.git
cd SwarmX
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Run Simulation & Tests

```bash
python main.py                   # Default run from config.yaml
pytest -v                        # Unit & integration checks
```

### 3. Multi-Node Docker Stack

```bash
docker-compose up --build
docker-compose logs -f
docker-compose down
```

### 4. Native / ROS 2 Workspaces

- **C++ core:** Build modules inside `cpp_core/` for low-latency kernels.
- **Mesh node:** Run peer discovery/sync from `rust_mesh/src/`.
- **ROS 2 bridge:** Wrap agent state topics via `ros2/` when targeting hardware.

---

## ⚙️ Configuration & Telemetry

Tune `config.yaml` for grid/voxel bounds, agent counts, domain tags, EKF covariances, VO safety radii, and CBS horizons. Outputs include step indices, global coverage percentage, per-agent domain/state, 3D coordinates, and trajectory lengths.

---

## Benchmarks

Baseline measurements from automated CI (`main`, headless `pytest` + `main.py`). Fill numeric timing and coverage cells directly from saved `logs/*.json` outputs rather than estimating:

| Agents | Domain Focus | Steps | Avg Step Time | Coverage % | Notes |
| --- | --- | --- | --- | --- | --- |
| 3 | LAND + AIR (CI baseline) | 15 | See CI log | See CI log | Verified passing |
| 6 | LAND + AIR (stress) | — | Pending log run | Pending log run | Next validation target |
| 12 | Dense obstacle CBS | — | Pending log run | Pending log run | Next validation target |



## 🗺️ Roadmap

- [ ] Add CBS scaling benchmarks across agent densities
- [ ] Model intermittent RF/acoustic packet loss and latency spikes
- [ ] Ship automated blackbox replay & diff reports

---

## 📄 License

MIT License — see `LICENSE`.
