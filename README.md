# ROS 2 Lab 4 – Face Detection Using OpenCV

## Robotics Course – Advanced ROS 2

### Project Overview

This project implements a real-time face detection pipeline using ROS 2 Jazzy, Python, and OpenCV.

The system consists of two ROS 2 nodes:

1. **Image Publisher Node:** Reads frames from a video file or webcam and publishes them to `/image_raw`.
2. **Face Detection Node:** Receives image frames, detects faces using the OpenCV Haar Cascade classifier, draws bounding boxes, and publishes detection results.

The project also implements custom ROS 2 messages to communicate bounding box coordinates.

## Technologies Used

- ROS 2 Jazzy
- Python 3
- OpenCV
- rclpy
- cv_bridge
- sensor_msgs
- Custom ROS 2 Interfaces
- rqt_image_view

## Project Structure

```text
lab4_ws/
└── src/
    ├── lab4_interfaces/
    │   ├── msg/
    │   │   ├── BBox.msg
    │   │   └── BBoxArray.msg
    │   ├── CMakeLists.txt
    │   └── package.xml
    │
    └── lab4_vision/
        ├── lab4_vision/
        │   ├── __init__.py
        │   ├── image_publisher.py
        │   └── detection_node.py
        ├── resource/
        ├── package.xml
        ├── setup.py
        └── setup.cfg
```

## Custom Message Definitions

### 1. BBox.msg

Defines the coordinates and dimensions of a detected object.

```text
float64 x
float64 y
float64 w
float64 h
```

### 2. BBoxArray.msg

Stores multiple bounding boxes in a single message.

```text
BBox[] boxes
```

## ROS 2 Nodes

### Image Publisher Node

- Reads frames from a video file or webcam.
- Converts OpenCV frames into ROS 2 Image messages using CvBridge.
- Publishes frames to `/image_raw`.
- Adds timestamp and camera frame information.

### Face Detection Node

- Subscribes to `/image_raw`.
- Converts incoming images to grayscale.
- Uses Haar Cascade for face detection.
- Draws green bounding boxes around detected faces.
- Publishes annotated images to `/image_with_detection`.
- Publishes bounding box coordinates to `/raw_detection`.

## ROS 2 Topics

| Topic | Message Type | Description |
|---|---|---|
| `/image_raw` | sensor_msgs/msg/Image | Input image frames |
| `/image_with_detection` | sensor_msgs/msg/Image | Images with detected faces |
| `/raw_detection` | lab4_interfaces/msg/BBoxArray | Bounding box coordinates |

## Installation Requirements

Install the required dependencies:

```bash
sudo apt update

sudo apt install -y \
python3-opencv \
ros-jazzy-cv-bridge \
ros-jazzy-rqt-image-view \
ros-jazzy-image-transport \
python3-colcon-common-extensions \
ros-jazzy-rosidl-default-generators \
ros-jazzy-rosidl-default-runtime
```

## Build Instructions

Navigate to the workspace:

```bash
cd ~/lab4_ws
```

Source ROS 2:

```bash
source /opt/ros/jazzy/setup.bash
```

Build the packages:

```bash
colcon build --packages-up-to lab4_vision
```

Source the workspace:

```bash
source install/setup.bash
```

## Running the Project

Run each node in a separate terminal.

### Terminal 1 – Image Publisher

For video input:

```bash
source /opt/ros/jazzy/setup.bash
source ~/lab4_ws/install/setup.bash

ros2 run lab4_vision image_publisher --ros-args \
-p video_source:=/home/bti5a/lab4_ws/videos/sample_video.mp4
```

Replace the video path with your own video location when necessary.

### Terminal 2 – Face Detection

```bash
source /opt/ros/jazzy/setup.bash
source ~/lab4_ws/install/setup.bash

ros2 run lab4_vision detection_node
```

### Terminal 3 – Image Visualization

```bash
source /opt/ros/jazzy/setup.bash
source ~/lab4_ws/install/setup.bash

ros2 run rqt_image_view rqt_image_view
```

Select:

```text
/image_with_detection
```

### Terminal 4 – Detection Results

To inspect bounding box coordinates:

```bash
ros2 topic echo /raw_detection
```

## Testing and Validation

The following tests were performed:

- Verified successful compilation using `colcon build`.
- Verified both ROS 2 executables.
- Confirmed that the publisher publishes images on `/image_raw`.
- Confirmed that the detection node processes incoming images.
- Verified annotated image output on `/image_with_detection`.
- Verified bounding box coordinates on `/raw_detection`.
- Visualized the detection results using `rqt_image_view`.

Example detection output:

```yaml
boxes:
- x: 340.0
  y: 128.0
  w: 102.0
  h: 102.0
```

The coordinates represent the bounding box position and dimensions in pixels.

## Notes

- The project was developed and tested using ROS 2 Jazzy on Ubuntu 24.04 through WSL.
- A video file was used as the image source because the WSL webcam device was unavailable.
- The Haar Cascade XML classifier is required for face detection.
- The classifier path used in this implementation is:

```text
/usr/share/opencv4/haarcascades/haarcascade_frontalface_default.xml
```

## Author

**Youssef Ehab Hamdy**

Robotics Course – Lab 4

Alexandria Faculty of Engineering
