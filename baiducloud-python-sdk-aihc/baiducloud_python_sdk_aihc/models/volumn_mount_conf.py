"""
VolumnMountConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class VolumnMountConf(AbstractModel):
    """
    VolumnMountConf
    """

    def __init__(self, volumn_name=None, mount_path=None, read_only=None):
        """
        Initialize VolumnMountConf instance.

        :param volumn_name: 必填。卷名
        :type volumn_name: str (optional)

        :param mount_path: 必填。挂载到容器的地址
        :type mount_path: str (optional)

        :param read_only: 选填。默认为false
        :type read_only: bool (optional)
        """
        super().__init__()
        self.volumn_name = volumn_name
        self.mount_path = mount_path
        self.read_only = read_only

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
        if self.volumn_name is not None:
            result['volumnName'] = self.volumn_name
        if self.mount_path is not None:
            result['mountPath'] = self.mount_path
        if self.read_only is not None:
            result['readOnly'] = self.read_only
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: VolumnMountConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('volumnName') is not None:
            self.volumn_name = m.get('volumnName')
        if m.get('mountPath') is not None:
            self.mount_path = m.get('mountPath')
        if m.get('readOnly') is not None:
            self.read_only = m.get('readOnly')
        return self
