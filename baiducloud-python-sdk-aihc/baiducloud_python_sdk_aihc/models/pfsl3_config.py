"""
PFSL3Config information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PFSL3Config(AbstractModel):
    """
    PFSL3Config
    """

    def __init__(self, instance_id=None, src_path=None, mount_point=None):
        """
        Initialize PFSL3Config instance.

        :param instance_id: 必填。PFS L3实例ID
        :type instance_id: str (optional)

        :param src_path: 必填。源路径，必须为非空绝对路径，不允许NUL字符；字段名为srcPath，不是sourcePath
        :type src_path: str (optional)

        :param mount_point: 必填。挂载点地址
        :type mount_point: str (optional)
        """
        super().__init__()
        self.instance_id = instance_id
        self.src_path = src_path
        self.mount_point = mount_point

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
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id
        if self.src_path is not None:
            result['srcPath'] = self.src_path
        if self.mount_point is not None:
            result['mountPoint'] = self.mount_point
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PFSL3Config

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('srcPath') is not None:
            self.src_path = m.get('srcPath')
        if m.get('mountPoint') is not None:
            self.mount_point = m.get('mountPoint')
        return self
