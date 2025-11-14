#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
import math

class WheelTfPublisher(Node):
    def __init__(self):
        super().__init__('wheel_tf_publisher')
        self.tf_broadcaster = TransformBroadcaster(self)
        self.timer = self.create_timer(0.1, self.publish_transforms)  # 10Hz
        
    def publish_transforms(self):
        # 发布左轮TF
        left_tf = TransformStamped()
        left_tf.header.stamp = self.get_clock().now().to_msg()
        left_tf.header.frame_id = 'base_link'
        left_tf.child_frame_id = 'left_wheel_link'
        left_tf.transform.translation.x = -0.02
        left_tf.transform.translation.y = 0.132
        left_tf.transform.translation.z = -0.01
        left_tf.transform.rotation.x = 0.7071  # 90度旋转
        left_tf.transform.rotation.y = 0.0
        left_tf.transform.rotation.z = 0.0
        left_tf.transform.rotation.w = 0.7071
        
        # 发布右轮TF
        right_tf = TransformStamped()
        right_tf.header.stamp = self.get_clock().now().to_msg()
        right_tf.header.frame_id = 'base_link'
        right_tf.child_frame_id = 'right_wheel_link'
        right_tf.transform.translation.x = -0.02
        right_tf.transform.translation.y = -0.132
        right_tf.transform.translation.z = -0.01
        right_tf.transform.rotation.x = 0.7071  # 90度旋转
        right_tf.transform.rotation.y = 0.0
        right_tf.transform.rotation.z = 0.0
        right_tf.transform.rotation.w = 0.7071
        
        self.tf_broadcaster.sendTransform([left_tf, right_tf])

def main():
    rclpy.init()
    node = WheelTfPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()