#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from tf2_ros import StaticTransformBroadcaster
from geometry_msgs.msg import TransformStamped

class StaticTFBroadcaster(Node):
    def __init__(self):
        super().__init__('static_tf_broadcaster')
        
        self.static_broadcaster = StaticTransformBroadcaster(self)
        
        # 发布所有静态变换
        self.publish_static_transforms()
        
        self.get_logger().info('Static TF broadcaster started')

    def publish_static_transforms(self):
        static_transforms = []
        
        # caster_link 变换
        caster_tf = TransformStamped()
        #caster_tf.header.stamp = self.get_clock().now().to_msg()
        caster_tf.header.frame_id = 'base_link'
        caster_tf.child_frame_id = 'caster_link'
        caster_tf.transform.translation.x = 0.0
        caster_tf.transform.translation.y = 0.0
        caster_tf.transform.translation.z = -0.05  # 在 base_link 下方
        caster_tf.transform.rotation.x = 0.0
        caster_tf.transform.rotation.y = 0.0
        caster_tf.transform.rotation.z = 0.0
        caster_tf.transform.rotation.w = 1.0
        static_transforms.append(caster_tf)
        
        # imu_link 变换
        imu_tf = TransformStamped()
        imu_tf.header.stamp = self.get_clock().now().to_msg()
        imu_tf.header.frame_id = 'base_link'
        imu_tf.child_frame_id = 'imu_link'
        imu_tf.transform.translation.x = 0.0
        imu_tf.transform.translation.y = 0.0
        imu_tf.transform.translation.z = 0.05  # 在 base_link 上方
        imu_tf.transform.rotation.x = 0.0
        imu_tf.transform.rotation.y = 0.0
        imu_tf.transform.rotation.z = 0.0
        imu_tf.transform.rotation.w = 1.0
        static_transforms.append(imu_tf)
        
        # 发布所有静态变换
        self.static_broadcaster.sendTransform(static_transforms)
        self.get_logger().info('Published static transforms: caster_link, imu_link')

def main(args=None):
    rclpy.init(args=args)
    node = StaticTFBroadcaster()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()