from slug import slugify


def test_simple_words():
    assert slugify("hello world") == "hello-world"


def test_mixed_case():
    assert slugify("Hello World") == "hello-world"


def test_punctuation_and_spaces_at_the_edges():
    assert slugify("  Hello, World!  ") == "hello-world"
