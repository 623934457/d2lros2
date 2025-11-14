#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
from nav_msgs.msg import Odometry  # 使用里程计消息而不是PoseStamped

class GzPoseToTf(Node):
    def __init__(self):
        super().__init__('gz_pose_to_tf')
        self.get_logger().info('节点启动成功，等待里程计数据...')
        self.tf_broadcaster = TransformBroadcaster(self)
        
        # 订阅里程计话题而不是模型位姿
        self.odom_subscription = self.create_subscription(
            Odometry,
            '/odom',  # 使用里程计话题
            self.odom_callback,
            10
        )
        
        # 计数器用于限制日志输出频率
        #self.callback_count = 0
        self.get_logger().info('gz_pose_to_tf node started - waiting for odometry data...')
        
    def odom_callback(self, msg):
        #self.callback_count += 1
        #child_frame_id = msg.child_frame_id
        #if child_frame_id == "fishbot_base/base_footprint":
        #    child_frame_id = "base_footprint"

        # 创建TF变换
        tf = TransformStamped()
        #tf.header.stamp = self.get_clock().now().to_msg()
        tf.header.frame_id = 'odom'
        tf.child_frame_id = 'base_footprint'
        
        # 设置位置和方向
        tf.transform.translation.x = msg.pose.pose.position.x
        tf.transform.translation.y = msg.pose.pose.position.y
        tf.transform.translation.z = msg.pose.pose.position.z
        tf.transform.rotation = msg.pose.pose.orientation

        # 2. base_footprint -> base_link (静态变换)
        
        #t2 = TransformStamped()
        #t2.header.stamp = self.get_clock().now().to_msg()
        #t2.header.frame_id = 'base_footprint'
        #t2.child_frame_id = 'base_link'
        
        #t2.transform.translation.x = 0.0
        #t2.transform.translation.y = 0.0
        #t2.transform.translation.z = 0.05  # 根据URDF中的高度
        
        #t2.transform.rotation.x = 0.0
        #t2.transform.rotation.y = 0.0
        #t2.transform.rotation.z = 0.0
        #t2.transform.rotation.w = 1.0

        # 发布TF变换
        self.tf_broadcaster.sendTransform(tf)
        self.get_logger().debug('Published TF: odom -> base_footprint')
        # 每10次回调输出一次日志，避免过载
        #if self.callback_count % 10 == 0:
        #    self.get_logger().info(f'发布 odom→base_footprint TF变换 (x: {tf.transform.translation.x:.2f}, y: {tf.transform.translation.y:.2f})')
        
        # 发布静态TF（激光雷达等）
        self.publish_static_tfs()

    def publish_static_tfs(self):
        # base_link -> laser_link
        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'base_link'
        t.child_frame_id = 'laser_link'
        
        t.transform.translation.x = 0.0
        t.transform.translation.y = 0.0
        t.transform.translation.z = 0.075  # 根据URDF
        
        t.transform.rotation.x = 0.0
        t.transform.rotation.y = 0.0
        t.transform.rotation.z = 0.0
        t.transform.rotation.w = 1.0
        
        self.tf_broadcaster.sendTransform(t)


def main():
    rclpy.init()
    node = GzPoseToTf()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('节点关闭')
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()