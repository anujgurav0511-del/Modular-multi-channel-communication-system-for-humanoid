from setuptools import setup

package_name = 'comm_stubs'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Anuj',
    maintainer_email='anuj@example.com',
    description='Communication stubs and a channel selector node',
    license='Apache License 2.0',
    entry_points={
    'console_scripts': [
        'channel_selector = comm_stubs.channel_selector:main',
        'wifi_stub = comm_stubs.wifi_stub:main',
        'gps_stub = comm_stubs.gps_stub:main',
        'sat_stub = comm_stubs.sat_stub:main',
        'lpd_stub = comm_stubs.lpd_stub:main',
    ],
},

)

