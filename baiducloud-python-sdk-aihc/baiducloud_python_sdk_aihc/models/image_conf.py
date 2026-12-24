"""
ImageConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ImageConf(AbstractModel):
    """
    ImageConf
    """

    def __init__(self, image_type=None, image_url=None, username=None, password=None):
        """
        Initialize ImageConf instance.

        :param image_type: 必填。镜像类型 0：预置镜像 1:ccr 2:其他
        :type image_type: int (optional)

        :param image_url: 必填。镜像
        :type image_url: str (optional)

        :param username: 选填。镜像拉取用户名
        :type username: str (optional)

        :param password: 选填。镜像拉取密码
        :type password: str (optional)
        """
        super().__init__()
        self.image_type = image_type
        self.image_url = image_url
        self.username = username
        self.password = password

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
        if self.image_url is not None:
            result['imageUrl'] = self.image_url
        if self.username is not None:
            result['username'] = self.username
        if self.password is not None:
            result['password'] = self.password
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ImageConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('imageType') is not None:
            self.image_type = m.get('imageType')
        if m.get('imageUrl') is not None:
            self.image_url = m.get('imageUrl')
        if m.get('username') is not None:
            self.username = m.get('username')
        if m.get('password') is not None:
            self.password = m.get('password')
        return self
