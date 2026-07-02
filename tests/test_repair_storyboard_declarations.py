from __future__ import annotations

import sys
import unittest
from pathlib import Path


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

from repair_storyboard_declarations import repair_text  # noqa: E402
from validate_storyboard import audit  # noqa: E402


class RepairDeclarationsTests(unittest.TestCase):
    def test_repairs_counts_budget_formula_and_inheritance(self) -> None:
        source = """## 单元预算

| 镜号 | 准确台词 | 字数 | 语音 | 反应/动作 | 最低所需 | 单元时长 | 结果 |
|---|---|---:|---:|---:|---:|---:|---|
| 镜1 | 新人多学点，别太计较署名。 | 12 | 3s | 1.25s | 4.25s | 5s | PASS |
| 镜2 | 无 | 0 | 0s | 4s | 4s | 5s | PASS |

### 镜1 | 5秒 | 对白 | DIALOGUE

**【对应剧本/权力变化】**
测试。

**【继承起始状态】**
继承：开场，无上镜
开场动作：无。

**【准确对白与听者反应】**
主管：“新人多学点，别太计较署名。”
△文件封面写着“署名：主管”。

**【时长校验】**
12字/4=3s + 1.25s反应 = 4.25s <= 5s PASS

**【连续机位动作】**
固定双人中景。

**【结束状态/交接】**
结束状态：主管站在左侧，右手握着文件。
交接锚点：新人抬眼。

**【首帧/尾帧参考】**
测试。

**【Seedance执行提示词】**
固定双人中景。

**【负面约束】**
不要字幕。

### 镜2 | 5秒 | 反应 | REACTION

**【对应剧本/权力变化】**
测试。

**【继承起始状态】**
继承：主管仍站在左侧，右手握着文件。
开场动作：新人抬眼。

**【准确对白与听者反应】**
无。

**【时长校验】**
0字/4=0s + 4s动作 = 4s <= 5s PASS

**【连续机位动作】**
固定双人中景。

**【结束状态/交接】**
结束状态：新人抬眼看主管。
交接锚点：无。

**【首帧/尾帧参考】**
测试。

**【Seedance执行提示词】**
固定双人中景。

**【负面约束】**
不要字幕。
"""
        repaired = repair_text(source)
        self.assertIn("| 镜1 | 新人多学点，别太计较署名。 | 11 | 2.75s |", repaired)
        self.assertIn("11字/4=2.75s + 1.25s反应 = 4s <= 5s PASS", repaired)
        self.assertIn("继承：主管站在左侧，右手握着文件。", repaired)
        self.assertTrue(audit(repaired)["summary"]["passed"], audit(repaired)["issues"])

    def test_repairs_dialogue_count_when_action_follows_quote_on_same_line(self) -> None:
        source = """## 单元预算

| 镜号 | 准确台词 | 字数 | 语音 | 反应/动作 | 最低所需 | 单元时长 | 结果 |
|---|---|---:|---:|---:|---:|---:|---|
| 镜1 | 新人多学点，别太计较署名。 | 0 | 0s | 1.25s | 1.25s | 5s | PASS |

### 镜1 | 5秒 | 对白 | DIALOGUE

**【对应剧本/权力变化】**
测试。

**【继承起始状态】**
继承：开场，无上镜
开场动作：无。

**【准确对白与听者反应】**
主管：“新人多学点，别太计较署名。”△文件封面写着“署名：主管”。

**【时长校验】**
0字/4=0s + 1.25s反应 = 1.25s <= 5s PASS

**【连续机位动作】**
固定双人中景。

**【结束状态/交接】**
结束状态：主管站在左侧，右手握着文件。
交接锚点：新人抬眼。

**【首帧/尾帧参考】**
测试。

**【Seedance执行提示词】**
固定双人中景。

**【负面约束】**
不要字幕。
"""
        repaired = repair_text(source)
        self.assertIn("| 镜1 | 新人多学点，别太计较署名。 | 11 | 2.75s |", repaired)
        self.assertIn("11字/4=2.75s + 1.25s反应 = 4s <= 5s PASS", repaired)
        self.assertTrue(audit(repaired)["summary"]["passed"], audit(repaired)["issues"])


if __name__ == "__main__":
    unittest.main()
