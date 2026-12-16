# Local references · 本地参考库

Keep your own collection outside the installed skill and outside version control. Place a UTF-8 `assets.json` at the top of your folder. Here is a complete text-only example.

```json
{
  "design_notes": [
    {
      "id": "N01",
      "name": "Margin · 页边",
      "tags": ["margin", "留白"],
      "observation": "A short line shares an edge with the caption.",
      "suggested_use": "Align the date to the short line.",
      "test": "Is the caption still readable on a phone?"
    }
  ]
}
```

Use `--root` to select the folder for a single query. Otherwise the script uses the folder named by the `FORMA_OBSCURA_LIBRARY` environment variable, falling back to the bundled catalog when the variable is unset. If an explicitly selected library is unavailable, the script reports an error. It never searches other folders for a substitute.

| Query | JSON array | 建议内容 |
| --- | --- | --- |
| -k lettering | lettering | 中文标题字与笔画练习 |
| `-k notes` | `design_notes` | 排版、构图 |
| `-k colors` | `colors` | 色阶与光线 |
| `-k fonts` | `fonts` | 字样、字面关系 |
| `-k motion` | `motion` | 时间、镜头、动效 |
| `-k brands` | `references` | 视觉系统 |

Only `id` and `name` are required per item. Use unique string IDs within a group. Optional `preview` paths use forward slashes and stay inside the library. Add `sha256` for checksum verification. A palette can include `"stops": [{"percent": 0, "hex": "#122143"}]`. See the [complete example](assets.json).

把自己的图库放在项目与安装目录之外。上面的示例只需一个文本文件。配图可增加 `"preview": "images/01.png"`。路径相对图库根目录，加入 `sha256` 可校验内容。请只打开可信的原图。

```sh
python -X utf8 scripts/pick.py --root "../my library" 留白
python -X utf8 scripts/pick.py --root "../my library" --check
python -X utf8 scripts/pick.py --root "../my library" --new --source "../inbox"
```

Search matches any term, prioritizing exact IDs and names, then the number of matching terms. Quote multiword phrases. `--check` verifies preview existence and available checksums. `--new` compares top-level images in the supplied inbox by content against the selected catalog. It only reports filenames.

普通查询优先匹配编号或完整名称，再按命中词数排序。用引号保留英文短语。`--check` 检查预览文件和已有校验值。`--new` 只比较指定收件目录顶层的图片，不会写入图库。
