// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from example_ros2_interface:msg/RobotStatus.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "example_ros2_interface/msg/robot_status.h"


#ifndef EXAMPLE_ROS2_INTERFACE__MSG__DETAIL__ROBOT_STATUS__STRUCT_H_
#define EXAMPLE_ROS2_INTERFACE__MSG__DETAIL__ROBOT_STATUS__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

// Constants defined in the message

/// Constant 'STATUS_MOVEING'.
enum
{
  example_ros2_interface__msg__RobotStatus__STATUS_MOVEING = 1ul
};

/// Constant 'STATUS_STOP'.
enum
{
  example_ros2_interface__msg__RobotStatus__STATUS_STOP = 1ul
};

/// Struct defined in msg/RobotStatus in the package example_ros2_interface.
typedef struct example_ros2_interface__msg__RobotStatus
{
  uint32_t status;
  float pose;
} example_ros2_interface__msg__RobotStatus;

// Struct for a sequence of example_ros2_interface__msg__RobotStatus.
typedef struct example_ros2_interface__msg__RobotStatus__Sequence
{
  example_ros2_interface__msg__RobotStatus * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} example_ros2_interface__msg__RobotStatus__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // EXAMPLE_ROS2_INTERFACE__MSG__DETAIL__ROBOT_STATUS__STRUCT_H_
