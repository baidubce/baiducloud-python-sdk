"""
CDSConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CDSConfig(AbstractModel):
    """
    CDSConfig
    """

    def __init__(self, disk_path=None, storage_type=None, cds_size=None, snapshot_id=None, data_device=None):
        """
        Initialize CDSConfig instance.

        :param disk_path: 磁盘路径
        :type disk_path: str (optional)

        :param storage_type: storage_type attribute
        :type storage_type: str (optional)

        :param cds_size: 磁盘空间大小
        :type cds_size: int (optional)

        :param snapshot_id: 快照ID，支持从快照创建磁盘
        :type snapshot_id: str (optional)

        :param data_device: 数据设备标识符，用于指定磁盘对应的数据设备
        :type data_device: str (optional)
        """
        super().__init__()
        self.disk_path = disk_path
        self.storage_type = storage_type
        self.cds_size = cds_size
        self.snapshot_id = snapshot_id
        self.data_device = data_device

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
        if self.disk_path is not None:
            result['diskPath'] = self.disk_path
        if self.storage_type is not None:
            result['storageType'] = self.storage_type
        if self.cds_size is not None:
            result['cdsSize'] = self.cds_size
        if self.snapshot_id is not None:
            result['snapshotID'] = self.snapshot_id
        if self.data_device is not None:
            result['dataDevice'] = self.data_device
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
        if m.get('diskPath') is not None:
            self.disk_path = m.get('diskPath')
        if m.get('storageType') is not None:
            self.storage_type = m.get('storageType')
        if m.get('cdsSize') is not None:
            self.cds_size = m.get('cdsSize')
        if m.get('snapshotID') is not None:
            self.snapshot_id = m.get('snapshotID')
        if m.get('dataDevice') is not None:
            self.data_device = m.get('dataDevice')
        return self
