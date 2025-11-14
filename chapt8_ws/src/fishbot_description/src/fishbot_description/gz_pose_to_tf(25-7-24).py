#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
from tf2_msgs.msg import TFMessage

class GzPoseToTf(Node):
    def __init__(self):
        super().__init__('gz_pose_to_tf')
        self.get_logger().info('节点启动成功，等待Gazebo位姿数据...')  # 调试输出
        self.tf_broadcaster = TransformBroadcaster(self)
        self.subscription = self.create_subscription(
            TFMessage,
            '/world/default/pose/info',  # Gazebo默认的全局位姿话题
            #'/model/fishbot_base/pose',
            self.pose_callback,
            10)
        
    def pose_callback(self, msg):
        if not msg.transforms:
            self.get_logger().warn('收到空位姿数据', once=True)
            return
        
        #self.get_logger().info(f'收到位姿数据: {len(msg.transforms)}个变换')  # 调试输出
        #self.get_logger().info(f'收到位姿数据，子坐标系: {msg.transforms[0].child_frame_id}', once=True)
        
        for transform in msg.transforms:
            if 'fishbot_base::link::base_link' in transform.child_frame_id:
                tf = TransformStamped()
                tf.header.stamp = self.get_clock().now().to_msg()
                tf.header.frame_id = 'odom'
                tf.child_frame_id = 'base_footprint'
                #2025-07-24
                # 坐标变换处理（关键修正）
                #tf.transform.translation.x = transform.transform.translation.x
                #tf.transform.translation.y = transform.transform.translation.y
                #tf.transform.translation.z = 0.0  # 忽略Z轴变化
            
                # 保持与Gazebo相同的旋转
                #tf.transform.rotation = transform.transform.rotation                
                #2025-07-24                
                tf.transform = transform.transform
                self.tf_broadcaster.sendTransform(tf)
                self.get_logger().info('发布base_footprintuan 变换', throttle_duration_sec=1)
                return
        self.get_logger().warn(f'未找到fishbot_base的位姿数据,收到: {[t.child_frame_id for t in msg.transforms]}', once=True)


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