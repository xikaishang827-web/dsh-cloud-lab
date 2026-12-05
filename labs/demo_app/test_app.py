from app import slugify


def test_basic():
    assert slugify("Hello World") == "hello-world"


def test_collapse():
    assert slugify("  a  b  ") == "a-b"


def test_chinese():
    assert slugify("中文 标题") == "中文-标题"
