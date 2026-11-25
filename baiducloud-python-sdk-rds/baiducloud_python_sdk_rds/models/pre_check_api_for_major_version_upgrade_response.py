"""
Request entity for PreCheckApiForMajorVersionUpgradeResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class PreCheckApiForMajorVersionUpgradeResponse(BceResponse):
    """
    PreCheckApiForMajorVersionUpgradeResponse
    """

    def __init__(self, tde_status=None, sysdb=None, gtid=None, noninnodb=None, fts=None, event=None, trigger=None):
        """
        Initialize PreCheckApiForMajorVersionUpgradeResponse response.

        :param tde_status: 检查实例是否开启TDE
        :type tde_status: str (optional)

        :param sysdb: 检查实例是否存在sys库
        :type sysdb: str (optional)

        :param gtid: 检查实例是否开启GTID
        :type gtid: str (optional)

        :param noninnodb: 检查实例是否存在非InnoDB表
        :type noninnodb: str (optional)

        :param fts: 检查实例数据库是否有Fts索引
        :type fts: str (optional)

        :param event: 检查实例数据库是否有event
        :type event: str (optional)

        :param trigger: 检查实例数据库是否有trigger
        :type trigger: str (optional)
        """
        super().__init__()
        self.tde_status = tde_status
        self.sysdb = sysdb
        self.gtid = gtid
        self.noninnodb = noninnodb
        self.fts = fts
        self.event = event
        self.trigger = trigger

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.tde_status is not None:
            result['tdeStatus'] = self.tde_status
        if self.sysdb is not None:
            result['sysdb'] = self.sysdb
        if self.gtid is not None:
            result['gtid'] = self.gtid
        if self.noninnodb is not None:
            result['noninnodb'] = self.noninnodb
        if self.fts is not None:
            result['fts'] = self.fts
        if self.event is not None:
            result['event'] = self.event
        if self.trigger is not None:
            result['trigger'] = self.trigger
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PreCheckApiForMajorVersionUpgradeResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('tdeStatus') is not None:
            self.tde_status = m.get('tdeStatus')
        if m.get('sysdb') is not None:
            self.sysdb = m.get('sysdb')
        if m.get('gtid') is not None:
            self.gtid = m.get('gtid')
        if m.get('noninnodb') is not None:
            self.noninnodb = m.get('noninnodb')
        if m.get('fts') is not None:
            self.fts = m.get('fts')
        if m.get('event') is not None:
            self.event = m.get('event')
        if m.get('trigger') is not None:
            self.trigger = m.get('trigger')
        return self
