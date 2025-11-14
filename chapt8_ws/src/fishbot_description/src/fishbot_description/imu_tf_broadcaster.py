#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped

class StaticTFBroadcaster(Node):
    def __init__(self):
        super().__init__('static_tf_broadcaster')
        
        # TF广播器
        self.tf_broadcaster = TransformBroadcaster(self)
        
        # 定时发布静态TF
        self.timer = self.create_timer(0.02, self.publish_tf)  # 50Hz
        
        self.get_logger().info("静态TF广播器启动 - 发布 imu_link 和 caster_link")
        
    def publish_tf(self):
        """发布静态TF变换"""
        transforms = []
        
        # IMU链接变换
        imu_tf = TransformStamped()
        #imu_tf.header.stamp = self.get_clock().now().to_msg()
        imu_tf.header.frame_id = 'base_link'
        imu_tf.child_frame_id = 'imu_link'
        imu_tf.transform.translation.x = 0.0
        imu_tf.transform.translation.y = 0.0
        imu_tf.transform.translation.z = 0.02
        imu_tf.transform.rotation.x = 0.0
        imu_tf.transform.rotation.y = 0.0
        imu_tf.transform.rotation.z = 0.0
        imu_tf.transform.rotation.w = 1.0
        transforms.append(imu_tf)
        
        # Caster链接变换
        caster_tf = TransformStamped()
        caster_tf.header.stamp = self.get_clock().now().to_msg()
        caster_tf.header.frame_id = 'base_link'
        caster_tf.child_frame_id = 'caster_link'
        caster_tf.transform.translation.x = 0.06
        caster_tf.transform.translation.y = 0.0
        caster_tf.transform.translation.z = -0.076
        caster_tf.transform.rotation.x = 0.0
        caster_tf.transform.rotation.y = 0.0
        caster_tf.transform.rotation.z = 0.0
        caster_tf.transform.rotation.w = 1.0
        transforms.append(caster_tf)
        
        # 发布所有TF变换
        self.tf_broadcaster.sendTransform(transforms)

def main():
    rclpy.init()
    node = StaticTFBroadcaster()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info("静态TF广播器关闭")
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()