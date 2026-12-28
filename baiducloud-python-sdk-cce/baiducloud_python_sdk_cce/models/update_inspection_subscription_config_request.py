"""
Request entity for UpdateInspectionSubscriptionConfigRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_cce.models.inspection_config import InspectionConfig
from baiducloud_python_sdk_cce.models.subscription_config import SubscriptionConfig


class UpdateInspectionSubscriptionConfigRequest(AbstractModel):
    """
    Request entity for UpdateInspectionSubscriptionConfigRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, inspection_config, subscription_config):
        """
        Initialize UpdateInspectionSubscriptionConfigRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param inspection_config: inspection_config parameter
        :type inspection_config: InspectionConfig (required)

        :param subscription_config: subscription_config parameter
        :type subscription_config: SubscriptionConfig (required)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.inspection_config = inspection_config
        self.subscription_config = subscription_config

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
        if self.inspection_config is not None:
            result['inspectionConfig'] = self.inspection_config.to_dict()
        if self.subscription_config is not None:
            result['subscriptionConfig'] = self.subscription_config.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateInspectionSubscriptionConfigRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('inspectionConfig') is not None:
            self.inspection_config = InspectionConfig().from_dict(m.get('inspectionConfig'))
        if m.get('subscriptionConfig') is not None:
            self.subscription_config = SubscriptionConfig().from_dict(m.get('subscriptionConfig'))
        return self
