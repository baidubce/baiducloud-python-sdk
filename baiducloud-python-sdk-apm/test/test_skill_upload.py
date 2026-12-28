import io
import unittest
from email.parser import BytesParser
from email.policy import default

from baiducloud_python_sdk_apm.api.skill_upload import skill_upload
from baiducloud_python_sdk_apm.models import (
    CreateSkillRequest, UpdateSkillRequest, DescribeEvaluationResultResponse,
)


class SkillUploadTest(unittest.TestCase):
    def test_multipart(self):
        data = b'PK\x03\x04\x00\xff'
        stream = io.BytesIO(data)
        stream.name = '/tmp/order.ZIP'
        for req, key, filename in (
            (CreateSkillRequest('order', '订单', stream), 'name', 'order.ZIP'),
            (UpdateSkillRequest('order', '订单', data), 'id', 'skill.zip'),
        ):
            raw, headers = skill_upload(req, key)
            msg = BytesParser(policy=default).parsebytes(b'Content-Type: ' + headers[b'Content-Type'] + b'\r\n\r\n' + raw)
            self.assertTrue(msg.is_multipart())
            parts = {p.get_param('name', header='content-disposition'): p for p in msg.iter_parts()}
            self.assertEqual(set(parts), {key, 'description', 'file'})
            self.assertEqual(parts[key].get_payload(decode=True), b'order')
            self.assertEqual(parts['description'].get_payload(decode=True).decode(), '订单')
            self.assertEqual(parts['file'].get_filename(), filename)
            self.assertEqual(parts['file'].get_payload(decode=True), data)
        self.assertFalse(stream.closed)

    def test_invalid_input(self):
        bad = io.BytesIO(b'data')
        bad.name = 'bad\r\nfile.zip'
        for source in (None, b'', b'x' * (10 * 1024 * 1024 + 1), io.StringIO('text'), bad):
            with self.assertRaises((TypeError, ValueError)):
                skill_upload(CreateSkillRequest('order', 'test', source), 'name')

    def test_evaluation_metadata(self):
        r = DescribeEvaluationResultResponse()
        r.set_metadata_from_headers({'x-bce-request-id': 'req-test'})
        payload = {'metadata': {'traceId': 'tr-test', 'dataTimestamp': 0}}
        r.from_dict(payload)
        self.assertEqual(r.metadata['x-bce-request-id'], 'req-test')
        self.assertEqual(r.evaluation_metadata.trace_id, 'tr-test')
        self.assertEqual(r.to_dict(), payload)
        r.from_dict({'metadata': None})
        self.assertNotIn('metadata', r.to_dict())
