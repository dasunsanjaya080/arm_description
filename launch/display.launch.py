from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import Command
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    pkg = get_package_share_directory('arm_description')
    urdf_file = os.path.join(pkg, 'urdf', 'arm.urdf')
    rviz_config = os.path.join(pkg, 'rviz', 'urdf.rviz')

    with open(urdf_file, 'r') as f:
        robot_desc = f.read()

    rviz_args = ['-d', rviz_config] if os.path.exists(rviz_config) else []

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_desc}]
        ),
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui'
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            arguments=rviz_args
        )
    ])