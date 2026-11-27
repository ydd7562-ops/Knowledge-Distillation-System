# Mention Register · 2026-design-history-ch02-early-civilizations

> 在读入过程中出现、但**未进入 candidate-ledger** 的对象。
> 本表不是候选，不建卡。任何一条将来若要建卡，必须先回到 candidate-ledger 走一遍对象级四问。

## 一、reject —— 角色不可建卡（`apparatus`）

### 图版版权方

| 对象 | 位置 | 理由 |
|---|---|---|
| The Art Archive/Alamy | L19、L93、L194 | 图片版权方 |
| The Metropolitan Museum of Art | L42、L64、L68 | 馆藏与版权署名 |
| Universal Images Group/SuperStock | L85、L166 | 图片版权方 |
| INTERFOTO/Alamy | L134 | 图片版权方 |
| Robert Harding Picture Library Ltd/Alamy | L158 | 图片版权方 |
| China Images/Alamy | L212 | 图片版权方 |

### 参考文献中的书目作者与被引作者

| 对象 | 位置 | 理由 |
|---|---|---|
| 克莱夫·庞廷（Clive Ponting） | L240 | 书目作者，仅列为参考来源 |
| 玛丽琳·斯托克斯塔德（Marilyn Stokstad） | L240 | 书目作者 |
| 亨利·霍奇（Henry Hodges） | L240 | 书目作者 |
| 杭间 / 郭秋惠 | L240 | 书目作者 |
| 爱德华·卢西-史密斯（Edward Lucie-Smith） | L240 | 书目作者 |
| 斯坦利·艾尔彭（Stanley Alpern） | L240 | 被引论文作者 |
| 玛丽·路易斯·斯蒂格-索伦森（Marie Louise Stig-Sørensen） | L240、L276 | 被引网络文章作者 |
| Barbieri-Low | L272 | 被引网络文章作者 |
| Beale, Thomas Wight | L266 | 被引论文作者 |
| Honour, Hugh / Fleming, John | L248 | 书目作者 |
| Oliver, Robert / Fage, J. D. | L254 | 书目作者 |

**特别说明**：这些书目条目**完整到可以充当 `citation` 全字段样例**（作者、书名、出版社、年份、卷期、`(accessed …)`），但材料对它们没有任何超出书目的独立陈述。**建 `publication` 卡就是凑数造卡，一律 reject。** 它们的价值在于验证 `citation` 字段格式，已在 `summary.md` 记录。

**例外**：莎拉·艾兰（Sarah Allan）**未被 reject** ——材料对她的观点有实质陈述（夏朝存在性争议、二里头青铜器用途），已进入 candidate-ledger 的 c017。

## 二、pending —— 有断言但本轮不建卡

| 对象 | 位置 | 角色 | 理由 |
|---|---|---|---|
| 图坦卡蒙 | L121 | actor | 已在 c018，人物本身可建卡，本轮从简 |
| 王后赫特弗瑞丝 | L119 | actor | 已在 c019 |
| 吕底亚国王克利萨斯 | L58 | actor | 已在 c020 |
| 弥诺斯王（King Minos） | L138 | actor | 仅用于说明克里特文明得名，无独立陈述 |
| 阿希雷姆（Ahiram） | L97 | actor | 仅作为石棺主人出现 |
| 基奥普斯（Cheops） | L119 | actor | 以「法老胡夫」的译者注形式出现，材料无独立陈述 |

## 三、说明

- 第一类一律 `reject`：角色为 `apparatus`，按手册 §4.4 属不可建卡角色。
- 第二类 `pending`：有断言但本轮优先处理 35 条 designed 债务，人物留待下一轮。
- 未登记的对象：无。材料中其余专名（苏美尔、乌鲁克、奥贝德、哈拉帕等）已在 candidate-ledger 或对应卡中处理。

## 四、第 4 步收官轮追加 reject

| 对象 | 位置 | 角色 | 理由 |
|---|---|---|---|
| 儒家、道家、法家 | L204 | `subject_matter`（思想主张） | ADAPTATION §一 已裁定「思想整体属 claim 层」：材料对三家各只有一句主张，属断言而非可指认对象；建 KU 会让卡片同时承载对象与主张。应由 `claim-registry.yml` 承载，本轮未写入 claim |
