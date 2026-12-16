"""
DbInstanceSimpleModel information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DbInstanceSimpleModel(AbstractModel):
    """
    DbInstanceSimpleModel
    """

    def __init__(self, db_instance_id=None, connection_string=None, port=None):
        """
        Initialize DbInstanceSimpleModel instance.

        :param db_instance_id:
        :type db_instance_id: str (optional)

        :param connection_string:
        :type connection_string: str (optional)

        :param port:
        :type port: str (optional)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.connection_string = connection_string
        self.port = port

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
        if self.db_instance_id is not None:
            result['dbInstanceId'] = self.db_instance_id
        if self.connection_string is not None:
            result['connectionString'] = self.connection_string
        if self.port is not None:
            result['port'] = self.port
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DbInstanceSimpleModel

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('connectionString') is not None:
            self.connection_string = m.get('connectionString')
        if m.get('port') is not None:
            self.port = m.get('port')
        return self
