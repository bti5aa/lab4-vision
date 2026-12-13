from setuptools import setup

package_name = 'lab4_vision'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='bti5a',
    maintainer_email='bti5a@example.com',
    description='ROS 2 Face Detection Lab 4',
    license='MIT',
entry_points={
    'console_scripts': [
        'image_publisher = lab4_vision.image_publisher:main',
        'detection_node = lab4_vision.detection_node:main',
    ],
  },
)
