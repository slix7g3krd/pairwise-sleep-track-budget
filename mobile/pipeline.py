"""对外接口：睡眠分期批处理管线（accuracy 口径）。

输入：{"values": [int, ...]}
输出：{"label": sum(values) % 10}
"""

_LABELS = 10


def prepare(items):
    # 无预计算状态；process 不依赖 prepare，保证 reset 隔离与确定性。
    return None


def process(batch, options=None):
    if not batch:
        return []
    labels = _LABELS
    return [{"label": sum(p["values"]) % labels} for p in batch]


def reset():
    return None
