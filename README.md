# ROS2 Autonomous Navigation Benchmark

<img width="500" height="300" alt="Screenshot from 2026-01-01 19-48-26" src="https://github.com/user-attachments/assets/d6dc005f-0701-4efd-8476-4748454924f7" />
<img width="500" height="300" alt="Screenshot from 2026-01-01 19-48-12" src="https://github.com/user-attachments/assets/82263125-d139-4fd6-b074-eb3f0f319cc4" />

Dockerized benchmarking framework for autonomous mobile robot navigation using ROS2, Nav2, SLAM, and Gazebo.

## Features

- **Parallel Testing Infrastructure** – Runs 4 simultaneous navigation trials using Docker Compose for consistent, repeatable results
- **Automated Metrics Collection** – Tracks mission success rate, completion time, path efficiency, and distance traveled
- **Clearpath A200 Integration** – Built on Clearpath Robotics platform with NAV2 and SLAM
- **Reproducible Environment** – Fully containerized setup with Gazebo headless simulation


## Quick Start
```bash
# Clone the repository
[git clone https://github.com/jase-4/Docker-ROS2-Benchmarking-Framework.git
cd Docker-ROS2-Benchmarking-Framework

# Build containers
docker compose build

# Run tests (4 parallel instances)
docker compose up

# View aggregated results
python3 mertics.py
```

## Sample Output
```
============================================================
TEST RESULTS SUMMARY
============================================================
Total tests: 4
Successful: 3
Failed: 1
Success rate: 75.0%
Average completion time: 46.24s
Average distance traveled: 9.78m
Average path efficiency: 89.66%
============================================================
```

## Tech Stack

- **ROS2 Jazzy** – Robot Operating System 2
- **Nav2** – Navigation2 stack
- **Gazebo** – Headless physics simulation
- **SLAM Toolbox** – Simultaneous localization and mapping
- **Docker** – Containerized test environment
- **Python** – Metrics collection and aggregation


## Requirements

- Docker & Docker Compose
- NVIDIA GPU (optional, for faster simulation)
- ~8GB RAM (for 4 parallel instances)
- Linux host (tested on Ubuntu 22.04)

## References

- [ROS2 Documentation](https://docs.ros.org/en/jazzy/)
- [Nav2 Documentation](https://navigation.ros.org/)
- [Clearpath Robotics](https://clearpathrobotics.com/)


