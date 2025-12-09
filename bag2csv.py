#!/usr/bin/env python3
"""
Export the /odometry/gps topic from a ROS2 bag into a CSV file, extracting
timestamp + pose (position + orientation) fields.

Usage:
    python3 bag_to_csv_odometry_gps.py <bag_directory_or_file> <output_csv_file>

Notes:
    - This assumes the topic name is exactly "/odometry/gps".
    - It assumes the message type has a field .pose.pose (for example geometry_msgs/PoseStamped or nav_msgs/Odometry).
    - It uses rosbag2_py SequentialReader. :contentReference[oaicite:2]{index=2}
    - It writes CSV header: timestamp_ns, pos_x, pos_y, pos_z, ori_x, ori_y, ori_z, ori_w
"""

import sys
import csv
import os

import rclpy
from rclpy.serialization import deserialize_message
from rosidl_runtime_py.utilities import get_message
import rosbag2_py

# Import message type(s) you expect.
# For example nav_msgs/Odometry:
from nav_msgs.msg import Odometry

def main():
    if len(sys.argv) != 3:
        print("Usage: python3 {} <bag_path> <output_csv>".format(sys.argv[0]))
        sys.exit(1)

    bag_path = sys.argv[1]
    output_csv = sys.argv[2]

    # Check bag_path exists
    if not os.path.exists(bag_path):
        print(f"Error: bag path '{bag_path}' does not exist.")
        sys.exit(2)

    # Initialize ROS (needed to use message types etc)
    rclpy.init(args=None)

    # Create a reader
    reader = rosbag2_py.SequentialReader()

    # Configure storage options: URI = path, storage_id = default (let’s use sqlite3)
    storage_options = rosbag2_py.StorageOptions(uri=bag_path, storage_id='sqlite3')
    converter_options = rosbag2_py.ConverterOptions('', '')  # no conversion
    reader.open(storage_options, converter_options)

    # Get the list of topics metadata
    topic_types = reader.get_all_topics_and_types()  # returns list of TopicMetadata
    # We find the matching topic and its type
    topic_name = '/odometry/gps'
    topic_type = None
    for t in topic_types:
        if t.name == topic_name:
            topic_type = t.type
            break
    if topic_type is None:
        print(f"Error: topic '{topic_name}' not found in bag. Available topics:")
        for t in topic_types:
            print(f"  {t.name} : {t.type}")
        sys.exit(3)

    # We expect type = nav_msgs/msg/Odometry (or maybe geometry_msgs/msg/PoseStamped) etc.
    expected_type = 'nav_msgs/msg/Odometry'
    if topic_type != expected_type:
        print(f"Warning: topic {topic_name} has type {topic_type}, expected {expected_type}. Proceeding anyway.")

    # Prepare CSV
    with open(output_csv, 'w', newline='') as csvfile:
        csv_writer = csv.writer(csvfile)
        # Write header
        csv_writer.writerow(['timestamp_ns', 'pos_x', 'pos_y'])

        # Iterate through messages
        # Use reader.has_next() and reader.read_next() pattern

        while reader.has_next():
            topic, data, tstamp = reader.read_next()
            if topic != topic_name:
                continue

            # Get the message class dynamically
            msg_type = get_message(topic_type)
            msg = deserialize_message(data, msg_type)

            try:
                pos = msg.pose.pose.position
                ori = msg.pose.pose.orientation
            except AttributeError as e:
                print(f"Message on {topic_name} missing pose fields: {e}")
                continue

            csv_writer.writerow([
                tstamp,
                pos.x, pos.y
            ])

    print(f"Finished exporting topic {topic_name} to {output_csv}")

    rclpy.shutdown()


if __name__ == '__main__':
    main()

