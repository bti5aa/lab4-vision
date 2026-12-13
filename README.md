# ROS 2 Lab 4 – Face Detection Using OpenCV

## Project Overview

This project implements a ROS 2 Jazzy face-detection pipeline using Python, OpenCV, and custom ROS 2 messages.

The system contains two nodes:

1. **Image Publisher:** Tries webcam index 0 first. If the webcam is unavailable, it searches the workspace for a playable video file and publishes frames to `/image_raw`.
2. **Face Detection:** Subscribes to `/image_raw`, detects faces using the OpenCV Haar Cascade classifier, draws bounding boxes, and publishes annotated images and detection coordinates.

## Packages

### `lab4_interfaces`

Custom message definitions:

- `BBox.msg`: `float64 x, y, w, h`
- `BBoxArray.msg`: array of `BBox` messages

### `lab4_vision`

Python ROS 2 nodes:

- `image_publisher`
- `detection_node`

## ROS 2 Topics

| Topic | Message Type | Description |
|---|---|---|
| `/image_raw` | `sensor_msgs/msg/Image` | Original webcam or video frames |
| `/image_with_detection` | `sensor_msgs/msg/Image` | Frames annotated with detected faces |
| `/raw_detection` | `lab4_interfaces/msg/BBoxArray` | Bounding-box coordinates in pixels |

## Requirements

- Ubuntu 24.04
- ROS 2 Jazzy
- Python 3
- OpenCV (`python3-opencv`)
- `cv_bridge`
- `rqt_image_view`

Install the main dependencies if needed:

```bash
sudo apt update
sudo apt install -y python3-opencv ros-jazzy-cv-bridge ros-jazzy-rqt-image-view python3-colcon-common-extensions
```

## Build

Open a terminal and run:

```bash
source /opt/ros/jazzy/setup.bash
cd ~/lab4_ws
colcon build --packages-up-to lab4_vision
source install/setup.bash
```

## Run the Project

Run each command in a separate terminal. Source both ROS 2 and the workspace in every terminal.

### Terminal 1 – Image Publisher

```bash
source /opt/ros/jazzy/setup.bash
source ~/lab4_ws/install/setup.bash
ros2 run lab4_vision image_publisher
```

The node tries webcam index 0 first. If the webcam cannot be opened, it searches recursively inside `~/lab4_ws` for playable `.mp4`, `.avi`, `.mov`, or `.mkv` files. Put a video somewhere inside the workspace if no webcam is available. The selected video loops when it reaches the end.

To use a different webcam index:

```bash
ros2 run lab4_vision image_publisher --ros-args -p camera_index:=1
```

### Terminal 2 – Face Detection

```bash
source /opt/ros/jazzy/setup.bash
source ~/lab4_ws/install/setup.bash
ros2 run lab4_vision detection_node
```

### Terminal 3 – View the Annotated Image

```bash
source /opt/ros/jazzy/setup.bash
source ~/lab4_ws/install/setup.bash
rqt_image_view
```

Select the `/image_with_detection` topic.

### Terminal 4 – Inspect Bounding Boxes

```bash
source /opt/ros/jazzy/setup.bash
source ~/lab4_ws/install/setup.bash
ros2 topic echo /raw_detection
```

To inspect the custom message definition:

```bash
ros2 interface show lab4_interfaces/msg/BBoxArray
```

## Face Detection Model

The detection node uses the OpenCV Haar Cascade file at:

```text
/usr/share/opencv4/haarcascades/haarcascade_frontalface_default.xml
```

Make sure this file is available on the system running the node.

## Validation Performed

- Built the ROS 2 packages with `colcon build --packages-up-to lab4_vision`.
- Confirmed the publisher and detection executables are available.
- Confirmed image publication on `/image_raw`.
- Viewed annotated frames on `/image_with_detection` using `rqt_image_view`.
- Inspected bounding-box messages on `/raw_detection`.

## Notes

- Developed and tested with ROS 2 Jazzy on Ubuntu 24.04 under WSL.
- In the tested WSL environment, webcam index 0 was unavailable, so the publisher successfully fell back to `videos/sample_video.mp4`.
- Video files are intentionally excluded from this repository. Add your own supported video file inside `~/lab4_ws` when needed.

## Author

Youssef Ehab Hamdy

Alexandria Faculty of Engineering
