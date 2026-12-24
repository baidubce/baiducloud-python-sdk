"""
CDSConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CDSConfig(AbstractModel):
    """
    CDSConfig
    """

    def __init__(self, instance_id=None, storage_type=None, capacity=None, source_path=None):
        """
        Initialize CDSConfig instance.

        :param instance_id: 静态挂载（dynamic=false）时必填。CDS实例ID
        :type instance_id: str (optional)

        :param storage_type: 选填。CDS存储类型
        :type storage_type: str (optional)

        :param capacity: 动态挂载（dynamic=true）时必填，容量必须>0
        :type capacity: int (optional)

        :param source_path: source_path attribute
        :type source_path: str (optional)
        """
        super().__init__()
        self.instance_id = instance_id
        self.storage_type = storage_type
        self.capacity = capacity
        self.source_path = source_path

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
        if self.storage_type is not None:
            result['storageType'] = self.storage_type
        if self.capacity is not None:
            result['capacity'] = self.capacity
        if self.source_path is not None:
            result['sourcePath'] = self.source_path
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CDSConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('storageType') is not None:
            self.storage_type = m.get('storageType')
        if m.get('capacity') is not None:
            self.capacity = m.get('capacity')
        if m.get('sourcePath') is not None:
            self.source_path = m.get('sourcePath')
        return self
