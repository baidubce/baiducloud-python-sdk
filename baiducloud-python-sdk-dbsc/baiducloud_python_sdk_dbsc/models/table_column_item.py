"""
TableColumnItem information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class TableColumnItem(AbstractModel):
    """
    TableColumnItem
    """

    def __init__(
        self,
        schema_name=None,
        table_name=None,
        column_name=None,
        position=None,
        type=None,
        charset=None,
        collation=None,
        length=None,
        nullable=None,
        comment=None,
        default_value=None,
    ):
        """
        Initialize TableColumnItem instance.

        :param schema_name: 数据库名称
        :type schema_name: str (optional)

        :param table_name: 表名称
        :type table_name: str (optional)

        :param column_name: 字段名称
        :type column_name: str (optional)

        :param position: 字段序号
        :type position: int (optional)

        :param type: 字段类型
        :type type: str (optional)

        :param charset: 字符集
        :type charset: str (optional)

        :param collation: 字符集校对规则
        :type collation: str (optional)

        :param length: 字段长度
        :type length: int (optional)

        :param nullable: 是否可空
        :type nullable: str (optional)

        :param comment: 字段注释
        :type comment: str (optional)

        :param default_value: 默认值
        :type default_value: str (optional)
        """
        super().__init__()
        self.schema_name = schema_name
        self.table_name = table_name
        self.column_name = column_name
        self.position = position
        self.type = type
        self.charset = charset
        self.collation = collation
        self.length = length
        self.nullable = nullable
        self.comment = comment
        self.default_value = default_value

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
        if self.schema_name is not None:
            result['schemaName'] = self.schema_name
        if self.table_name is not None:
            result['tableName'] = self.table_name
        if self.column_name is not None:
            result['columnName'] = self.column_name
        if self.position is not None:
            result['position'] = self.position
        if self.type is not None:
            result['type'] = self.type
        if self.charset is not None:
            result['charset'] = self.charset
        if self.collation is not None:
            result['collation'] = self.collation
        if self.length is not None:
            result['length'] = self.length
        if self.nullable is not None:
            result['nullable'] = self.nullable
        if self.comment is not None:
            result['comment'] = self.comment
        if self.default_value is not None:
            result['defaultValue'] = self.default_value
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TableColumnItem

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('schemaName') is not None:
            self.schema_name = m.get('schemaName')
        if m.get('tableName') is not None:
            self.table_name = m.get('tableName')
        if m.get('columnName') is not None:
            self.column_name = m.get('columnName')
        if m.get('position') is not None:
            self.position = m.get('position')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('charset') is not None:
            self.charset = m.get('charset')
        if m.get('collation') is not None:
            self.collation = m.get('collation')
        if m.get('length') is not None:
            self.length = m.get('length')
        if m.get('nullable') is not None:
            self.nullable = m.get('nullable')
        if m.get('comment') is not None:
            self.comment = m.get('comment')
        if m.get('defaultValue') is not None:
            self.default_value = m.get('defaultValue')
        return self
