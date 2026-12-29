"""
Request entity for UpdateClusterDiskEncrypRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_cce.models.configure_kms_encryption import ConfigureKMSEncryption


class UpdateClusterDiskEncrypRequest(AbstractModel):
    """
    Request entity for UpdateClusterDiskEncrypRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, configure_kms_encryption):
        """
        Initialize UpdateClusterDiskEncrypRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param configure_kms_encryption: configure_kms_encryption parameter
        :type configure_kms_encryption: ConfigureKMSEncryption (required)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.configure_kms_encryption = configure_kms_encryption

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
        if self.configure_kms_encryption is not None:
            result['configureKMSEncryption'] = self.configure_kms_encryption.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateClusterDiskEncrypRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('configureKMSEncryption') is not None:
            self.configure_kms_encryption = ConfigureKMSEncryption().from_dict(m.get('configureKMSEncryption'))
        return self
