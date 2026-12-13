
import cv2
from pathlib import Path

import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Image
from cv_bridge import CvBridge


class ImagePublisher(Node):

    def __init__(self):
        super().__init__('image_publisher')

        self.publisher = self.create_publisher(
            Image, '/image_raw', 10
        )

        self.bridge = CvBridge()
        self.cap = None
        self.source_type = None

        self.declare_parameter('camera_index', 0)
        camera_index = self.get_parameter('camera_index').value

        # 1. Try webcam first
        self.get_logger().info(
            f'Trying to open webcam at index {camera_index}...'
        )

        camera = cv2.VideoCapture(camera_index)

        if camera.isOpened():
            ret, frame = camera.read()

            if ret and frame is not None:
                self.cap = camera
                self.source_type = 'camera'
                self.get_logger().info(
                    f'Webcam {camera_index} opened successfully.'
                )
            else:
                camera.release()
        else:
            camera.release()

        # 2. If webcam is unavailable, search for videos
        if self.cap is None:
            self.get_logger().warning(
                'Webcam unavailable. Searching for video files...'
            )

            workspace = Path.home() / 'lab4_ws'
            video_extensions = {
                '.mp4', '.avi', '.mov', '.mkv'
            }

            excluded_dirs = {
                'build', 'install', 'log', '.git',
                '__pycache__'
            }

            video_files = sorted(
                path for path in workspace.rglob('*')
                if path.is_file()
                and path.suffix.lower() in video_extensions
                and not excluded_dirs.intersection(path.parts)
            )

            for video_path in video_files:
                self.get_logger().info(
                    f'Trying video: {video_path}'
                )

                video = cv2.VideoCapture(str(video_path))

                if video.isOpened():
                    ret, frame = video.read()

                    if ret and frame is not None:
                        video.set(cv2.CAP_PROP_POS_FRAMES, 0)
                        self.cap = video
                        self.source_type = 'video'
                        self.get_logger().info(
                            f'Using video: {video_path}'
                        )
                        break

                video.release()

        # 3. Stop clearly if no source is available
        if self.cap is None:
            self.get_logger().error(
                'No webcam or playable video found in ~/lab4_ws.'
            )
            raise RuntimeError('No image source available')

        self.timer = self.create_timer(
            0.033, self.publish_frame
        )

        self.get_logger().info(
            'Image Publisher Started - Publishing /image_raw'
        )

    def publish_frame(self):
        ret, frame = self.cap.read()

        if not ret or frame is None:
            if self.source_type == 'video':
                self.get_logger().info(
                    'Video ended. Restarting from beginning.'
                )
                self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                return

            self.get_logger().warning(
                'Failed to read frame from webcam.'
            )
            return

        msg = self.bridge.cv2_to_imgmsg(
            frame, encoding='bgr8'
        )

        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'camera_frame'

        self.publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = None

    try:
        node = ImagePublisher()
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    except RuntimeError as error:
        print(f'Image Publisher Error: {error}')

    finally:
        if node is not None:
            if node.cap is not None:
                node.cap.release()
            node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
