"""
MajorVersion information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class MajorVersion(AbstractModel):
    """
    MajorVersion
    """

    def __init__(
        self, db_version=None, db_type=None, minor_version=None, rds_minor_version=None, feature_description=None
    ):
        """
        Initialize MajorVersion instance.

        :param db_version: 数据库版本
        :type db_version: str (optional)

        :param db_type: 数据库类型
        :type db_type: str (optional)

        :param minor_version: 数据库小版本
        :type minor_version: str (optional)

        :param rds_minor_version: 小版本名称
        :type rds_minor_version: str (optional)

        :param feature_description: 功能描述
        :type feature_description: str (optional)
        """
        super().__init__()
        self.db_version = db_version
        self.db_type = db_type
        self.minor_version = minor_version
        self.rds_minor_version = rds_minor_version
        self.feature_description = feature_description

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
        if self.db_version is not None:
            result['dbVersion'] = self.db_version
        if self.db_type is not None:
            result['dbType'] = self.db_type
        if self.minor_version is not None:
            result['minorVersion'] = self.minor_version
        if self.rds_minor_version is not None:
            result['rdsMinorVersion'] = self.rds_minor_version
        if self.feature_description is not None:
            result['featureDescription'] = self.feature_description
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: MajorVersion

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbVersion') is not None:
            self.db_version = m.get('dbVersion')
        if m.get('dbType') is not None:
            self.db_type = m.get('dbType')
        if m.get('minorVersion') is not None:
            self.minor_version = m.get('minorVersion')
        if m.get('rdsMinorVersion') is not None:
            self.rds_minor_version = m.get('rdsMinorVersion')
        if m.get('featureDescription') is not None:
            self.feature_description = m.get('featureDescription')
        return self
