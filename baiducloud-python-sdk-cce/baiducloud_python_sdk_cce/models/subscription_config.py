"""
SubscriptionConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class SubscriptionConfig(AbstractModel):
    """
    SubscriptionConfig
    """

    def __init__(self, is_subscription_enabled=None, subscription_frequency=None, receive_method=None):
        """
        Initialize SubscriptionConfig instance.

        :param is_subscription_enabled: 必填。是否开启报告订阅
        :type is_subscription_enabled: bool (optional)

        :param subscription_frequency: 必填。报告发送频率
        :type subscription_frequency: str (optional)

        :param receive_method: receive_method attribute
        :type receive_method: List[List[str]] (optional)
        """
        super().__init__()
        self.is_subscription_enabled = is_subscription_enabled
        self.subscription_frequency = subscription_frequency
        self.receive_method = receive_method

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
        if self.is_subscription_enabled is not None:
            result['isSubscriptionEnabled'] = self.is_subscription_enabled
        if self.subscription_frequency is not None:
            result['subscriptionFrequency'] = self.subscription_frequency
        if self.receive_method is not None:
            result['receiveMethod'] = self.receive_method
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SubscriptionConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('isSubscriptionEnabled') is not None:
            self.is_subscription_enabled = m.get('isSubscriptionEnabled')
        if m.get('subscriptionFrequency') is not None:
            self.subscription_frequency = m.get('subscriptionFrequency')
        if m.get('receiveMethod') is not None:
            self.receive_method = m.get('receiveMethod')
        return self
