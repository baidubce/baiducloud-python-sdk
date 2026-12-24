"""
MigConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class MigConf(AbstractModel):
    """
    MigConf
    """

    def __init__(self, enable=None, card_label=None, gpu_product=None):
        """
        Initialize MigConf instance.

        :param enable: 选填。是否启用MIG，默认false
        :type enable: bool (optional)

        :param card_label: 选填。MIG卡标签
        :type card_label: str (optional)

        :param gpu_product: 开启时必填。MIG GPU产品标识，需符合Kubernetes标签值规则
        :type gpu_product: str (optional)
        """
        super().__init__()
        self.enable = enable
        self.card_label = card_label
        self.gpu_product = gpu_product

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
        if self.enable is not None:
            result['enable'] = self.enable
        if self.card_label is not None:
            result['cardLabel'] = self.card_label
        if self.gpu_product is not None:
            result['gpuProduct'] = self.gpu_product
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: MigConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('enable') is not None:
            self.enable = m.get('enable')
        if m.get('cardLabel') is not None:
            self.card_label = m.get('cardLabel')
        if m.get('gpuProduct') is not None:
            self.gpu_product = m.get('gpuProduct')
        return self
