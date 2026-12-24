"""
ServiceChangeRecord information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ServiceChangeRecord(AbstractModel):
    """
    ServiceChangeRecord
    """

    def __init__(self, change_id=None, prev=None, change_type=None, description=None, creator=None, created_at=None):
        """
        Initialize ServiceChangeRecord instance.

        :param change_id: 变更ID
        :type change_id: str (optional)

        :param prev: 前一条变更记录
        :type prev: str (optional)

        :param change_type: 变更类型，1:创建 2:更新 3:扩缩容 4:流量接入变更
        :type change_type: int (optional)

        :param description: 变更描述
        :type description: str (optional)

        :param creator: 操作人
        :type creator: str (optional)

        :param created_at: 变更创建时间
        :type created_at: int (optional)
        """
        super().__init__()
        self.change_id = change_id
        self.prev = prev
        self.change_type = change_type
        self.description = description
        self.creator = creator
        self.created_at = created_at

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
        if self.change_id is not None:
            result['changeId'] = self.change_id
        if self.prev is not None:
            result['prev'] = self.prev
        if self.change_type is not None:
            result['changeType'] = self.change_type
        if self.description is not None:
            result['description'] = self.description
        if self.creator is not None:
            result['creator'] = self.creator
        if self.created_at is not None:
            result['createdAt'] = self.created_at
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ServiceChangeRecord

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('changeId') is not None:
            self.change_id = m.get('changeId')
        if m.get('prev') is not None:
            self.prev = m.get('prev')
        if m.get('changeType') is not None:
            self.change_type = m.get('changeType')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('creator') is not None:
            self.creator = m.get('creator')
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')
        return self
