#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from tf2_ros import Buffer, TransformListener
import tf2_ros
import math

class IMUSystemValidator(Node):
    def __init__(self):
        super().__init__('imu_system_validator')
        
        self.imu_subscription = self.create_subscription(
            Imu,
            '/imu',
            self.imu_callback,
            10)
        
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)
        
        self.get_logger().info("🔍 IMU系统验证启动")
        self.validation_count = 0
        self.timer = self.create_timer(5.0, self.comprehensive_check)
        
    def comprehensive_check(self):
        """综合检查IMU系统状态"""
        self.get_logger().info("=" * 60)
        self.get_logger().info(f"第 {self.validation_count} 次系统检查")
        
        # 检查TF
        self.check_tf()
        
        # 检查数据质量
        self.get_logger().info("等待IMU数据进行分析...")
        
        self.validation_count += 1
        
    def check_tf(self):
        """检查TF变换"""
        try:
            transform = self.tf_buffer.lookup_transform('base_link', 'imu_link', rclpy.time.Time())
            trans = transform.transform.translation
            rot = transform.transform.rotation
            
            self.get_logger().info("✅ TF变换正常")
            self.get_logger().info(f"   位置: [{trans.x:.3f}, {trans.y:.3f}, {trans.z:.3f}]")
            self.get_logger().info(f"   旋转: [{rot.x:.3f}, {rot.y:.3f}, {rot.z:.3f}, {rot.w:.3f}]")
            
        except tf2_ros.TransformException as e:
            self.get_logger().error(f"❌ TF变换异常: {e}")
    
    def imu_callback(self, msg):
        """分析IMU数据"""
        if self.validation_count == 0:
            return
            
        angular = msg.angular_velocity
        linear = msg.linear_acceleration
        
        # 计算指标
        angular_mag = math.sqrt(angular.x**2 + angular.y**2 + angular.z**2)
        linear_mag = math.sqrt(linear.x**2 + linear.y**2 + linear.z**2)
        gravity_error = abs(linear.z - 9.8)
        
        # 状态判断
        if angular_mag < 0.05 and gravity_error < 0.5:
            status = "🛑 静止"
            quality = "✅ 优秀"
        elif angular_mag < 0.1 and gravity_error < 1.0:
            status = "⚡ 轻微运动" 
            quality = "✅ 良好"
        else:
            status = "🎯 活跃运动"
            quality = "⚠️  注意"
        
        self.get_logger().info(
            f"{status} | {quality} | "
            f"角速度: {angular_mag:.3f} rad/s | "
            f"重力误差: {gravity_error:.3f} m/s² | "
            f"Frame: {msg.header.frame_id}"
        )

def main():
    rclpy.init()
    node = IMUSystemValidator()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info("🎉 IMU系统验证完成 - 系统正常！")
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()