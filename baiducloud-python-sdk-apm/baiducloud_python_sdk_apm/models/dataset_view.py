"""
DatasetView information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.log_store_view import LogStoreView


class DatasetView(AbstractModel):
    """
    DatasetView
    """

    def __init__(
        self, id=None, name=None, description=None, created_timestamp=None, updated_timestamp=None, log_store=None
    ):
        """
        Initialize DatasetView instance.

        :param id: 数据集 ID。
        :type id: str (optional)

        :param name: 数据集名称。
        :type name: str (optional)

        :param description: 描述。
        :type description: str (optional)

        :param created_timestamp: 创建时间，使用 UTC 时间。
        :type created_timestamp: str (optional)

        :param updated_timestamp: 最近更新时间，使用 UTC 时间。
        :type updated_timestamp: str (optional)

        :param log_store: log_store attribute
        :type log_store: LogStoreView (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.description = description
        self.created_timestamp = created_timestamp
        self.updated_timestamp = updated_timestamp
        self.log_store = log_store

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
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.created_timestamp is not None:
            result['createdTimestamp'] = self.created_timestamp
        if self.updated_timestamp is not None:
            result['updatedTimestamp'] = self.updated_timestamp
        if self.log_store is not None:
            result['logStore'] = self.log_store.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DatasetView

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('createdTimestamp') is not None:
            self.created_timestamp = m.get('createdTimestamp')
        if m.get('updatedTimestamp') is not None:
            self.updated_timestamp = m.get('updatedTimestamp')
        if m.get('logStore') is not None:
            self.log_store = LogStoreView().from_dict(m.get('logStore'))
        return self
