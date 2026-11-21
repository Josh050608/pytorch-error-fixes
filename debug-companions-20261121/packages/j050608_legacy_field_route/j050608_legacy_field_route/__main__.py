import tempfile
from pathlib import Path
from torchtext.legacy import data
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "tiny.tsv"
    path.write_text("hello world\nhello\n", encoding="utf-8")
    text = data.Field(batch_first=True, eos_token="<eos>", tokenize=str.split)
    dataset = data.TabularDataset(path=str(path), format="tsv", fields=[("text", text)])
    text.build_vocab(dataset)
    iterator = data.BucketIterator(dataset, batch_size=2, sort=False, shuffle=False)
    batch = next(iter(iterator))
    assert batch.text.shape[0] == 2
    assert batch.text.shape[1] == 3
    assert text.vocab.stoi["<eos>"] in batch.text[0].tolist()
    print("vocab/batch:", text.vocab.itos, batch.text.shape)
