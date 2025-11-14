#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
from sensor_msgs.msg import LaserScan

class SimpleLaserFix(Node):
    def __init__(self):
        super().__init__('simple_laser_fix')
        
        # TF 广播器
        self.tf_broadcaster = TransformBroadcaster(self)
        
        # 激光数据重映射
        self.laser_sub = self.create_subscription(
            LaserScan, 
            '/laser_scan', 
            self.laser_callback, 
            10
        )
        self.laser_pub = self.create_publisher(
            LaserScan, 
            '/scan', 
            10
        )
        
        # 定时发布 TF
        self.timer = self.create_timer(0.1, self.publish_tf)  # 10Hz
        
        self.get_logger().info('Simple Laser Fix 启动')

    def publish_tf(self):
        try:
            # 发布 laser_link 到 base_link 的变换
            t = TransformStamped()
            t.header.stamp = self.get_clock().now().to_msg()
            t.header.frame_id = 'base_link'
            t.child_frame_id = 'laser_link'
            t.transform.translation.x = -0.1  # 根据您的 URDF 配置
            t.transform.translation.y = 0.0
            t.transform.translation.z = 0.05
            t.transform.rotation.x = 0.0
            t.transform.rotation.y = 0.0
            t.transform.rotation.z = 0.0
            t.transform.rotation.w = 1.0
            
            self.tf_broadcaster.sendTransform(t)
            self.get_logger().info('发布 TF: base_link -> laser_link', once=True)
            
        except Exception as e:
            self.get_logger().error(f'TF 发布错误: {e}')

    def laser_callback(self, msg):
        try:
            # 修正激光数据的 frame_id
            fixed_msg = LaserScan()
            fixed_msg.header.stamp = self.get_clock().now().to_msg()
            fixed_msg.header.frame_id = 'laser_link'  # 使用简单 frame_id
            
            # 复制所有数据
            fixed_msg.angle_min = msg.angle_min
            fixed_msg.angle_max = msg.angle_max
            fixed_msg.angle_increment = msg.angle_increment
            fixed_msg.time_increment = msg.time_increment
            fixed_msg.scan_time = msg.scan_time
            fixed_msg.range_min = msg.range_min
            fixed_msg.range_max = msg.range_max
            fixed_msg.ranges = msg.ranges
            fixed_msg.intensities = msg.intensities
            
            self.laser_pub.publish(fixed_msg)
            self.get_logger().info('发布修正后的激光数据到 /scan', once=True)
            
        except Exception as e:
            self.get_logger().error(f'激光数据处理错误: {e}')

def main(args=None):
    rclpy.init(args=args)
    node = SimpleLaserFix()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()