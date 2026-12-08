import re


def split_text(text, separator):
    if not separator:
        return list(text)

    parts = re.split(f"({re.escape(separator)})", text)

    chunks = []

    for i in range(0, len(parts), 2):
        piece = parts[i]

        
        if i + 1 < len(parts):
            piece += parts[i + 1]

        if piece:
            chunks.append(piece)

    return chunks


def recursive_split(text, chunk_size, separators):
    if len(text) <= chunk_size:
        return [text]

    if not separators:
        return list(text)

    separator = separators[0]
    remaining_separators = separators[1:]

    splits = split_text(text, separator)

    good_splits = []

    for split in splits:
        if len(split) <= chunk_size:
            good_splits.append(split)
        else:
            good_splits.extend(
                recursive_split(
                    split,
                    chunk_size,
                    remaining_separators
                )
            )

    return good_splits


def merge_splits(splits, chunk_size, chunk_overlap):
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be >= 0 and < chunk_size")

    chunks = []
    current_chunk = ""

    for split in splits:

        if len(split) > chunk_size:
            raise ValueError("A split cannot be larger than chunk_size")

        if len(current_chunk) + len(split) <= chunk_size:
            current_chunk += split

        else:
            
            if current_chunk:
                chunks.append(current_chunk)

            
            available_space = chunk_size - len(split)
            overlap_length = min(chunk_overlap, available_space)

           
            overlap = (
                current_chunk[-overlap_length:]
                if overlap_length > 0
                else ""
            )

            
            current_chunk = overlap + split

    
    if current_chunk:
        chunks.append(current_chunk)

    return chunks


def create_chunks(text, chunk_size, chunk_overlap, separators):
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be >= 0 and < chunk_size")

    splits = recursive_split(
        text,
        chunk_size,
        separators
    )

    chunks =  merge_splits(
        splits,
        chunk_size,
        chunk_overlap
    )

    return chunks

if __name__ == "__main__":
    text = (
        "AWS Lambda is serverless."
    )

    chunks = create_chunks(
        text,
        chunk_size=50,
        chunk_overlap=10,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    for i, chunk in enumerate(chunks, start=1):
        print(f"Chunk {i}: {chunk!r}")
        print(f"Length: {len(chunk)}")
        print()


