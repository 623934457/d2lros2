#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster

class OdometryTfPublisher(Node):
    def __init__(self):
        super().__init__('odometry_tf_publisher')
        
        # TF广播器
        self.tf_broadcaster = TransformBroadcaster(self)
        
        # 订阅里程计话题
        self.odom_subscription = self.create_subscription(
            Odometry,
            '/odom',
            self.odom_callback,
            10
        )
        
        self.get_logger().info('动态TF发布器已启动，等待里程计数据...')
        
    def odom_callback(self, msg):
        # 创建TF变换
        transform = TransformStamped()
        
        # 设置时间戳和坐标系
        transform.header.stamp = msg.header.stamp
        transform.header.frame_id = 'odom'
        transform.child_frame_id = 'base_footprint'
        
        # 设置位置（从里程计消息复制）
        transform.transform.translation.x = msg.pose.pose.position.x
        transform.transform.translation.y = msg.pose.pose.position.y
        transform.transform.translation.z = msg.pose.pose.position.z
        
        # 设置方向（从里程计消息复制）
        transform.transform.rotation = msg.pose.pose.orientation
        
        # 发布TF变换
        self.tf_broadcaster.sendTransform(transform)
        self.get_logger().info('发布odom→base_footprint TF变换')

def main():
    rclpy.init()
    node = OdometryTfPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()