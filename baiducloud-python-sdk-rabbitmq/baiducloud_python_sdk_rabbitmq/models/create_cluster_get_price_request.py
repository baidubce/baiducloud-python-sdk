"""
Request entity for CreateClusterGetPriceRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateClusterGetPriceRequest(AbstractModel):
    """
    Request entity for CreateClusterGetPriceRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self, payment, node_type, number_of_broker_nodes, storage_type, storage_size, time_length=None, time_unit=None
    ):
        """
        Initialize CreateClusterGetPriceRequest request entity.

        :param payment: 付费方式，区分大小写。`Postpaid` 表示后付费，`Prepaid` 表示预付费。
        :type payment: str (required)

        :param time_length: 预付费时,购买时长。按月可选 1～12、24 或 36 个月，按年可选 1～3 年。
        :type time_length: int (optional)

        :param time_unit: 预付费时,购买时长单位。`month` 表示月，`year` 表示年。
        :type time_unit: str (optional)

        :param node_type: 节点规格名称，例如 `rabbitmq.c4.c2m4`。请选择当前账号在目标地域可用的规格。
        :type node_type: str (required)

        :param number_of_broker_nodes: 集群的 Broker 节点总数，取正奇数，例如 `1`、`3`、`5`。允许的节点数范围以目标地域的配置为准。
        :type number_of_broker_nodes: int (required)

        :param storage_type: 磁盘类型，不区分大小写，例如 `ssd` 或 `enhanced_ssd_pl1`。支持的类型以目标地域的配置为准。
        :type storage_type: str (required)

        :param storage_size: 每个节点的磁盘容量，单位为 GB。每个节点使用 1 块磁盘，容量至少为 100 GB，上限以目标地域的配置为准。
        :type storage_size: int (required)
        """
        super().__init__()
        self.payment = payment
        self.time_length = time_length
        self.time_unit = time_unit
        self.node_type = node_type
        self.number_of_broker_nodes = number_of_broker_nodes
        self.storage_type = storage_type
        self.storage_size = storage_size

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
        if self.payment is not None:
            result['payment'] = self.payment
        if self.time_length is not None:
            result['timeLength'] = self.time_length
        if self.time_unit is not None:
            result['timeUnit'] = self.time_unit
        if self.node_type is not None:
            result['nodeType'] = self.node_type
        if self.number_of_broker_nodes is not None:
            result['numberOfBrokerNodes'] = self.number_of_broker_nodes
        if self.storage_type is not None:
            result['storageType'] = self.storage_type
        if self.storage_size is not None:
            result['storageSize'] = self.storage_size
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateClusterGetPriceRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('payment') is not None:
            self.payment = m.get('payment')
        if m.get('timeLength') is not None:
            self.time_length = m.get('timeLength')
        if m.get('timeUnit') is not None:
            self.time_unit = m.get('timeUnit')
        if m.get('nodeType') is not None:
            self.node_type = m.get('nodeType')
        if m.get('numberOfBrokerNodes') is not None:
            self.number_of_broker_nodes = m.get('numberOfBrokerNodes')
        if m.get('storageType') is not None:
            self.storage_type = m.get('storageType')
        if m.get('storageSize') is not None:
            self.storage_size = m.get('storageSize')
        return self
