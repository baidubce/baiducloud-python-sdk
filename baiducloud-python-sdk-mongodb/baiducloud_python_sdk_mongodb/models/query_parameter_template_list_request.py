"""
Request entity for QueryParameterTemplateListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryParameterTemplateListRequest(AbstractModel):
    """
    Request entity for QueryParameterTemplateListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, type=None, cluster_type=None, engine_version=None):
        """
        Initialize QueryParameterTemplateListRequest request entity.

        :param type: type parameter
        :type type: str (optional)

        :param cluster_type: cluster_type parameter
        :type cluster_type: str (optional)

        :param engine_version: engine_version parameter
        :type engine_version: str (optional)
        """
        super().__init__()
        self.type = type
        self.cluster_type = cluster_type
        self.engine_version = engine_version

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
        :rtype: QueryParameterTemplateListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('clusterType') is not None:
            self.cluster_type = m.get('clusterType')
        if m.get('engineVersion') is not None:
            self.engine_version = m.get('engineVersion')
        return self
