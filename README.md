<div align="center">

# 🤖 SwarmX (SwarmXplorer)

**Decentralized, Heterogeneous Multi-Agent Robotics Framework for Extreme & GPS-Denied Environments**

[![CI Pipeline](https://github.com/Asmit-Singh-01/SwarmX/actions/workflows/simulation.yml/badge.svg)](https://github.com/Asmit-Singh-01/SwarmX/actions)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Rust](https://img.shields.io/badge/Rust-Mesh%20Networking-orange?logo=rust)](rust_mesh/src)
[![C++17](https://img.shields.io/badge/C%2B%2B-Core%20Engine-00599C?logo=c%2B%2B)](cpp_core)
[![ROS 2](https://img.shields.io/badge/ROS%202-Compatible-22314E?logo=ros)](ros2)
[![Docker](https://img.shields.io/badge/docker-containerized-2496ED.svg?logo=docker&logoColor=white)](Dockerfile)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[Overview](#-overview) • [Architecture](#-system-architecture) • [Core Modules](#-core-technical-modules) • [Quick Start](#-quick-start--installation) • [Business Model](#-open-core-business-model)

</div>

---

## 🚀 Overview

**SwarmX** is a lightweight, polyglot (Python, Rust, C++) simulation and control framework engineered from the ground up for **heterogeneous autonomous swarms** operating across **Air, Land, Underground, and Underwater** domains.

Unlike graphics-heavy simulators that bottleneck algorithmic iteration, SwarmX eliminates unnecessary rendering overhead to focus purely on:

- **Decentralized Task Allocation** via capability-aware market auctions (zero single point of failure).
- **Conflict-Free Space-Time Path Planning** using Conflict-Based Search (CBS) paired with Space-Time A*.
- **Real-Time Dynamic Collision Avoidance** through Velocity Obstacles (VO) and Reynolds' flocking.
- **Probabilistic State Estimation** powered by Extended Kalman Filtering (EKF) under noisy sensor regimes.
- **3D Volumetric Spatial Mapping** via voxel grids for multi-level subterranean and aerial environments.
- **Hardware-Ready Architecture** with native C++ performance cores, Rust P2P mesh networking, and ROS 2 HAL bridges.

### Target Operational Scenarios

| Environment | Challenges Addressed | Primary Swarm Composition |
| :--- | :--- | :--- |
| **Planetary Caves (Lunar / Martian)** | GPS denial, severe RF latency, multi-level darkness | Aerial Scouts (`AIR`) + Subterranean Rovers (`UNDERGROUND`) |
| **Deep-Sea Trenches** | Acoustic-only comms, high attenuation, 3D drift | Autonomous Underwater Vehicles (`UNDERWATER`) |
| **Industrial Disaster Zones** | Dynamic debris, narrow corridors, zero central server | Ground Units (`LAND`) + Aerial Relays (`AIR`) |
| **Subterranean Mining & Tunnels** | Deadlocks in single-lane shafts, dust-degraded LiDAR | Tracked Rovers (`UNDERGROUND`) + Mapping Drones (`AIR`) |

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





SwarmX/
├── .github/workflows/        # Automated CI/CD simulation pipelines
├── algos/                    # Swarm intelligence (A*, CBS, VO, Flocking, CNP Auction)
├── core/                     # Runtime, 3D Voxel Mapping, EKF, FSM & Live Visualizer
├── cpp_core/                 # High-performance C++ core execution modules
├── ros2/                     # ROS 2 hardware abstraction layer (HAL) wrappers
├── rust_mesh/src/            # Decentralized Rust P2P mesh networking node
├── sim/                      # Simulation environments & dashboard visualizers
├── tests/                    # Automated pytest verification suite
├── config.yaml               # Centralized system & simulation configuration
├── config.py                 # Typed parameter parser
├── main.py                   # System orchestrator & unified simulation loop
├── Dockerfile                # Container image for cloud/edge deployment
├── docker-compose.yml        # Multi-node swarm mesh orchestration stack
└── requirements.txt          # Python runtime dependencies








🧠 Core Technical Modules:

​1. Heterogeneous Capability Matching (algos/market_auction.py)
​Implements an enhanced Contract Net Protocol (CNP) decentralized auction to allocate tasks without a central dispatcher.
​Domain Filtering: Tasks declare a required domain (AIR, LAND, UNDERGROUND, UNDERWATER). Ineligible units drop out automatically.
​Fault Tolerance: Peer-to-peer bidding ensures losing an agent simply triggers re-bidding without halting the swarm.

​2. Space-Time Multi-Agent Path Finding (algos/mapf_cbs.py)
​Couples Conflict-Based Search (CBS) with Space-Time A* over (x, y, t) coordinates.
​Detects vertex conflicts (same cell at time t) and edge/swap conflicts, branching into constraints until a deadlock-free joint trajectory emerges.

​3. Dynamic Collision Avoidance (algos/velocity_obstacles.py)
​Real-time Velocity Obstacles (VO) compute forbidden velocity cones against moving obstacles and neighboring agents, selecting the nearest safe velocity vector instantaneously.

​4. Sensor Fusion & 3D Mapping (core/sensor_fusion.py & core/voxel_grid_3d.py)
​Extended Kalman Filter (EKF): Fuses noisy wheel odometry and LiDAR readings to minimize localization drift in GPS-denied zones.
​3D Volumetric Voxel Grid: Maps multi-level caverns, overhangs, and vertical shafts accurately.


​🛠️ Quick Start & Installation:
​1. Local Setup:

git clone https://github.com/Asmit-Singh-01/SwarmX.git
cd SwarmX
python -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate
pip install -r requirements.txt

2. Run Simulation:
python main.py

3. Run Automated Tests:
pytest -v

4. Multi-Node Docker Deployment:
docker-compose up --build




📄 License
​Distributed under the MIT License. See LICENSE for more information.
​<div align="center">
<b>Built for autonomous resilience where GPS and central control fail.</b>
</div>
