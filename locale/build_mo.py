"""locale/**/django.po dosyalarını .mo'ya çevirir (GNU gettext gerektirmez).

Kullanım:  python locale/build_mo.py
"""

import ast
import pathlib
import struct


def parse_po(text):
    entries, cur, key = {}, {}, None
    for raw in text.splitlines() + [""]:
        line = raw.strip()
        if not line or line.startswith("#"):
            if "msgid" in cur:
                msgid = cur["msgid"]
                if "msgid_plural" in cur:
                    msgid += "\0" + cur["msgid_plural"]
                    msgstr = "\0".join(cur[k] for k in sorted(c for c in cur if c.startswith("msgstr[")))
                else:
                    msgstr = cur.get("msgstr", "")
                entries[msgid] = msgstr
            cur, key = {}, None
            continue
        if line.startswith('"'):
            cur[key] += ast.literal_eval(line)
            continue
        key, value = line.split(" ", 1)
        cur[key] = ast.literal_eval(value)
    return entries


def write_mo(entries, path):
    keys = sorted(entries)
    ids = [k.encode() for k in keys]
    strs = [entries[k].encode() for k in keys]
    n = len(keys)
    key_start = 7 * 4 + 16 * n
    offsets, blob_ids, blob_strs = [], b"", b""
    for i, s in zip(ids, strs):
        offsets.append((len(i), len(blob_ids), len(s), len(blob_strs)))
        blob_ids += i + b"\0"
        blob_strs += s + b"\0"
    str_start = key_start + len(blob_ids)
    table_ids = b"".join(struct.pack("<II", l, key_start + o) for l, o, _, _ in offsets)
    table_strs = b"".join(struct.pack("<II", l, str_start + o) for _, _, l, o in offsets)
    header = struct.pack("<7I", 0x950412DE, 0, n, 7 * 4, 7 * 4 + 8 * n, 0, 0)
    path.write_bytes(header + table_ids + table_strs + blob_ids + blob_strs)


if __name__ == "__main__":
    for po in pathlib.Path(__file__).parent.rglob("*.po"):
        entries = parse_po(po.read_text(encoding="utf-8"))
        write_mo(entries, po.with_suffix(".mo"))
        print(f"{po.with_suffix('.mo')}: {len(entries)} kayıt")
