
import cv2
import rclpy

from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge

from lab4_interfaces.msg import BBox, BBoxArray


class DetectionNode(Node):

    def __init__(self):
        super().__init__('face_detection_node')

        # Image conversion
        self.bridge = CvBridge()

        # Face detection model
        cascade_path = (
            '/usr/share/opencv4/haarcascades/'
            'haarcascade_frontalface_default.xml'
        )

        self.face_detector = cv2.CascadeClassifier(
            cascade_path
        )

        if self.face_detector.empty():
            raise RuntimeError(
                'Failed to load Haar Cascade model'
            )

        # Image subscriber
        self.subscription = self.create_subscription(
            Image,
            '/image_raw',
            self.image_callback,
            10
        )

        # Annotated image publisher
        self.image_publisher = self.create_publisher(
            Image,
            '/image_with_detection',
            10
        )

        # Bounding boxes publisher
        self.detection_publisher = self.create_publisher(
            BBoxArray,
            '/raw_detection',
            10
        )

        self.get_logger().info(
            'Face Detection Node Started Successfully'
        )

    def image_callback(self, msg):

        try:
            # Convert ROS Image to OpenCV
            frame = self.bridge.imgmsg_to_cv2(
                msg,
                desired_encoding='bgr8'
            )

            # Convert image to grayscale
            gray = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2GRAY
            )

            # Detect faces
            faces = self.face_detector.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
            )

            # Create detection array
            detection_array = BBoxArray()

            # Process detected faces
            for (x, y, w, h) in faces:

                # Draw bounding box
                cv2.rectangle(
                    frame,
                    (x, y),
                    (x + w, y + h),
                    (0, 255, 0),
                    2
                )

                # Add label
                cv2.putText(
                    frame,
                    'Face',
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

                # Create BBox message
                bbox = BBox()

                bbox.x = float(x)
                bbox.y = float(y)
                bbox.w = float(w)
                bbox.h = float(h)

                detection_array.boxes.append(bbox)

            # Publish bounding boxes
            self.detection_publisher.publish(
                detection_array
            )

            # Convert annotated image to ROS message
            output_msg = self.bridge.cv2_to_imgmsg(
                frame,
                encoding='bgr8'
            )

            output_msg.header = msg.header

            # Publish annotated image
            self.image_publisher.publish(
                output_msg
            )

        except Exception as error:

            self.get_logger().error(
                f'Image processing error: {error}'
            )


def main(args=None):

    rclpy.init(args=args)

    node = DetectionNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
