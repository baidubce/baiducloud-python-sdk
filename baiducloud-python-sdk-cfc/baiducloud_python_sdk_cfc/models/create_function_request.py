# -*- coding: utf-8 -*-
"""
Request entity for CreateFunctionRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_cfc.models.code import Code
from baiducloud_python_sdk_cfc.models.environment import Environment
from baiducloud_python_sdk_cfc.models.vpc_config import VpcConfig


class CreateFunctionRequest(AbstractModel):
    """
    Request entity for CreateFunctionRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        code,
        function_name,
        handler,
        runtime,
        timeout,
        description=None,
        environment=None,
        memory_size=None,
        log_type=None,
        log_bos_dir=None,
        vpc_config=None,
        dead_letter_topic=None,
    ):
        """
        Initialize CreateFunctionRequest request entity.

        :param code: code parameter
        :type code: Code (required)

        :param description: 一个简短的说明 0-256字符
        :type description: str (optional)

        :param environment: environment parameter
        :type environment: Environment (optional)

        :param function_name: 您想要分配给您正在上传的函数的名称。注意，长度限制只适用于BRN。如果只指定函数名，则长度限制为64个字符。
        :type function_name: str (required)

        :param handler: handler parameter
        :type handler: str (required)

        :param memory_size: memory_size parameter
        :type memory_size: int (optional)

        :param runtime: runtime parameter
        :type runtime: str (required)

        :param timeout: 超时时间 1-300 最大300
        :type timeout: int (required)

        :param log_type: 日志类型 bos（对象存储） / none。
        :type log_type: str (optional)

        :param log_bos_dir: 日志存储的 Bucket 路径。
        :type log_bos_dir: str (optional)

        :param vpc_config: vpc_config parameter
        :type vpc_config: VpcConfig (optional)

        :param dead_letter_topic: 函数死信队列配置
        :type dead_letter_topic: str (optional)
        """
        super(CreateFunctionRequest, self).__init__()
        self.code = code
        self.description = description
        self.environment = environment
        self.function_name = function_name
        self.handler = handler
        self.memory_size = memory_size
        self.runtime = runtime
        self.timeout = timeout
        self.log_type = log_type
        self.log_bos_dir = log_bos_dir
        self.vpc_config = vpc_config
        self.dead_letter_topic = dead_letter_topic

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super(CreateFunctionRequest, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.code is not None:
            result['Code'] = self.code.to_dict()
        if self.description is not None:
            result['Description'] = self.description
        if self.environment is not None:
            result['Environment'] = self.environment.to_dict()
        if self.function_name is not None:
            result['FunctionName'] = self.function_name
        if self.handler is not None:
            result['Handler'] = self.handler
        if self.memory_size is not None:
            result['MemorySize'] = self.memory_size
        if self.runtime is not None:
            result['Runtime'] = self.runtime
        if self.timeout is not None:
            result['Timeout'] = self.timeout
        if self.log_type is not None:
            result['LogType'] = self.log_type
        if self.log_bos_dir is not None:
            result['LogBosDir'] = self.log_bos_dir
        if self.vpc_config is not None:
            result['VpcConfig'] = self.vpc_config.to_dict()
        if self.dead_letter_topic is not None:
            result['DeadLetterTopic'] = self.dead_letter_topic
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateFunctionRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Code') is not None:
            self.code = Code().from_dict(m.get('Code'))
        if m.get('Description') is not None:
            self.description = m.get('Description')
        if m.get('Environment') is not None:
            self.environment = Environment().from_dict(m.get('Environment'))
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('Handler') is not None:
            self.handler = m.get('Handler')
        if m.get('MemorySize') is not None:
            self.memory_size = m.get('MemorySize')
        if m.get('Runtime') is not None:
            self.runtime = m.get('Runtime')
        if m.get('Timeout') is not None:
            self.timeout = m.get('Timeout')
        if m.get('LogType') is not None:
            self.log_type = m.get('LogType')
        if m.get('LogBosDir') is not None:
            self.log_bos_dir = m.get('LogBosDir')
        if m.get('VpcConfig') is not None:
            self.vpc_config = VpcConfig().from_dict(m.get('VpcConfig'))
        if m.get('DeadLetterTopic') is not None:
            self.dead_letter_topic = m.get('DeadLetterTopic')
        return self
