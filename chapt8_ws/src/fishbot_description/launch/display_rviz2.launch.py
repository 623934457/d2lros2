import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    # 1. 获取包的共享目录路径（标准方法）
    pkg_share = get_package_share_directory('fishbot_description')
    
    # 2. 定义 URDF 和 RViz 配置文件的完整路径
    urdf_path = os.path.join(pkg_share, 'urdf', 'fishbot_base.urdf')
    rviz_config_path = os.path.join(pkg_share, 'config', 'display.rviz')
    
    
    
    # 3. 读取 URDF 文件内容
    with open(urdf_path, 'r') as f:
        robot_description = f.read()

    return LaunchDescription([
        # 发布机器人状态
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': robot_description}]
        ),

        # 启动关节状态发布器 GUI
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            name='joint_state_publisher_gui',
            output='screen'
        ),

        # 启动 RViz2
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            arguments=['-d', rviz_config_path]  # 使用定义好的路径变量
        )
    ])
