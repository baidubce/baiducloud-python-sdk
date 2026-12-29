"""
InstanceOS information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InstanceOS(AbstractModel):
    """
    InstanceOS
    """

    def __init__(
        self,
        image_type=None,
        image_name=None,
        os_type=None,
        os_name=None,
        os_version=None,
        os_arch=None,
        os_build=None,
    ):
        """
        Initialize InstanceOS instance.

        :param image_type: image_type attribute
        :type image_type: str (optional)

        :param image_name: 镜像名字。例如ubuntu-14.04.1-server-amd64-201506171832
        :type image_name: str (optional)

        :param os_type: 操作系统类型，可选 [ linux, windows ]
        :type os_type: str (optional)

        :param os_name: os_name attribute
        :type os_name: str (optional)

        :param os_version: 操作系统版本，例如14.04.1 LTS
        :type os_version: str (optional)

        :param os_arch: 操作系统架构。例如x86_64 (64bit)
        :type os_arch: str (optional)

        :param os_build: 镜像创建时间信息，例如2015061700
        :type os_build: str (optional)
        """
        super().__init__()
        self.image_type = image_type
        self.image_name = image_name
        self.os_type = os_type
        self.os_name = os_name
        self.os_version = os_version
        self.os_arch = os_arch
        self.os_build = os_build

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.image_type is not None:
            result['imageType'] = self.image_type
        if self.image_name is not None:
            result['imageName'] = self.image_name
        if self.os_type is not None:
            result['osType'] = self.os_type
        if self.os_name is not None:
            result['osName'] = self.os_name
        if self.os_version is not None:
            result['osVersion'] = self.os_version
        if self.os_arch is not None:
            result['osArch'] = self.os_arch
        if self.os_build is not None:
            result['osBuild'] = self.os_build
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InstanceOS

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('imageType') is not None:
            self.image_type = m.get('imageType')
        if m.get('imageName') is not None:
            self.image_name = m.get('imageName')
        if m.get('osType') is not None:
            self.os_type = m.get('osType')
        if m.get('osName') is not None:
            self.os_name = m.get('osName')
        if m.get('osVersion') is not None:
            self.os_version = m.get('osVersion')
        if m.get('osArch') is not None:
            self.os_arch = m.get('osArch')
        if m.get('osBuild') is not None:
            self.os_build = m.get('osBuild')
        return self
