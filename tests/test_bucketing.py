from src.files.file import File
from src.files.strategy import SequentialBucketingStrategy

MAX = SequentialBucketingStrategy.MAX_SIZE


def test_bucket_size_limit():
    files = [
        File("a", 6_000_000),
        File("b", 5_000_000),
        File("c", 4_000_000),
    ]

    strategy = SequentialBucketingStrategy()
    buckets = strategy.create_buckets(files)

    for bucket in buckets:
        assert bucket.size <= MAX


def test_oversized_file_gets_own_bucket():
    files = [
        File("small", 1_000_000),
        File("giant", MAX + 1),
        File("small2", 1_000_000),
    ]

    strategy = SequentialBucketingStrategy()
    buckets = strategy.create_buckets(files)

    sizes = [b.size for b in buckets]
    assert MAX + 1 in sizes, "oversized file must appear in its own bucket"

    for bucket in buckets:
        if len(bucket.files) > 1:
            assert bucket.size <= MAX


def test_empty_input():
    strategy = SequentialBucketingStrategy()
    assert strategy.create_buckets([]) == []
