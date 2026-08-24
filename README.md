# arm_description

URDF description package for a **6-DOF robotic arm**.

![Arm preview](media/arm_preview.png)

This package contains the robot model (URDF), meshes, launch files, and RViz configuration for visualizing and testing the arm.

---

## Package Structure

```
arm_description/
├── urdf/           # Robot URDF/xacro files
├── meshes/         # Visual and collision meshes
├── launch/         # Launch files (e.g. display.launch.py)
├── rviz/           # RViz configuration files
├── CMakeLists.txt
└── package.xml
```

---

## Dependencies

- `robot_state_publisher`
- `joint_state_publisher`
- `joint_state_publisher_gui`
- `rviz2`
- `xacro` (optional)

Install them if needed:

```bash
sudo apt install ros-${ROS_DISTRO}-robot-state-publisher \
                 ros-${ROS_DISTRO}-joint-state-publisher \
                 ros-${ROS_DISTRO}-joint-state-publisher-gui \
                 ros-${ROS_DISTRO}-rviz2
```

---

## Build Instructions

```bash
cd ~/arm_ws
colcon build --symlink-install
source install/setup.bash
```

---

## Launch & Visualize in RViz

```bash
ros2 launch arm_description display.launch.py
```

---

## Getting Started (For Collaborators)

This repo only contains the `arm_description` package — not a full ROS2 workspace. Each collaborator needs to set up their own workspace locally.

1. **Create a workspace**
   ```bash
   mkdir -p ~/arm_ws/src
   ```

2. **Clone this repo into `src/`**
   ```bash
   cd ~/arm_ws/src
   git clone <repo-url>
   ```

3. **Install dependencies**
   ```bash
   cd ~/arm_ws
   rosdep install --from-paths src --ignore-src -r -y
   ```
   (or manually install the packages listed under [Dependencies](#dependencies))

4. **Build the workspace**
   ```bash
   cd ~/arm_ws
   colcon build --symlink-install
   source install/setup.bash
   ```

5. **Launch and verify**
   ```bash
   ros2 launch arm_description display.launch.py
   ```
   RViz should open with the arm model loaded.

### Branching Workflow

Since multiple people will be editing URDF/meshes, avoid pushing directly to `main`:

- Branch off `main` for your work: `git checkout -b <name>/<feature>`
- Push your branch and open a pull request instead of committing straight to `main`
- Review changes before merging to avoid overwriting teammates' work

---

## Joint Configuration

| Joint Name          | Type     | Axis | Limits    |
|----------------------|----------|------|-----------|
| base_first_joint     | Revolute | Z    | ±3.14 rad |
| first_second_joint   | Revolute | -Z   | ±3.14 rad |
| second_third_joint   | Revolute | Z    | ±3.14 rad |
| third_fourth_joint   | Revolute | -Z   | ±3.14 rad |
| fourth_fifth_joint   | Revolute | -Z   | ±3.14 rad |
| fifth_sixth_joint    | Revolute | -Z   | ±3.14 rad |

---

## License

Apache-2.0
