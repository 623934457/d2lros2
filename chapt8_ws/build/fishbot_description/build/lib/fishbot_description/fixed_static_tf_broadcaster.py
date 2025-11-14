#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from tf2_ros import StaticTransformBroadcaster
from geometry_msgs.msg import TransformStamped

class FixedStaticTFBroadcaster(Node):
    def __init__(self):
        super().__init__('fixed_static_tf_broadcaster')
        
        self.static_broadcaster = StaticTransformBroadcaster(self)
        
        # 发布带有正确时间戳的静态变换
        self.publish_static_transforms()
        
        self.get_logger().info('Fixed Static TF broadcaster started')

    def publish_static_transforms(self):
        static_transforms = []
        
        # 获取当前时间（使用仿真时间）
        now = self.get_clock().now()
        
        # base_footprint 到 base_link
        base_tf = TransformStamped()
        #base_tf.header.stamp = now.to_msg()  # 正确的时间戳
        base_tf.header.frame_id = 'base_footprint'
        base_tf.child_frame_id = 'base_link'
        base_tf.transform.translation.x = 0.0
        base_tf.transform.translation.y = 0.0
        base_tf.transform.translation.z = 0.05
        base_tf.transform.rotation.w = 1.0
        static_transforms.append(base_tf)
        
        # caster_link 变换
        caster_tf = TransformStamped()
        caster_tf.header.stamp = now.to_msg()  # 正确的时间戳
        caster_tf.header.frame_id = 'base_link'
        caster_tf.child_frame_id = 'caster_link'
        caster_tf.transform.translation.x = 0.06
        caster_tf.transform.translation.y = 0.0
        caster_tf.transform.translation.z = -0.076
        caster_tf.transform.rotation.w = 1.0
        static_transforms.append(caster_tf)
        
        # imu_link 变换
        imu_tf = TransformStamped()
        imu_tf.header.stamp = now.to_msg()  # 正确的时间戳
        imu_tf.header.frame_id = 'base_link'
        imu_tf.child_frame_id = 'imu_link'
        imu_tf.transform.translation.x = 0.0
        imu_tf.transform.translation.y = 0.0
        imu_tf.transform.translation.z = 0.02
        imu_tf.transform.rotation.w = 1.0
        static_transforms.append(imu_tf)
        
        # laser_link 变换
        laser_tf = TransformStamped()
        laser_tf.header.stamp = now.to_msg()  # 正确的时间戳
        laser_tf.header.frame_id = 'base_link'
        laser_tf.child_frame_id = 'laser_link'
        laser_tf.transform.translation.x = -0.1
        laser_tf.transform.translation.y = 0.0
        laser_tf.transform.translation.z = 0.05
        laser_tf.transform.rotation.w = 1.0
        static_transforms.append(laser_tf)
        
        # 发布所有静态变换
        self.static_broadcaster.sendTransform(static_transforms)
        self.get_logger().info('Published fixed static transforms with correct timestamps')

def main(args=None):
    rclpy.init(args=args)
    node = FixedStaticTFBroadcaster()
    
    # 保持节点运行以维持静态变换
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()