"""
Response model for GetInspectionSubscriptionConfigResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cce.models.inspection_config import InspectionConfig
from baiducloud_python_sdk_cce.models.subscription_config import SubscriptionConfig


class GetInspectionSubscriptionConfigResponse(BceResponse):
    """
    GetInspectionSubscriptionConfigResponse
    """

    def __init__(self, inspection_config=None, subscription_config=None):
        """
        Initialize GetInspectionSubscriptionConfigResponse response.

        :param inspection_config: inspection_config field
        :type inspection_config: InspectionConfig (optional)

        :param subscription_config: subscription_config field
        :type subscription_config: SubscriptionConfig (optional)
        """
        super().__init__()
        self.inspection_config = inspection_config
        self.subscription_config = subscription_config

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
        if self.inspection_config is not None:
            result['inspectionConfig'] = self.inspection_config.to_dict()
        if self.subscription_config is not None:
            result['subscriptionConfig'] = self.subscription_config.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetInspectionSubscriptionConfigResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('inspectionConfig') is not None:
            self.inspection_config = InspectionConfig().from_dict(m.get('inspectionConfig'))
        if m.get('subscriptionConfig') is not None:
            self.subscription_config = SubscriptionConfig().from_dict(m.get('subscriptionConfig'))
        return self
