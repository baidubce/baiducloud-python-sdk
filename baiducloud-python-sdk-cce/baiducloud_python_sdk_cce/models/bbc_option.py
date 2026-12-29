"""
BBCOption information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class BBCOption(AbstractModel):
    """
    BBCOption
    """

    def __init__(self, reserve_data=None, raid_id=None, sys_disk_size=None, flavor=None, disk_info=None):
        """
        Initialize BBCOption instance.

        :param reserve_data: 是否保留数据
        :type reserve_data: bool (optional)

        :param raid_id: 磁盘阵列类型 ID；reserveData=false 时必填, reserveData=true 时不生效
        :type raid_id: str (optional)

        :param sys_disk_size: 系统盘分配大小，单位 GB；reserveData=false 时必填, reserveData=true 时不生效
        :type sys_disk_size: int (optional)

        :param flavor: 套餐ID，例：BBC-G4-02S
        :type flavor: str (optional)

        :param disk_info: 磁盘阵列类型，例：Raid5, 不支持 raid 的 bbc，设置为 NoRaid。
        :type disk_info: str (optional)
        """
        super().__init__()
        self.reserve_data = reserve_data
        self.raid_id = raid_id
        self.sys_disk_size = sys_disk_size
        self.flavor = flavor
        self.disk_info = disk_info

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
        if self.reserve_data is not None:
            result['reserveData'] = self.reserve_data
        if self.raid_id is not None:
            result['raidID'] = self.raid_id
        if self.sys_disk_size is not None:
            result['sysDiskSize'] = self.sys_disk_size
        if self.flavor is not None:
            result['flavor'] = self.flavor
        if self.disk_info is not None:
            result['diskInfo'] = self.disk_info
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: BBCOption

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('reserveData') is not None:
            self.reserve_data = m.get('reserveData')
        if m.get('raidID') is not None:
            self.raid_id = m.get('raidID')
        if m.get('sysDiskSize') is not None:
            self.sys_disk_size = m.get('sysDiskSize')
        if m.get('flavor') is not None:
            self.flavor = m.get('flavor')
        if m.get('diskInfo') is not None:
            self.disk_info = m.get('diskInfo')
        return self
