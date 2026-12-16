"""
Request entity for QueryInstanceListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryInstanceListRequest(AbstractModel):
    """
    Request entity for QueryInstanceListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self, marker=None, max_keys=None, engine_version=None, storage_engine=None, db_instance_type=None, ip=None
    ):
        """
        Initialize QueryInstanceListRequest request entity.

        :param marker: marker parameter
        :type marker: str (optional)

        :param max_keys: max_keys parameter
        :type max_keys: int (optional)

        :param engine_version: engine_version parameter
        :type engine_version: str (optional)

        :param storage_engine: storage_engine parameter
        :type storage_engine: str (optional)

        :param db_instance_type: db_instance_type parameter
        :type db_instance_type: str (optional)

        :param ip: ip parameter
        :type ip: str (optional)
        """
        super().__init__()
        self.marker = marker
        self.max_keys = max_keys
        self.engine_version = engine_version
        self.storage_engine = storage_engine
        self.db_instance_type = db_instance_type
        self.ip = ip

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryInstanceListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        if m.get('maxKeys') is not None:
            self.max_keys = m.get('maxKeys')
        if m.get('engineVersion') is not None:
            self.engine_version = m.get('engineVersion')
        if m.get('storageEngine') is not None:
            self.storage_engine = m.get('storageEngine')
        if m.get('dbInstanceType') is not None:
            self.db_instance_type = m.get('dbInstanceType')
        if m.get('ip') is not None:
            self.ip = m.get('ip')
        return self
