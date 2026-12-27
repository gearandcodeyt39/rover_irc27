# rover_description (fixed)

6-wheel rocker-bogie rover, ROS 2 Jazzy / Gazebo Harmonic, Ubuntu 24.04. Built from `fullassembly.STEP`.

## What changed in this version
1. **Track made symmetric.** Original CAD: left wheels about 0.32 m, right about 0.24 m from the chassis centre. The right side is the master; it is mirrored to the left about the plane through both pivot rods. New track is about ±0.24 m on both sides.
2. **Tilted modules straightened.** Steering-shaft axes measured at front 0.66°, middle −3.21°, rear 0.79° (about X). Each module (steering stack, servo, drive link, wheel) is rotated back to vertical about the top of the upper steering plate.
3. **Masses and materials per part.** `config/part_masses.csv` (every solid: material, density, volume, mass), `config/link_masses.csv`, `config/materials.yaml`. Mass = density x STEP volume. Inertia is computed from the real solids.
4. Visuals are split per material (aluminium, steel, printed, TPU, servo, motor) with colours.

Total mass: **35.27 kg**.

## Assumptions (please check)
- Servo mass 0.30 kg each (assumed), motor PGM45775 0.79 kg (vendor listing).
- Printed parts PETG 1270 kg/m3 at 80 % effective infill, wheel TPU 95A at 75 %.
- Aluminium plates 5052-H32, extrusions 6063-T5, standoffs/horn/hubs 6061.
- The STEP/SolidWorks files are unchanged. Only the URDF and meshes are corrected, so fix the CAD too.
- Front wheels sit about 3.6 mm wider than middle/rear; wheel-bottom heights differ by up to 4 mm.
- No ros2_control / Gazebo tags yet.

## Run
```
cd ~/ros2/rover_ws && cp -r rover_description src/ && colcon build --packages-select rover_description
source install/setup.bash
ros2 launch rover_description display.launch.py
```

## Joints
| Joint | Type | Parent → Child | Axis | Limits (rad) | Mimic |
|---|---|---|---|---|---|
| base_footprint_joint | fixed | base_footprint → base_link | - | - |  |
| right_rocker_joint | revolute | base_link → right_rocker_link | 0 1 0 | -0.5 … 0.5 | left_rocker_joint x-1 |
| left_rocker_joint | revolute | base_link → left_rocker_link | 0 1 0 | -0.5 … 0.5 |  |
| front_right_servo_joint | fixed | right_rocker_link → front_right_servo_link | - | - |  |
| front_left_servo_joint | fixed | left_rocker_link → front_left_servo_link | - | - |  |
| front_right_steer_joint | revolute | front_right_servo_link → front_right_steer_link | 0 0 1 | -1.5708 … 1.5708 |  |
| front_left_steer_joint | revolute | front_left_servo_link → front_left_steer_link | 0 0 1 | -1.5708 … 1.5708 |  |
| diff_bar_joint | revolute | base_link → diff_bar_link | 0 0 1 | -0.25 … 0.25 | left_rocker_joint x-0.456 |
| diff_rod_right_joint | fixed | right_rocker_link → diff_rod_right_link | - | - |  |
| diff_rod_left_joint | fixed | left_rocker_link → diff_rod_left_link | - | - |  |
| right_bogie_joint | revolute | right_rocker_link → right_bogie_link | 0 1 0 | -0.5 … 0.5 |  |
| left_bogie_joint | revolute | left_rocker_link → left_bogie_link | 0 1 0 | -0.5 … 0.5 |  |
| middle_right_servo_joint | fixed | right_bogie_link → middle_right_servo_link | - | - |  |
| middle_left_servo_joint | fixed | left_bogie_link → middle_left_servo_link | - | - |  |
| middle_right_steer_joint | revolute | middle_right_servo_link → middle_right_steer_link | 0 0 1 | -1.5708 … 1.5708 |  |
| middle_left_steer_joint | revolute | middle_left_servo_link → middle_left_steer_link | 0 0 1 | -1.5708 … 1.5708 |  |
| rear_right_servo_joint | fixed | right_bogie_link → rear_right_servo_link | - | - |  |
| rear_left_servo_joint | fixed | left_bogie_link → rear_left_servo_link | - | - |  |
| rear_right_steer_joint | revolute | rear_right_servo_link → rear_right_steer_link | 0 0 1 | -1.5708 … 1.5708 |  |
| rear_left_steer_joint | revolute | rear_left_servo_link → rear_left_steer_link | 0 0 1 | -1.5708 … 1.5708 |  |
| rear_right_wheel_joint | continuous | rear_right_steer_link → rear_right_wheel_link | 0 1 0 | - |  |
| rear_left_wheel_joint | continuous | rear_left_steer_link → rear_left_wheel_link | 0 1 0 | - |  |
| middle_right_wheel_joint | continuous | middle_right_steer_link → middle_right_wheel_link | 0 1 0 | - |  |
| middle_left_wheel_joint | continuous | middle_left_steer_link → middle_left_wheel_link | 0 1 0 | - |  |
| front_right_wheel_joint | continuous | front_right_steer_link → front_right_wheel_link | 0 1 0 | - |  |
| front_left_wheel_joint | continuous | front_left_steer_link → front_left_wheel_link | 0 1 0 | - |  |

