"""
Request entity for VersionUpgradeMigrationEvaluationApiResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class VersionUpgradeMigrationEvaluationApiResponse(BceResponse):
    """
    VersionUpgradeMigrationEvaluationApiResponse
    """

    def __init__(self, rds_pass=None, err_msg=None):
        """
        Initialize VersionUpgradeMigrationEvaluationApiResponse response.

        :param rds_pass: 迁移评估是否通过
        :type rds_pass: bool (optional)

        :param err_msg: 错误信息
        :type err_msg: str (optional)
        """
        super().__init__()
        self.rds_pass = rds_pass
        self.err_msg = err_msg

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
        if self.rds_pass is not None:
            result['pass'] = self.rds_pass
        if self.err_msg is not None:
            result['errMsg'] = self.err_msg
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: VersionUpgradeMigrationEvaluationApiResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('pass') is not None:
            self.rds_pass = m.get('pass')
        if m.get('errMsg') is not None:
            self.err_msg = m.get('errMsg')
        return self
