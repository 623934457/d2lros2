from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess, TimerAction
from launch_ros.substitutions import FindPackageShare
import os

def generate_launch_description():
    # 获取包路径和URDF
    pkg_share = FindPackageShare('fishbot_description').find('fishbot_description')
    src_pkg_path = os.path.join(os.path.expanduser('~'), 'd2lros2/chapt8_ws/src/fishbot_description')
    urdf_path = os.path.join(pkg_share, 'urdf', 'fishbot_base.urdf')
    world_path = os.path.join(src_pkg_path, 'worlds', 'world_test.sdf')

    
    with open(urdf_path, 'r') as f:
        robot_desc = f.read()

    return LaunchDescription([
        # Gazebo仿真
        ExecuteProcess(
            cmd=['gz','sim','-r', world_path],            
            output='screen',
            name='gazebo_sim',
            shell=True
        ),

        # 延时启动机器人状态发布
        TimerAction(
            period=3.0,
            actions=[
                Node(
                    package='robot_state_publisher',
                    executable='robot_state_publisher',
                    name='robot_state_publisher',
                    parameters=[{
                        'robot_description': robot_desc,
                        'publish_frequency': 50.0,
                        'use_tf_static': False,
                        'use_sim_time': False,
                        #'ignore_timestamp': True,  # 确保不忽略时间戳
                    }],
                    output='screen'
                )
            ]
        ),


        # 延时生成机器人模型
        TimerAction(
            period=6.0,
            actions=[
                ExecuteProcess(
                    cmd=['ros2', 'run', 'ros_gz_sim', 'create', '-topic', 'robot_description'],
                    output='screen',
                    name='spawn_entity'
                )
            ]        
        ),
 
        # 延时启动的ROS-Gazebo桥接
        TimerAction(
            period=8.0,  
            actions=[
                Node(
                    package='ros_gz_bridge',
                    executable='parameter_bridge',
                    arguments=[
                        '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',
                        '/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry',
                        '/joint_states@sensor_msgs/msg/JointState[gz.msgs.Model',
                        '/imu@sensor_msgs/msg/Imu[gz.msgs.IMU',
                        '/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
                        '/ultrasonic@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
                        '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock'  # 同步时钟
                        
                    ],
                    parameters=[{'use_sim_time': False}],
                    output='screen',
                    name='gz_bridge'
                )
            ]
        ),

        # 延时启动关节状态发布器
        TimerAction(
            period=10.0,
            actions=[
                Node(
                    package='joint_state_publisher',
                    executable='joint_state_publisher',
                    name='joint_state_publisher',
                    parameters=[{
                        #'robot_description': robot_desc,  # 直接传递 URDF 内容
                        'source_list': ['/joint_states'],
                        'use_sim_time': False,
                        'rate': 50,
                    }]
                )
            ]
        ),

        # 延时启动自定义TF转换节点
        TimerAction(
            period=11.0,
            actions=[                
                Node(
                    package='fishbot_description',
                    executable='gz_pose_to_tf',
                    name='gz_pose_to_tf',
                    parameters=[{'use_sim_time': False}],
                    output='screen'
                )
            ]
        ),
        TimerAction(
            period=12.0,
            actions=[
                Node(
                    package='fishbot_description',
                    executable='laser_frame_fixer',
                    name='laser_frame_fixer',
                    parameters=[{'use_sim_time': False}],
                    #remappings=[
                    #    ('/scan', '/laser_scan')  # 将 /scan 重映射到 /laser_scan
                    #],
                    output='screen'
                )
            ]
        ),
        TimerAction(
            period=13.0,
            actions=[
                Node(
                    package='fishbot_description',
                    executable='static_tf_broadcaster',  # 使用新的可执行文件
                    name='static_tf_broadcaster',        # 使用新的节点名称
                    parameters=[{'use_sim_time': False}],
                    output='screen'
                )
            ]
        ),
        TimerAction(
            period=14.0,
            actions=[
                Node(
                    package='fishbot_description',
                    executable='ultrasonic_frame_fixer',
                    name='ultrasonic_frame_fixer',       
                    parameters=[{'use_sim_time': False}],
                    output='screen'
                )
            ]
        )
        
    ])