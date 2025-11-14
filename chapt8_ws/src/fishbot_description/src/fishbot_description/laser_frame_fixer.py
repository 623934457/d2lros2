#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

class LaserFrameFixer(Node):
    def __init__(self):
        super().__init__('laser_frame_fixer')
        
        # 订阅原始激光数据
        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.laser_callback,
            10)
        
        # 发布修正后的激光数据到新话题
        self.publisher = self.create_publisher(
            LaserScan, 
            '/scan',  # 发布到标准话题
            10)
        
        self.get_logger().info('Laser frame fixer started - correcting frame_id')

    def laser_callback(self, msg):
        # 创建新消息，修正 frame_id
        corrected_msg = LaserScan()
        #corrected_msg.header.stamp = self.get_clock().now().to_msg()
        corrected_msg.header.frame_id = 'laser_link'  # 修正为正确的 frame_id
        
        # 复制所有数据
        corrected_msg.angle_min = msg.angle_min
        corrected_msg.angle_max = msg.angle_max
        corrected_msg.angle_increment = msg.angle_increment
        corrected_msg.time_increment = msg.time_increment
        corrected_msg.scan_time = msg.scan_time
        corrected_msg.range_min = msg.range_min
        corrected_msg.range_max = msg.range_max
        corrected_msg.ranges = msg.ranges
        corrected_msg.intensities = msg.intensities
        
        self.publisher.publish(corrected_msg)
        #self.get_logger().info(f'Corrected frame_id: {msg.header.frame_id} -> laser_link', throttle_duration_sec=5)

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