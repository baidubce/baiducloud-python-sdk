"""
Request entity for QueryClusterListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryClusterListRequest(AbstractModel):
    """
    Request entity for QueryClusterListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        marker=None,
        max_keys=None,
        cluster_name=None,
        state=None,
        mode=None,
        rabbitmq_version=None,
        payment=None,
        tag_key=None,
        tag_value=None,
    ):
        """
        Initialize QueryClusterListRequest request entity.

        :param marker: marker parameter
        :type marker: str (optional)

        :param max_keys: max_keys parameter
        :type max_keys: int (optional)

        :param cluster_name: cluster_name parameter
        :type cluster_name: str (optional)

        :param state: state parameter
        :type state: str (optional)

        :param mode: mode parameter
        :type mode: str (optional)

        :param rabbitmq_version: rabbitmq_version parameter
        :type rabbitmq_version: str (optional)

        :param payment: payment parameter
        :type payment: str (optional)

        :param tag_key: tag_key parameter
        :type tag_key: str (optional)

        :param tag_value: tag_value parameter
        :type tag_value: str (optional)
        """
        super().__init__()
        self.marker = marker
        self.max_keys = max_keys
        self.cluster_name = cluster_name
        self.state = state
        self.mode = mode
        self.rabbitmq_version = rabbitmq_version
        self.payment = payment
        self.tag_key = tag_key
        self.tag_value = tag_value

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
        :rtype: QueryClusterListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        if m.get('maxKeys') is not None:
            self.max_keys = m.get('maxKeys')
        if m.get('clusterName') is not None:
            self.cluster_name = m.get('clusterName')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('mode') is not None:
            self.mode = m.get('mode')
        if m.get('rabbitmqVersion') is not None:
            self.rabbitmq_version = m.get('rabbitmqVersion')
        if m.get('payment') is not None:
            self.payment = m.get('payment')
        if m.get('tagKey') is not None:
            self.tag_key = m.get('tagKey')
        if m.get('tagValue') is not None:
            self.tag_value = m.get('tagValue')
        return self
