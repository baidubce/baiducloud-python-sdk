"""
FunctionDesc information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.function_argument import FunctionArgument


class FunctionDesc(AbstractModel):
    """
    FunctionDesc
    """

    def __init__(
        self,
        func_name=None,
        func_use_desc=None,
        func_syntax_desc=None,
        return_type=None,
        func_type=None,
        is_variadic=None,
        max_argument_size=None,
        arguments=None,
        func_demo=None,
    ):
        """
        Initialize FunctionDesc instance.

        :param func_name: 函数名，例如 `e_regex`、`e_json`、`e_set`
        :type func_name: str (optional)

        :param func_use_desc: 函数用途说明
        :type func_use_desc: str (optional)

        :param func_syntax_desc: 函数语法说明，包含参数顺序和默认值
        :type func_syntax_desc: str (optional)

        :param return_type: 返回值类型说明，例如 `返回日志(LOG)`
        :type return_type: str (optional)

        :param func_type: 函数分类，例如 `字段值提取函数`
        :type func_type: str (optional)

        :param is_variadic: 是否为可变参数函数
        :type is_variadic: bool (optional)

        :param max_argument_size: 最大参数个数
        :type max_argument_size: int (optional)

        :param arguments: 参数列表
        :type arguments: List[FunctionArgument] (optional)

        :param func_demo: 函数示例，包含原始日志、加工规则和加工结果，文本较长
        :type func_demo: str (optional)
        """
        super().__init__()
        self.func_name = func_name
        self.func_use_desc = func_use_desc
        self.func_syntax_desc = func_syntax_desc
        self.return_type = return_type
        self.func_type = func_type
        self.is_variadic = is_variadic
        self.max_argument_size = max_argument_size
        self.arguments = arguments
        self.func_demo = func_demo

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
        if self.func_name is not None:
            result['funcName'] = self.func_name
        if self.func_use_desc is not None:
            result['funcUseDesc'] = self.func_use_desc
        if self.func_syntax_desc is not None:
            result['funcSyntaxDesc'] = self.func_syntax_desc
        if self.return_type is not None:
            result['returnType'] = self.return_type
        if self.func_type is not None:
            result['funcType'] = self.func_type
        if self.is_variadic is not None:
            result['isVariadic'] = self.is_variadic
        if self.max_argument_size is not None:
            result['maxArgumentSize'] = self.max_argument_size
        if self.arguments is not None:
            result['arguments'] = [i.to_dict() for i in self.arguments]
        if self.func_demo is not None:
            result['funcDemo'] = self.func_demo
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: FunctionDesc

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('funcName') is not None:
            self.func_name = m.get('funcName')
        if m.get('funcUseDesc') is not None:
            self.func_use_desc = m.get('funcUseDesc')
        if m.get('funcSyntaxDesc') is not None:
            self.func_syntax_desc = m.get('funcSyntaxDesc')
        if m.get('returnType') is not None:
            self.return_type = m.get('returnType')
        if m.get('funcType') is not None:
            self.func_type = m.get('funcType')
        if m.get('isVariadic') is not None:
            self.is_variadic = m.get('isVariadic')
        if m.get('maxArgumentSize') is not None:
            self.max_argument_size = m.get('maxArgumentSize')
        if m.get('arguments') is not None:
            self.arguments = [FunctionArgument().from_dict(i) for i in m.get('arguments')]
        if m.get('funcDemo') is not None:
            self.func_demo = m.get('funcDemo')
        return self
