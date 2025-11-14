#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster, Buffer, TransformListener
from geometry_msgs.msg import TransformStamped
from sensor_msgs.msg import LaserScan
import threading

class LaserForceFix(Node):
    def __init__(self):
        super().__init__('laser_force_fix')
        
        self.tf_broadcaster = TransformBroadcaster(self)
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)
        
        # 激光数据重映射
        self.laser_sub = self.create_subscription(
            LaserScan, '/laser_scan', self.laser_callback, 10)
        self.laser_pub = self.create_publisher(LaserScan, '/scan', 10)  # 使用标准话题名
        
        # 定时发布 TF 变换
        self.timer = self.create_timer(0.05, self.publish_tfs)  # 20Hz
        
        self.lock = threading.Lock()
        
        self.get_logger().info('Laser force fix started - 强制修复模式')

    def publish_tfs(self):
        try:
            transforms = []
            #current_time = self.get_clock().now().to_msg()
            
            # 修复1: laser_link 到复杂坐标系的变换
            t1 = TransformStamped()
            t1.header.stamp = current_time
            t1.header.frame_id = 'laser_link'
            t1.child_frame_id = 'fishbot_base/base_footprint/laser_link'
            t1.transform.translation.x = 0.0
            t1.transform.translation.y = 0.0
            t1.transform.translation.z = 0.0
            t1.transform.rotation.x = 0.0
            t1.transform.rotation.y = 0.0
            t1.transform.rotation.z = 0.0
            t1.transform.rotation.w = 1.0
            transforms.append(t1)
            
            # 修复2: 反向变换
            t2 = TransformStamped()
            t2.header.stamp = current_time
            t2.header.frame_id = 'fishbot_base/base_footprint/laser_link'
            t2.child_frame_id = 'laser_link'
            t2.transform.translation.x = 0.0
            t2.transform.translation.y = 0.0
            t2.transform.translation.z = 0.0
            t2.transform.rotation.x = 0.0
            t2.transform.rotation.y = 0.0
            t2.transform.rotation.z = 0.0
            t2.transform.rotation.w = 1.0
            transforms.append(t2)
            
            self.tf_broadcaster.sendTransform(transforms)
            
        except Exception as e:
            self.get_logger().warn(f'TF发布异常: {e}')

    def laser_callback(self, msg):
        try:
            with self.lock:
                # 创建修正后的消息
                fixed_msg = LaserScan()
                fixed_msg.header.stamp = self.get_clock().now().to_msg()
                fixed_msg.header.frame_id = 'laser_link'  # 强制使用简单frame_id
                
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
                self.get_logger().debug('发布修正后的激光数据', once=True)
                
        except Exception as e:
            self.get_logger().error(f'激光数据处理异常: {e}')

def main():
    rclpy.init()
    node = LaserForceFix()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()