# test_laser.py
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import numpy as np

class TestLaser(Node):
    def __init__(self):
        super().__init__('test_laser')
        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10)
        
    def scan_callback(self, msg):
        ranges = np.array(msg.ranges)
        
        # 检查数据模式
        diff = np.diff(ranges[:10])  # 前10个数据的差值
        if np.all(diff > 0):  # 如果全部递增
            self.get_logger().error("Laser data is monotonically increasing - CONFIGURATION ERROR!")
            self.get_logger().error(f"First 10 ranges: {ranges[:10]}")
        else:
            self.get_logger().info("Laser data looks normal")
            
        # 检查 frame_id
        if "base_footprint" in msg.header.frame_id:
            self.get_logger().error(f"Bad frame_id: {msg.header.frame_id}")

def main():
    rclpy.init()
    node = TestLaser()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()