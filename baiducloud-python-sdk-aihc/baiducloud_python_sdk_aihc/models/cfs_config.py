"""
CFSConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CFSConfig(AbstractModel):
    """
    CFSConfig
    """

    def __init__(self, instance_id=None, source_path=None, mount_point=None):
        """
        Initialize CFSConfig instance.

        :param instance_id: 必填。CFS实例ID
        :type instance_id: str (optional)

        :param source_path: volumeType为cfs时必填。CFS中的源路径，不能为空
        :type source_path: str (optional)

        :param mount_point: volumeType为cfs时必填。CFS挂载点地址
        :type mount_point: str (optional)
        """
        super().__init__()
        self.instance_id = instance_id
        self.source_path = source_path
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
        if self.source_path is not None:
            result['sourcePath'] = self.source_path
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
        :rtype: CFSConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('sourcePath') is not None:
            self.source_path = m.get('sourcePath')
        if m.get('mountPoint') is not None:
            self.mount_point = m.get('mountPoint')
        return self
