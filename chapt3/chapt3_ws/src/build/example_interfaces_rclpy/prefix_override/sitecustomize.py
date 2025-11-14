import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/gao/d2lros2/chapt3/chapt3_ws/src/install/example_interfaces_rclpy'
