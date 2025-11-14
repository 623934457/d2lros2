#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
from sensor_msgs.msg import LaserScan

class LaserFrameFixer(Node):
    def __init__(self):
        super().__init__('laser_frame_fixer')
        
        # TF 广播器
        self.tf_broadcaster = TransformBroadcaster(self)
        
        # 订阅原始激光数据
        self.original_sub = self.create_subscription(
            LaserScan,
            '/laser_scan',
            self.laser_callback,
            10)
        
        # 发布修正后的激光数据到相同的话题（替代原始数据）
        self.corrected_pub = self.create_publisher(
            LaserScan, 
            '/laser_scan',  # 关键：发布到相同的话题
            10)
        
        # 定时发布 TF 变换
        self.tf_timer = self.create_timer(0.1, self.publish_tf)
        
        #self.get_logger().info('Laser frame fixer started - replacing /laser_scan data')
        self.get_logger().info('=== LASER FRAME FIXER STARTED ===')
        self.get_logger().info('Subscribing to: /laser_scan')
        self.get_logger().info('Publishing to: /laser_scan')
        self.get_logger().info('Correcting frame_id to: laser_link')

    def publish_tf(self):
        """发布激光坐标系的 TF 变换"""
        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'laser_link'
        t.child_frame_id = 'fishbot_base/base_footprint/laser_link'
        # 零变换
        t.transform.translation.x = 0.0
        t.transform.translation.y = 0.0
        t.transform.translation.z = 0.0
        t.transform.rotation.x = 0.0
        t.transform.rotation.y = 0.0
        t.transform.rotation.z = 0.0
        t.transform.rotation.w = 1.0
        self.tf_broadcaster.sendTransform(t)
 
    def laser_callback(self, msg):
        """修正激光数据并发布到相同的话题"""
        self.get_logger().info(f'Received laser data with frame_id: {msg.header.frame_id}')
        
        corrected_msg = LaserScan()
        corrected_msg.header.stamp = self.get_clock().now().to_msg()
        corrected_msg.header.frame_id = 'laser_link'  # 修正 frame_id
        # 复制所有激光数据
        corrected_msg.angle_min = msg.angle_min
        corrected_msg.angle_max = msg.angle_max
        corrected_msg.angle_increment = msg.angle_increment
        corrected_msg.time_increment = msg.time_increment
        corrected_msg.scan_time = msg.scan_time
        corrected_msg.range_min = msg.range_min
        corrected_msg.range_max = msg.range_max
        corrected_msg.ranges = msg.ranges
        corrected_msg.intensities = msg.intensities
            
        # 发布到相同的话题 /laser_scan（替代原始数据）
        self.publisher.publish(corrected_msg)
        self.get_logger().info('Published corrected laser data to /laser_scan', once=True)
def main(args=None):
    rclpy.init(args=args)
    node = LaserFrameFixer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()