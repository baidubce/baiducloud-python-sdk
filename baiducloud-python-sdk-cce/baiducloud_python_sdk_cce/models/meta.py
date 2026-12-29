"""
Meta information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.install_info import InstallInfo


class Meta(AbstractModel):
    """
    Meta
    """

    def __init__(
        self,
        name=None,
        type=None,
        latest_version=None,
        short_introduction=None,
        default_params=None,
        install_info=None,
    ):
        """
        Initialize Meta instance.

        :param name: 组件名称
        :type name: str (optional)

        :param type: type attribute
        :type type: str (optional)

        :param latest_version: 组件的最新版本
        :type latest_version: str (optional)

        :param short_introduction: 组件简介
        :type short_introduction: str (optional)

        :param default_params: 组件默认部署参数
        :type default_params: str (optional)

        :param install_info: install_info attribute
        :type install_info: InstallInfo (optional)
        """
        super().__init__()
        self.name = name
        self.type = type
        self.latest_version = latest_version
        self.short_introduction = short_introduction
        self.default_params = default_params
        self.install_info = install_info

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
        if self.name is not None:
            result['name'] = self.name
        if self.type is not None:
            result['type'] = self.type
        if self.latest_version is not None:
            result['latestVersion'] = self.latest_version
        if self.short_introduction is not None:
            result['shortIntroduction'] = self.short_introduction
        if self.default_params is not None:
            result['defaultParams'] = self.default_params
        if self.install_info is not None:
            result['installInfo'] = self.install_info.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Meta

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('latestVersion') is not None:
            self.latest_version = m.get('latestVersion')
        if m.get('shortIntroduction') is not None:
            self.short_introduction = m.get('shortIntroduction')
        if m.get('defaultParams') is not None:
            self.default_params = m.get('defaultParams')
        if m.get('installInfo') is not None:
            self.install_info = InstallInfo().from_dict(m.get('installInfo'))
        return self
