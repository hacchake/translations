# 音読モデル

## chibi-tts-torano-int4.gguf

ホームページ本文ページの音読（chibi-runtime）で声 `torano` を選んだときに読み込むモデルです。

- 元モデル: [tlano/chibi-tts-torano](https://huggingface.co/tlano/chibi-tts-torano)（単独話者 `torano`、実在の人物の録音は不使用）
- 元リビジョン: `1e79e7cfd78126bb22f2d6375e65f4ef5cbd86d0`
- ライセンス: Apache License 2.0（`simulacra-inc/chibi-tts` に準拠。本文は同フォルダの `LICENSE-chibi-tts-torano.txt`）
- 変換: 元リポジトリにはブラウザ用 GGUF が無いため、`simulacra-inc/chibi-runtime` の `reference/tts/convert.py` で `model.safetensors` を int4（q4）GGUF に変換したもの。重み自体の改変は量子化のみ
- SHA-256: `5f86f2dc53b9ebe163b2ae590744608e18d3f6c9314e8fb6df25cd95285cc81b`
- 読み込み時にページ側でも SHA-256 を照合します

`yamato` / `mio` は従来どおり chibi-runtime が公式モデル（simulacra-inc/chibi-tts、Apache-2.0）を Hugging Face から取得します。
