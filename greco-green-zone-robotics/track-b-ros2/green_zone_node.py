#!/usr/bin/env python3
"""
ROS2 node scaffold for Green Zone command gating.

Topics:
- subscribes: /cmd_vel
- publishes: /cmd_vel_safe
- publishes: /green_zone/verdict
"""

import importlib
import importlib.util


def has_ros2() -> bool:
    return all(
        importlib.util.find_spec(name) is not None
        for name in ("rclpy", "geometry_msgs.msg", "std_msgs.msg")
    )


def compute_verdict(linear: float, angular: float) -> str:
    if abs(linear) > 1.0 or abs(angular) > 1.0:
        return "DAMP"
    return "COMMIT"


if __name__ == "__main__":
    if not has_ros2():
        print("ROS2 not installed. Use track-a/stdio_governor.py for non-ROS runtime.")
        raise SystemExit(0)

    rclpy = importlib.import_module("rclpy")
    Twist = importlib.import_module("geometry_msgs.msg").Twist
    String = importlib.import_module("std_msgs.msg").String

    class GreenZoneNode(rclpy.node.Node):
        def __init__(self):
            super().__init__("green_zone_governor")
            self.pub_safe = self.create_publisher(Twist, "/cmd_vel_safe", 10)
            self.pub_verdict = self.create_publisher(String, "/green_zone/verdict", 10)
            self.create_subscription(Twist, "/cmd_vel", self.on_cmd, 10)

        def on_cmd(self, msg: Twist):
            v = compute_verdict(msg.linear.x, msg.angular.z)
            safe = Twist()
            if v == "COMMIT":
                safe = msg
            elif v == "DAMP":
                safe.linear.x = msg.linear.x * 0.5
                safe.angular.z = msg.angular.z * 0.5

            verdict_msg = String()
            verdict_msg.data = v
            self.pub_safe.publish(safe)
            self.pub_verdict.publish(verdict_msg)

    rclpy.init()
    node = GreenZoneNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
