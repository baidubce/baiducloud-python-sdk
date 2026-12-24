"""
StorageConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.volumn_conf import VolumnConf


class StorageConf(AbstractModel):
    """
    StorageConf
    """

    def __init__(self, shm_size=None, volumns=None):
        """
        Initialize StorageConf instance.

        :param shm_size: 选填。共享内存大小，单位GiB，默认为0
        :type shm_size: int (optional)

        :param volumns: 选填。存储卷配置
        :type volumns: List[VolumnConf] (optional)
        """
        super().__init__()
        self.shm_size = shm_size
        self.volumns = volumns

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
        if self.shm_size is not None:
            result['shmSize'] = self.shm_size
        if self.volumns is not None:
            result['volumns'] = [i.to_dict() for i in self.volumns]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: StorageConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('shmSize') is not None:
            self.shm_size = m.get('shmSize')
        if m.get('volumns') is not None:
            self.volumns = [VolumnConf().from_dict(i) for i in m.get('volumns')]
        return self
