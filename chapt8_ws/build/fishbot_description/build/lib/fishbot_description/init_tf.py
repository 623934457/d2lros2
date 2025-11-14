#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped

class TfInitializer(Node):
    def __init__(self):
        super().__init__('tf_initializer')
        self.broadcaster = TransformBroadcaster(self)
        timer = self.create_timer(0.1, self.publish_tf)
        
    def publish_tf(self):
        # world -> odom
        tf = TransformStamped()
        tf.header.stamp = self.get_clock().now().to_msg()
        tf.header.frame_id = 'world'
        tf.child_frame_id = 'odom'
        tf.transform.rotation.w = 1.0
        self.broadcaster.sendTransform(tf)

def main():
    rclpy.init()
    node = TfInitializer()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()