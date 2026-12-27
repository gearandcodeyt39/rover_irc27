import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    pkg = get_package_share_directory('rover_description')
    gz = get_package_share_directory('ros_gz_sim')
    with open(os.path.join(pkg, 'urdf', 'rover_description.urdf')) as f:
        urdf = f.read()

    # lets Gazebo resolve package://rover_description/meshes/...
    res = SetEnvironmentVariable(
        'GZ_SIM_RESOURCE_PATH', os.path.dirname(pkg) + ':' + os.environ.get('GZ_SIM_RESOURCE_PATH', ''))

    sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(gz, 'launch', 'gz_sim.launch.py')),
        launch_arguments={'gz_args': '-r empty.sdf'}.items())

    rsp = Node(package='robot_state_publisher', executable='robot_state_publisher',
               parameters=[{'robot_description': urdf, 'use_sim_time': True}])

    spawn = TimerAction(period=5.0, actions=[Node(
        package='ros_gz_sim', executable='create',
        arguments=['-topic', 'robot_description', '-name', 'rover', '-z', '0.3'])])

    return LaunchDescription([res, sim, rsp, spawn])
