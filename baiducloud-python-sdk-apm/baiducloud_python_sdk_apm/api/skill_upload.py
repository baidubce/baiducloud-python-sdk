"""Encode the flat multipart form used by the two Skill write operations."""
import os
from urllib3.filepost import encode_multipart_formdata


_MAX_BYTES = 10 * 1024 * 1024


def skill_upload(request, key):
    """Leave the input stream open. The encoded bytes can be replayed on retry."""
    value = getattr(request, key, None)
    if not value or not request.description or request.file is None:
        raise ValueError('%s, description and file are required' % key)
    source = request.file
    name = getattr(source, 'name', None)
    if isinstance(name, (str, bytes)) and name:
        name = os.fsdecode(name).replace('\\', '/').rsplit('/', 1)[-1]
    else:
        name = 'skill.zip'
    if not name.lower().endswith('.zip') or any(c in name for c in '\r\n\x00'):
        raise ValueError('Expected a ZIP filename')

    if isinstance(source, (bytes, bytearray)):
        data = source
    elif hasattr(source, 'read'):
        data = bytearray()
        while len(data) <= _MAX_BYTES:
            chunk = source.read(min(65536, _MAX_BYTES + 1 - len(data)))
            if not isinstance(chunk, (bytes, bytearray)):
                raise TypeError('Open the Skill ZIP in binary mode')
            if not chunk:
                break
            data.extend(chunk)
    else:
        raise TypeError('Expected ZIP bytes or a binary file object')
    if not data or len(data) > _MAX_BYTES:
        raise ValueError('Skill ZIP must be non-empty and at most 10 MiB')
    body, content_type = encode_multipart_formdata([
        (key, value),
        ('description', request.description),
        ('file', (name, bytes(data), 'application/zip')),
    ])
    return body, {b'Accept': b'*/*', b'Content-Type': content_type.encode('ascii')}
