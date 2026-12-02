"""
ProcessConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.rename_pair import RenamePair

from baiducloud_python_sdk_bls.models.field_regex_rule import FieldRegexRule

from baiducloud_python_sdk_bls.models.field_regex_rule import FieldRegexRule


class ProcessConfig(AbstractModel):
    """
    ProcessConfig
    """

    def __init__(
        self,
        sample_log=None,
        regex=None,
        separator=None,
        quote=None,
        kv_key_index=None,
        kv_value_index=None,
        renames=None,
        collect=None,
        drop=None,
        bls_field=None,
        mode=None,
        match=None,
        replacement=None,
        result=None,
        key=None,
        iv=None,
        pad_style=None,
        input_format=None,
        output_format=None,
        custom_separator=None,
        keys=None,
        data_type=None,
        discard_on_failure=None,
        keep_original=None,
    ):
        """
        Initialize ProcessConfig instance.

        :param sample_log: 解析日志样例，主要用于console解析预览
        :type sample_log: str (optional)

        :param regex: 处理类型是regex时必填；处理类型是kv时也必填
        :type regex: str (optional)

        :param separator: separator attribute
        :type separator: str (optional)

        :param quote: 分隔符场景可指定引用符
        :type quote: str (optional)

        :param kv_key_index: kv解析时必填，用于指定key分组位置（从1开始）
        :type kv_key_index: int (optional)

        :param kv_value_index: kv解析时必填，用于指定value分组位置（从1开始）
        :type kv_value_index: int (optional)

        :param renames: 字段重命名规则。`processType` 为 `rename` 时使用
        :type renames: List[RenamePair] (optional)

        :param collect: 保留规则。`processType` 为 `fieldRegexFilter` 时使用
        :type collect: List[FieldRegexRule] (optional)

        :param drop: 丢弃规则。`processType` 为 `fieldRegexFilter` 时使用
        :type drop: List[FieldRegexRule] (optional)

        :param bls_field: 待处理字段。`stringReplace`、`aesEncrypt`、`aesDecrypt` 时使用
        :type bls_field: str (optional)

        :param mode: 字符串替换或 AES 模式
        :type mode: str (optional)

        :param match: `stringReplace` 的匹配内容
        :type match: str (optional)

        :param replacement: `stringReplace` 的替换内容
        :type replacement: str (optional)

        :param result: `stringReplace` 的结果字段，不传则覆盖原字段
        :type result: str (optional)

        :param key: AES 密钥
        :type key: str (optional)

        :param iv: AES 初始向量
        :type iv: str (optional)

        :param pad_style: AES 填充方式
        :type pad_style: str (optional)

        :param input_format: AES 输入编码
        :type input_format: str (optional)

        :param output_format: AES 输出编码
        :type output_format: str (optional)

        :param custom_separator: 当separator为custom时必填
        :type custom_separator: str (optional)

        :param keys: 解析结果的列名
        :type keys: str (optional)

        :param data_type: data_type attribute
        :type data_type: str (optional)

        :param discard_on_failure: 日志解析失败是否丢弃，true:丢弃 false:返回原值
        :type discard_on_failure: bool (optional)

        :param keep_original: keep_original attribute
        :type keep_original: bool (optional)
        """
        super().__init__()
        self.sample_log = sample_log
        self.regex = regex
        self.separator = separator
        self.quote = quote
        self.kv_key_index = kv_key_index
        self.kv_value_index = kv_value_index
        self.renames = renames
        self.collect = collect
        self.drop = drop
        self.bls_field = bls_field
        self.mode = mode
        self.match = match
        self.replacement = replacement
        self.result = result
        self.key = key
        self.iv = iv
        self.pad_style = pad_style
        self.input_format = input_format
        self.output_format = output_format
        self.custom_separator = custom_separator
        self.keys = keys
        self.data_type = data_type
        self.discard_on_failure = discard_on_failure
        self.keep_original = keep_original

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
        if self.sample_log is not None:
            result['sampleLog'] = self.sample_log
        if self.regex is not None:
            result['regex'] = self.regex
        if self.separator is not None:
            result['separator'] = self.separator
        if self.quote is not None:
            result['quote'] = self.quote
        if self.kv_key_index is not None:
            result['kvKeyIndex'] = self.kv_key_index
        if self.kv_value_index is not None:
            result['kvValueIndex'] = self.kv_value_index
        if self.renames is not None:
            result['renames'] = [i.to_dict() for i in self.renames]
        if self.collect is not None:
            result['collect'] = [i.to_dict() for i in self.collect]
        if self.drop is not None:
            result['drop'] = [i.to_dict() for i in self.drop]
        if self.bls_field is not None:
            result['field'] = self.bls_field
        if self.mode is not None:
            result['mode'] = self.mode
        if self.match is not None:
            result['match'] = self.match
        if self.replacement is not None:
            result['replacement'] = self.replacement
        if self.result is not None:
            result['result'] = self.result
        if self.key is not None:
            result['key'] = self.key
        if self.iv is not None:
            result['iv'] = self.iv
        if self.pad_style is not None:
            result['padStyle'] = self.pad_style
        if self.input_format is not None:
            result['inputFormat'] = self.input_format
        if self.output_format is not None:
            result['outputFormat'] = self.output_format
        if self.custom_separator is not None:
            result['customSeparator'] = self.custom_separator
        if self.keys is not None:
            result['keys'] = self.keys
        if self.data_type is not None:
            result['dataType'] = self.data_type
        if self.discard_on_failure is not None:
            result['discardOnFailure'] = self.discard_on_failure
        if self.keep_original is not None:
            result['keepOriginal'] = self.keep_original
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ProcessConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sampleLog') is not None:
            self.sample_log = m.get('sampleLog')
        if m.get('regex') is not None:
            self.regex = m.get('regex')
        if m.get('separator') is not None:
            self.separator = m.get('separator')
        if m.get('quote') is not None:
            self.quote = m.get('quote')
        if m.get('kvKeyIndex') is not None:
            self.kv_key_index = m.get('kvKeyIndex')
        if m.get('kvValueIndex') is not None:
            self.kv_value_index = m.get('kvValueIndex')
        if m.get('renames') is not None:
            self.renames = [RenamePair().from_dict(i) for i in m.get('renames')]
        if m.get('collect') is not None:
            self.collect = [FieldRegexRule().from_dict(i) for i in m.get('collect')]
        if m.get('drop') is not None:
            self.drop = [FieldRegexRule().from_dict(i) for i in m.get('drop')]
        if m.get('field') is not None:
            self.bls_field = m.get('field')
        if m.get('mode') is not None:
            self.mode = m.get('mode')
        if m.get('match') is not None:
            self.match = m.get('match')
        if m.get('replacement') is not None:
            self.replacement = m.get('replacement')
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('key') is not None:
            self.key = m.get('key')
        if m.get('iv') is not None:
            self.iv = m.get('iv')
        if m.get('padStyle') is not None:
            self.pad_style = m.get('padStyle')
        if m.get('inputFormat') is not None:
            self.input_format = m.get('inputFormat')
        if m.get('outputFormat') is not None:
            self.output_format = m.get('outputFormat')
        if m.get('customSeparator') is not None:
            self.custom_separator = m.get('customSeparator')
        if m.get('keys') is not None:
            self.keys = m.get('keys')
        if m.get('dataType') is not None:
            self.data_type = m.get('dataType')
        if m.get('discardOnFailure') is not None:
            self.discard_on_failure = m.get('discardOnFailure')
        if m.get('keepOriginal') is not None:
            self.keep_original = m.get('keepOriginal')
        return self
