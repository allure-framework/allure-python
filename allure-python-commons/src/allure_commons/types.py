from enum import Enum

ALLURE_UNIQUE_LABELS = ["severity", "thread", "host"]


class Severity(str, Enum):
    BLOCKER = "blocker"
    CRITICAL = "critical"
    NORMAL = "normal"
    MINOR = "minor"
    TRIVIAL = "trivial"


class LinkType:
    LINK = "link"
    ISSUE = "issue"
    TEST_CASE = "tms"


class LabelType(str):
    EPIC = "epic"
    FEATURE = "feature"
    STORY = "story"
    PARENT_SUITE = "parentSuite"
    SUITE = "suite"
    SUB_SUITE = "subSuite"
    SEVERITY = "severity"
    THREAD = "thread"
    HOST = "host"
    TAG = "tag"
    ID = "as_id"
    FRAMEWORK = "framework"
    LANGUAGE = "language"
    MANUAL = "ALLURE_MANUAL"


class AttachmentType(Enum):

    def __init__(self, mime_type, extension):
        self.mime_type = mime_type
        self.extension = extension

    TEXT = ("text/plain", "txt")
    CSV = ("text/csv", "csv")
    TSV = ("text/tab-separated-values", "tsv")
    URI_LIST = ("text/uri-list", "uri")

    HTML = ("text/html", "html")
    MARKDOWN = ("text/markdown", "md")
    XML = ("application/xml", "xml")
    JSON = ("application/json", "json")
    YAML = ("application/yaml", "yaml")
    PCAP = ("application/vnd.tcpdump.pcap", "pcap")
    ZIP = ("application/zip", "zip")
    PLAYWRIGHT_TRACE = ("application/vnd.allure.playwright-trace", "zip")

    PNG = ("image/png", "png")
    JPG = ("image/jpeg", "jpg")
    JPEG = ("image/jpeg", "jpeg")
    SVG = ("image/svg+xml", "svg")
    GIF = ("image/gif", "gif")
    BMP = ("image/bmp", "bmp")
    TIFF = ("image/tiff", "tiff")

    MP3 = ("audio/mpeg", "mp3")
    OGA = ("audio/ogg", "oga")

    MP4 = ("video/mp4", "mp4")
    OGV = ("video/ogg", "ogv")
    OGG = OGV  # Deprecated alias, use OGV instead
    WEBM = ("video/webm", "webm")

    PDF = ("application/pdf", "pdf")


class ParameterMode(Enum):
    HIDDEN = "hidden"
    MASKED = "masked"
    DEFAULT = None


class ErrorStatus(str, Enum):
    BROKEN = "broken"
    FAILED = "failed"
