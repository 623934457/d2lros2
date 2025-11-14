#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
from sensor_msgs.msg import LaserScan

class LaserUnifier(Node):
    def __init__(self):
        super().__init__('laser_unifier')
        
        self.tf_broadcaster = TransformBroadcaster(self)
        
        # 订阅原始激光数据
        self.original_sub = self.create_subscription(
            LaserScan, '/laser_scan', self.laser_callback, 10)
        
        # 发布统一后的激光数据（替代原始话题）
        self.unified_pub = self.create_publisher(
            LaserScan, '/laser_scan', 10)  # 使用相同的话题名
        
        # 定时发布 TF
        self.timer = self.create_timer(0.1, self.publish_tf)
        
        self.get_logger().info('Laser unifier started - replacing original topic')

    def publish_tf(self):
        """连接两个坐标系"""
        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'laser_link'
        t.child_frame_id = 'fishbot_base/base_footprint/laser_link'
        t.transform.translation.x = 0.0
        t.transform.translation.y = 0.0
        t.transform.translation.z = 0.0
        t.transform.rotation.w = 1.0
        self.tf_broadcaster.sendTransform(t)

    def laser_callback(self, msg):
        """发布修正后的激光数据到原始话题"""
        unified_msg = LaserScan()
        unified_msg.header.stamp = self.get_clock().now().to_msg()
        unified_msg.header.frame_id = 'laser_link'  # 统一 frame_id
        
        # 复制所有数据
        unified_msg.angle_min = msg.angle_min
        unified_msg.angle_max = msg.angle_max
        unified_msg.angle_increment = msg.angle_increment
        unified_msg.time_increment = msg.time_increment
        unified_msg.scan_time = msg.scan_time
        unified_msg.range_min = msg.range_min
        unified_msg.range_max = msg.range_max
        unified_msg.ranges = msg.ranges
        unified_msg.intensities = msg.intensities
        
        self.unified_pub.publish(unified_msg)

def main(args=None):
    rclpy.init(args=args)
    node = LaserUnifier()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()