## Link masses
| Link | Mass (kg) | Materials |
|---|---|---|
| base_link | 7.6361 | Al6063T5=5.247kg; Al5052H32=0.967kg; BearingSteel=0.916kg; Steel=0.506kg |
| right_rocker_link | 1.1074 | Al5052H32=0.594kg; Al6063T5=0.355kg; BearingSteel=0.128kg; Steel=0.028kg; Al6061=0.002kg |
| left_rocker_link | 1.1074 | Al5052H32=0.594kg; Al6063T5=0.355kg; BearingSteel=0.128kg; Steel=0.028kg; Al6061=0.002kg |
| front_right_servo_link | 0.9598 | Al5052H32=0.502kg; ServoAssumed=0.300kg; BearingSteel=0.061kg; PETG=0.056kg; Al6061=0.040kg; Steel=0.002kg |
| front_left_servo_link | 0.9598 | Al5052H32=0.502kg; ServoAssumed=0.300kg; BearingSteel=0.061kg; PETG=0.056kg; Al6061=0.040kg; Steel=0.002kg |
| front_right_steer_link | 1.7774 | DCMotor=0.790kg; Al5052H32=0.469kg; Steel=0.322kg; BearingSteel=0.135kg; Al6061=0.031kg; PETG=0.031kg |
| front_left_steer_link | 1.7774 | DCMotor=0.790kg; Al5052H32=0.469kg; Steel=0.322kg; BearingSteel=0.135kg; Al6061=0.031kg; PETG=0.031kg |
| diff_bar_link | 0.6135 | Al6061=0.322kg; Steel=0.292kg |
| diff_rod_right_link | 0.1687 | Steel=0.169kg |
| diff_rod_left_link | 0.1687 | Steel=0.169kg |
| right_bogie_link | 0.7784 | Al5052H32=0.446kg; Al6063T5=0.198kg; BearingSteel=0.128kg; Steel=0.006kg |
| left_bogie_link | 0.7784 | Al5052H32=0.446kg; Al6063T5=0.198kg; BearingSteel=0.128kg; Steel=0.006kg |
| middle_right_servo_link | 0.9304 | Al5052H32=0.502kg; ServoAssumed=0.300kg; PETG=0.056kg; Al6061=0.040kg; BearingSteel=0.031kg; Steel=0.002kg |
| middle_left_servo_link | 0.9304 | Al5052H32=0.502kg; ServoAssumed=0.300kg; PETG=0.056kg; Al6061=0.040kg; BearingSteel=0.031kg; Steel=0.002kg |
| middle_right_steer_link | 1.7774 | DCMotor=0.790kg; Al5052H32=0.469kg; Steel=0.322kg; BearingSteel=0.135kg; Al6061=0.031kg; PETG=0.031kg |
| middle_left_steer_link | 1.7774 | DCMotor=0.790kg; Al5052H32=0.469kg; Steel=0.322kg; BearingSteel=0.135kg; Al6061=0.031kg; PETG=0.031kg |
| rear_right_servo_link | 0.9598 | Al5052H32=0.502kg; ServoAssumed=0.300kg; BearingSteel=0.061kg; PETG=0.056kg; Al6061=0.040kg; Steel=0.002kg |
| rear_left_servo_link | 0.9598 | Al5052H32=0.502kg; ServoAssumed=0.300kg; BearingSteel=0.061kg; PETG=0.056kg; Al6061=0.040kg; Steel=0.002kg |
| rear_right_steer_link | 1.7774 | DCMotor=0.790kg; Al5052H32=0.469kg; Steel=0.322kg; BearingSteel=0.135kg; Al6061=0.031kg; PETG=0.031kg |
| rear_left_steer_link | 1.7774 | DCMotor=0.790kg; Al5052H32=0.469kg; Steel=0.322kg; BearingSteel=0.135kg; Al6061=0.031kg; PETG=0.031kg |
| rear_right_wheel_link | 1.0912 | TPU95A=1.091kg |
| rear_left_wheel_link | 1.0912 | TPU95A=1.091kg |
| middle_right_wheel_link | 1.0912 | TPU95A=1.091kg |
| middle_left_wheel_link | 1.0912 | TPU95A=1.091kg |
| front_right_wheel_link | 1.0912 | TPU95A=1.091kg |
| front_left_wheel_link | 1.0912 | TPU95A=1.091kg |
