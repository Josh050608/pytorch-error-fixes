import tempfile
from pathlib import Path
from transformers import RobertaTokenizer
import argparse
parser = argparse.ArgumentParser(description="本地 RoBERTa 分词器保存与重载检查")
parser.add_argument("tokenizer_dir", help="已有本地分词文件目录")
args = parser.parse_args()
tokenizer = RobertaTokenizer.from_pretrained(args.tokenizer_dir, local_files_only=True)
text = "Hello there"
before = tokenizer(text)
with tempfile.TemporaryDirectory() as folder:
    saved = Path(folder) / "tokenizer"
    tokenizer.save_pretrained(str(saved))
    restored = RobertaTokenizer.from_pretrained(str(saved), local_files_only=True)
    after = restored(text)
    assert before["input_ids"] == after["input_ids"]
    assert before["attention_mask"] == after["attention_mask"]
    assert tokenizer.special_tokens_map == restored.special_tokens_map
    print("saved files:", sorted(path.name for path in saved.iterdir()))
