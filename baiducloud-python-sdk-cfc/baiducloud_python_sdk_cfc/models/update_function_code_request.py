# -*- coding: utf-8 -*-
"""
Request entity for UpdateFunctionCodeRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateFunctionCodeRequest(AbstractModel):
    """
    Request entity for UpdateFunctionCodeRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, function_name, zip_file=None, bos_bucket=None, bos_object=None, publish=None, dry_run=None):
        """
        Initialize UpdateFunctionCodeRequest request entity.

        :param function_name: function_name parameter
        :type function_name: str (required)

        :param zip_file: zip_file parameter
        :type zip_file: str (optional)

        :param bos_bucket: 如果选择从BOS更新代码，BosBucket名为Zip包所在的Bucket
        :type bos_bucket: str (optional)

        :param bos_object: 如果选择从BOS更新代码，BosObject名为Zip包的名字
        :type bos_object: str (optional)

        :param publish: 是否直接发布
        :type publish: bool (optional)

        :param dry_run: dry_run parameter
        :type dry_run: bool (optional)
        """
        super(UpdateFunctionCodeRequest, self).__init__()
        self.function_name = function_name
        self.zip_file = zip_file
        self.bos_bucket = bos_bucket
        self.bos_object = bos_object
        self.publish = publish
        self.dry_run = dry_run

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super(UpdateFunctionCodeRequest, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.zip_file is not None:
            result['ZipFile'] = self.zip_file
        if self.bos_bucket is not None:
            result['BosBucket'] = self.bos_bucket
        if self.bos_object is not None:
            result['BosObject'] = self.bos_object
        if self.publish is not None:
            result['Publish'] = self.publish
        if self.dry_run is not None:
            result['DryRun'] = self.dry_run
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateFunctionCodeRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('ZipFile') is not None:
            self.zip_file = m.get('ZipFile')
        if m.get('BosBucket') is not None:
            self.bos_bucket = m.get('BosBucket')
        if m.get('BosObject') is not None:
            self.bos_object = m.get('BosObject')
        if m.get('Publish') is not None:
            self.publish = m.get('Publish')
        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')
        return self
