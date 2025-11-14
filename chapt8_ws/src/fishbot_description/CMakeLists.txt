cmake_minimum_required(VERSION 3.8)
project(fishbot_description)

find_package(ament_cmake REQUIRED)
find_package(ros_gz_sim REQUIRED)
find_package(tf2 REQUIRED)
find_package(rclpy REQUIRED)
find_package(sensor_msgs REQUIRED)

install(
  DIRECTORY urdf launch params config worlds 
  DESTINATION share/${PROJECT_NAME}
)
install(PROGRAMS
  scripts/laser_frame_fixer.py
  DESTINATION lib/${PROJECT_NAME}
)
ament_package()