"""
DescribeKeyResponse information
"""

from baiducloud_python_sdk_core.bce_response import BceResponse

from baiducloud_python_sdk_kms.models.key_metadata import KeyMetadata


class DescribeKeyResponse(BceResponse):
    """
    DescribeKeyResponse
    """

    def __init__(self, key_metadata=None):
        """
        Initialize DescribeKeyResponse instance.

        :param key_metadata: key_metadata attribute
        :type key_metadata: KeyMetadata (optional)
        """
        super().__init__()
        self.key_metadata = key_metadata

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        Includes metadata from the parent BceResponse class.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.key_metadata is not None:
            result['keyMetadata'] = self.key_metadata.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeKeyResponse

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyMetadata') is not None:
            self.key_metadata = KeyMetadata().from_dict(m.get('keyMetadata'))
        return self
