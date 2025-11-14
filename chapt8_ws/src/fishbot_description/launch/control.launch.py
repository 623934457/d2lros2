import os
from launch import LaunchDescription
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import LaunchConfiguration
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():
    package_name = 'fishbot_description'  # 改成你的包名
    pkg_share = FindPackageShare(package=package_name).find(package_name)

    # 加载控制器配置
    controllers_yaml = os.path.join(pkg_share, 'config', 'controllers.yaml')

    robot_description = LaunchConfiguration('robot_description')

    # 启动控制器管理器 + 加载 diff_drive_controller
    controller_manager_node = Node(
        package='controller_manager',
        executable='ros2_control_node',
        parameters=[{'robot_description': ParameterValue(robot_description, value_type=str)},  # 会被替换
                    controllers_yaml],
        output='screen'
    )

    # 使用 spawner 加载控制器
    diff_drive_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['diff_drive_controller'],
        output='screen',
    )

    # 可选：同时加载 joint_state_broadcaster，用于发布 joint_states
    joint_broadcaster_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster'],
        output='screen',
    )

    return LaunchDescription([
        controller_manager_node,
        joint_broadcaster_spawner,
        diff_drive_spawner,
    ])