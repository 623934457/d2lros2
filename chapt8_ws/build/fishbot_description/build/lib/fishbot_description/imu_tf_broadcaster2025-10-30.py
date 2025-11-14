#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped

class IMUTFBroadcaster(Node):
    def __init__(self):
        super().__init__('imu_tf_broadcaster')
        
        # TF广播器
        self.tf_broadcaster = TransformBroadcaster(self)
        
        # 定时发布静态TF
        self.timer = self.create_timer(0.02, self.publish_tf)  # 50Hz
        
        self.get_logger().info("IMU TF广播器启动")
        
    def publish_tf(self):
        """发布静态TF变换：base_link -> imu_link"""
        t = TransformStamped()
        
        # 设置时间戳
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'base_link'
        t.child_frame_id = 'imu_link'
        
        # 设置变换：IMU在base_link上方2cm
        t.transform.translation.x = 0.0
        t.transform.translation.y = 0.0
        t.transform.translation.z = 0.02
        
        # 固定方向，没有旋转
        t.transform.rotation.x = 0.0
        t.transform.rotation.y = 0.0
        t.transform.rotation.z = 0.0
        t.transform.rotation.w = 1.0
        
        # 发布TF
        self.tf_broadcaster.sendTransform(t)

def main():
    rclpy.init()
    node = IMUTFBroadcaster()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info("IMU TF广播器关闭")
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()