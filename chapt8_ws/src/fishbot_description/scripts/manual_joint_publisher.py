#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
import math

class ManualJointPublisher(Node):
    def __init__(self):
        super().__init__('manual_joint_publisher')
        self.publisher = self.create_publisher(JointState, '/joint_states', 10)
        self.timer = self.create_timer(0.1, self.publish_joint_states)  # 10Hz
        
        # 模拟轮子位置
        self.left_wheel_pos = 0.0
        self.right_wheel_pos = 0.0
        
    def publish_joint_states(self):
        joint_state = JointState()
        joint_state.header.stamp = self.get_clock().now().to_msg()
        joint_state.header.frame_id = ''
        joint_state.name = ['left_wheel_joint', 'right_wheel_joint']
        
        # 模拟轮子缓慢旋转（即使没有运动命令）
        self.left_wheel_pos += 0.01
        self.right_wheel_pos += 0.01
        
        joint_state.position = [self.left_wheel_pos, self.right_wheel_pos]
        joint_state.velocity = [0.0, 0.0]  # 零速度
        joint_state.effort = []  # 空数组
        
        self.publisher.publish(joint_state)
        self.get_logger().info('发布关节状态', throttle_duration_sec=5)

def main():
    rclpy.init()
    node = ManualJointPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()