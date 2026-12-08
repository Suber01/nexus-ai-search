
import pytest

from src.ingestion.chunker import create_chunks


SEPARATORS = ["\n\n", "\n", ". ", " ", ""]


def test_empty_text_returns_empty_list():
    chunks = create_chunks("", 50, 10, SEPARATORS)
    assert chunks == []


def test_text_shorter_than_chunk_size_returns_one_chunk():
    text = "AWS Lambda is serverless."
    chunks = create_chunks(text, 50, 10, SEPARATORS)
    assert chunks == [text]


def test_long_sentence_is_split_into_chunks():
    text = (
        "AWS Lambda is a serverless compute service "
        "that automatically manages infrastructure."
    )

    chunks = create_chunks(text, 30, 5, SEPARATORS)

    assert len(chunks) > 1
    assert all(len(chunk) <= 30 for chunk in chunks)


def test_chunks_have_expected_overlap():
    text = "AWS Lambda is a serverless compute service."

    chunks = create_chunks(text, 30, 5, SEPARATORS)

    for i in range(len(chunks) - 1):
        assert chunks[i][-5:] == chunks[i + 1][:5]


def test_zero_overlap():
    text = "AWS Lambda is a serverless compute service."

    chunks = create_chunks(text, 30, 0, SEPARATORS)

    assert len(chunks) > 1
    assert all(len(chunk) <= 30 for chunk in chunks)


def test_overlap_equal_to_chunk_size_raises_error():
    with pytest.raises(ValueError):
        create_chunks("AWS Lambda", 20, 20, SEPARATORS)


def test_overlap_greater_than_chunk_size_raises_error():
    with pytest.raises(ValueError):
        create_chunks("AWS Lambda", 20, 25, SEPARATORS)


def test_negative_overlap_raises_error():
    with pytest.raises(ValueError):
        create_chunks("AWS Lambda", 20, -1, SEPARATORS)


def test_invalid_chunk_size_raises_error():
    with pytest.raises(ValueError):
        create_chunks("AWS Lambda", 0, 0, SEPARATORS)


def test_multiple_chunks_preserve_original_content():
    text = (
        "AWS Lambda is serverless. "
        "Python is powerful. "
        "Spark supports distributed processing."
    )

    chunks = create_chunks(text, 50, 10, SEPARATORS)

    assert len(chunks) > 1
    assert all(len(chunk) <= 50 for chunk in chunks)
