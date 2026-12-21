import pytest

from allure_commons.types import AttachmentType


@pytest.mark.parametrize(
    "attachment_type,mime_type,extension",
    [
        (AttachmentType.JPG, "image/jpeg", "jpg"),
        (AttachmentType.JPEG, "image/jpeg", "jpeg"),
        (AttachmentType.MP3, "audio/mpeg", "mp3"),
        (AttachmentType.OGA, "audio/ogg", "oga"),
        (AttachmentType.OGV, "video/ogg", "ogv"),
    ],
)
def test_attachment_type_mime_types(attachment_type, mime_type, extension):
    assert attachment_type.mime_type == mime_type
    assert attachment_type.extension == extension
