# -*- coding: utf-8 -*-
"""
FunctionConfiguration information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cfc.models.environment import Environment


class FunctionConfiguration(AbstractModel):
    """
    FunctionConfiguration
    """

    def __init__(
        self,
        uid=None,
        description=None,
        function_brn=None,
        region=None,
        timeout=None,
        version_desc=None,
        updated_at=None,
        last_modified=None,
        code_sha256=None,
        code_size=None,
        function_arn=None,
        function_name=None,
        handler=None,
        version=None,
        runtime=None,
        memory_size=None,
        environment=None,
        commit_id=None,
        role=None,
        log_type=None,
        log_bos_dir=None,
        dead_letter_topic=None,
    ):
        """
        Initialize FunctionConfiguration instance.

        :param uid: 用户ID（由数字、字母、下划线组成），长度限制128字符。
        :type uid: str (optional)

        :param description: 一个简短的说明，0-256字符。
        :type description: str (optional)

        :param function_brn: 函数的唯一性资源标志符，1-170字符。
        :type function_brn: str (optional)

        :param region: 区域，现有 bj（北京）、 su（苏州）、 gz（广州）。
        :type region: str (optional)

        :param timeout: 超时时间 1-300，最大300。
        :type timeout: int (optional)

        :param version_desc: 版本描述，0-256字符。
        :type version_desc: str (optional)

        :param updated_at: updated_at attribute
        :type updated_at: str (optional)

        :param last_modified: 同UpdateAt，兼容AWS Lambda。
        :type last_modified: str (optional)

        :param code_sha256: 函数代码包的SHA256散列。
        :type code_sha256: str (optional)

        :param code_size: 函数包的大小，单位bytes。
        :type code_size: int (optional)

        :param function_arn: 同FunctionBrn，兼容AWS Lambda。
        :type function_arn: str (optional)

        :param function_name: 函数的名称，由数字、字母、-或\\_组成。长度限制为64个字符。
        :type function_name: str (optional)

        :param handler: handler attribute
        :type handler: str (optional)

        :param version: 版本。$LATEST表示最新，否则由数字组成。1-32字符。
        :type version: str (optional)

        :param runtime: 运行语言。nodejs6.11、nodejs8.5、python2、java8。
        :type runtime: str (optional)

        :param memory_size: memory_size attribute
        :type memory_size: int (optional)

        :param environment: environment attribute
        :type environment: Environment (optional)

        :param commit_id: 单次提交的唯一标志。
        :type commit_id: str (optional)

        :param role: 函数的执行者角色。
        :type role: str (optional)

        :param log_type: 日志类型 bos（对象存储） / none。
        :type log_type: str (optional)

        :param log_bos_dir: 日志存储的 Bucket 路径。
        :type log_bos_dir: str (optional)

        :param dead_letter_topic: 函数死信队列配置。
        :type dead_letter_topic: str (optional)
        """
        super(FunctionConfiguration, self).__init__()
        self.uid = uid
        self.description = description
        self.function_brn = function_brn
        self.region = region
        self.timeout = timeout
        self.version_desc = version_desc
        self.updated_at = updated_at
        self.last_modified = last_modified
        self.code_sha256 = code_sha256
        self.code_size = code_size
        self.function_arn = function_arn
        self.function_name = function_name
        self.handler = handler
        self.version = version
        self.runtime = runtime
        self.memory_size = memory_size
        self.environment = environment
        self.commit_id = commit_id
        self.role = role
        self.log_type = log_type
        self.log_bos_dir = log_bos_dir
        self.dead_letter_topic = dead_letter_topic

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super(FunctionConfiguration, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.uid is not None:
            result['Uid'] = self.uid
        if self.description is not None:
            result['Description'] = self.description
        if self.function_brn is not None:
            result['FunctionBrn'] = self.function_brn
        if self.region is not None:
            result['Region'] = self.region
        if self.timeout is not None:
            result['Timeout'] = self.timeout
        if self.version_desc is not None:
            result['VersionDesc'] = self.version_desc
        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at
        if self.last_modified is not None:
            result['LastModified'] = self.last_modified
        if self.code_sha256 is not None:
            result['CodeSha256'] = self.code_sha256
        if self.code_size is not None:
            result['CodeSize'] = self.code_size
        if self.function_arn is not None:
            result['FunctionArn'] = self.function_arn
        if self.function_name is not None:
            result['FunctionName'] = self.function_name
        if self.handler is not None:
            result['Handler'] = self.handler
        if self.version is not None:
            result['Version'] = self.version
        if self.runtime is not None:
            result['Runtime'] = self.runtime
        if self.memory_size is not None:
            result['MemorySize'] = self.memory_size
        if self.environment is not None:
            result['Environment'] = self.environment.to_dict()
        if self.commit_id is not None:
            result['CommitId'] = self.commit_id
        if self.role is not None:
            result['Role'] = self.role
        if self.log_type is not None:
            result['LogType'] = self.log_type
        if self.log_bos_dir is not None:
            result['LogBosDir'] = self.log_bos_dir
        if self.dead_letter_topic is not None:
            result['DeadLetterTopic'] = self.dead_letter_topic
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: FunctionConfiguration

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Uid') is not None:
            self.uid = m.get('Uid')
        if m.get('Description') is not None:
            self.description = m.get('Description')
        if m.get('FunctionBrn') is not None:
            self.function_brn = m.get('FunctionBrn')
        if m.get('Region') is not None:
            self.region = m.get('Region')
        if m.get('Timeout') is not None:
            self.timeout = m.get('Timeout')
        if m.get('VersionDesc') is not None:
            self.version_desc = m.get('VersionDesc')
        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')
        if m.get('LastModified') is not None:
            self.last_modified = m.get('LastModified')
        if m.get('CodeSha256') is not None:
            self.code_sha256 = m.get('CodeSha256')
        if m.get('CodeSize') is not None:
            self.code_size = m.get('CodeSize')
        if m.get('FunctionArn') is not None:
            self.function_arn = m.get('FunctionArn')
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('Handler') is not None:
            self.handler = m.get('Handler')
        if m.get('Version') is not None:
            self.version = m.get('Version')
        if m.get('Runtime') is not None:
            self.runtime = m.get('Runtime')
        if m.get('MemorySize') is not None:
            self.memory_size = m.get('MemorySize')
        if m.get('Environment') is not None:
            self.environment = Environment().from_dict(m.get('Environment'))
        if m.get('CommitId') is not None:
            self.commit_id = m.get('CommitId')
        if m.get('Role') is not None:
            self.role = m.get('Role')
        if m.get('LogType') is not None:
            self.log_type = m.get('LogType')
        if m.get('LogBosDir') is not None:
            self.log_bos_dir = m.get('LogBosDir')
        if m.get('DeadLetterTopic') is not None:
            self.dead_letter_topic = m.get('DeadLetterTopic')
        return self
