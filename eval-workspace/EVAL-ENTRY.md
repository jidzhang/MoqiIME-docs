# 评测固定入口（唯一权威，2026-11-21）

> **以后不要再考古。** 所有评测只用这里的命令，路径不要手拼。
> 工作目录固定：`Z:\dev\IME\MoqiIME\eval-workspace`

## 〇、suite-product（2026-11-21 定稿主入口，七维 ≤15 分钟，测的就是发货代码）

```bash
cd Z:/dev/IME/MoqiIME/MoqiIME-docs/eval-workspace
bash suite-product.sh          # tag 自动按时间；结果落 suite-product-<tag>.*.log
```

覆盖六轴：d1 两词全拼 / d2 三词链 / d3 混拼 / d4 单字母延续 / d5 整句全拼
（maxLen10）/ d6 整句简拼 / jp2 两词简拼，外加**出字速度**三组延迟
（逐键 avg/p50/p95、末键→候选 p95、空格→上屏 p95）。≤12 字口径（d5=1888 句）。

原理：直连 MoqiDaemon 管道（`MOQI_SERVE_PIPE`/`MOQI_SERVE_MUTEX`/
`MOQI_USER_DATA_DIR` 三测试钩子完全隔离，不碰真用户词典），逐键走真实 TSF
键序，测的是发货 C++ 链（LocalRerank + 产品 rime.dll 07862c + zh-moqi gram，
配置由引擎自动生成）。

**主路径零 Go**：本节全部命令 = Python（标准库）+ 已装产品 + 数据文件，
没有任何 go build / go run 步骤，也不需要 Go 工具链。会碰 Go 编译的只有
两处非测评场景：suite-v2 三臂归因时引擎代码变更后的 eval-sentences.exe
重编、出安装包时的 rime-prebuild。

**产品锚（2026-11-23 重锚，标准档 gram zh-moqi 9MB，混拼救援装机态）**：

> **口径变更（2026-11-23）**：d1/d2/d3/jp2 改**静态排序口径**（`--static`：
> 打完读候选第 1，ESC 复位不提交不学习，消除学习污染、分数确定性）；
> d4/d5/d6 保持提交口径。suite-product.sh 已固化此分工。
> 旧提交口径锚（94.20/80.61/67.75/38.90，2026-11-22 v2.1.1 装机）留档于 git 史。

| 维度 | top-1 | top-3 | 耗时 | 口径 |
|---|---|---|---|---|
| d1 两词全拼 | 94.10% (1882/2000) | 99.35% (1987/2000) | 17s | 静态 |
| d2 三词链 | 81.66% (1630/1996) | 86.67% (1730/1996) | 31s | 静态 |
| d3 混拼 | 69.65% (1393/2000) | 84.70% (1694/2000) | 14s | 静态 |
| d4 延续 | 51.99 / 71.88 (hit@1/@3, n=1860) | — | 21s | 提交 |
| d5 整句全拼 | 66.90% (1263/1888) | — | 354s | 提交 |
| d6 整句简拼 | 3.60% (68/1888) | — | 207s | 提交 |
| jp2 两词简拼 | 43.50% (870/2000) | 59.30% (1186/2000) | 9s | 静态 |

静态口径确定性已两次实证：1123-0838 与 1123-0846 两轮 top-1 逐位一致
（1882/1630/1393/870）。top-3 打印曾有 rank-1 双计 bug（193.45% 这类 >100%
即此），2026-11-23 修复并重跑，上表 top-3 为真值。

装机态＝**混拼救援补丁（librime 346d8655）+ 碎片词清理（rime-frost 3868f99：
希尔/西恩/尤希尔/尼西亚）**。d5 66.90 与救援前锚 67.74 差 **−0.84 = 救援补丁
的真实整句代价**（1122-v3 与 1123-0838 两轮逐位相同 1263/1888，gram 臂已核
标准档，稳定复现）；换来 d3 +1.90、d2 +1.05、jp2 +4.60（含静态口径切换效应）
与 8 个真实混拼键修复。比分数先核 gram 臂与口径旗标。

## 〇·一·二、2026-12-05 周末重校准锚（上游同步后，本机现态）

**本机 gram 臂不固定（用户 12-05 明确）：lite 与标准档换着装，wanxiang
几乎不装**。**2026-12-05 12:54 起本机=标准档**：上游同步后从当前代码重打
setup-2.1.10 静默安装，gram 臂=zh-moqi 9.0MB（套件 "gram arm:" 行已核）。
**成绩以标准档为基准（用户拍板）**。

**12-05 标准档锚（std-1205 轮，librime a0acd7ba + frost cc699d5 词典-only）**：

| 维度 | top-1 | top-3 | 口径 |
|---|---|---|---|
| d1 两词全拼 | 94.10% (1882/2000) | 99.35% | 静态 |
| d2 三词链 | 82.36% (1644/1996) | 86.12% | 静态 |
| d3 混拼 | 69.60% (1392/2000) | 84.70% | 静态 |
| d4 延续 | 51.99 / 71.88 (hit@1/@3, n=1860) | — | 提交 |
| d5 整句全拼 | 67.00% (1265/1888) | — | 提交 |
| d6 整句简拼 | 3.60% (68/1888) | — | 提交 |
| jp2 两词简拼 | 43.50% (870/2000) | 59.30% | 静态 |

对比 11-23 标准档锚：d1/d4/d6/jp2 逐位相同（d4 n=1860 同锚，可达数随 gram
臂变化：同词典 lite 臂 1854/标准 1860，勿当词典效应）；d2 +0.70（1644 vs
1630，上游新词给三词链的净正收益）、d5 +0.10（1265 vs 1263）、d3 −0.05
（1 句）——同步后在标准档上**净账为正**。对比同日 lite 臂（final-1205 轮）：
d5 67.00 vs 66.15（标准 gram 在整句上 +0.85，符合 lite 独立锚的规律）。
速度：逐键 avg 1.08~1.54ms、p95 1.38~2.39ms，d5 全程 90.9s，全噪声带。

**上游同步内容（2026-12-05）**：librime 合 upstream 26 提交（a0acd7ba，
1.18.0、perf(poet)、perf(dict) 部署内存、MARISA 8 字节对齐、CMake 3.25/Boost
1.83；本地 boost 1.92 满足；logging.cc 取 ours 保滚动+7 天清理）；rime-frost
合 upstream 118 提交**只收词典内容**（4fce41f，热词/补录 +1821 词），行为层
（schema/lua/melt_eng 重构/radical_pinyin 拆分/default.yaml）**全部留在
HEAD 不收**——配对实测行为层收进来 d3 −1.80 / jp2 −5.30（简拼空间被上游
lua/重构位移），纯词典内容干净。

**12-05 新锚（lite 臂，librime a0acd7ba + frost 4fce41f，final-1205 轮）**：

| 维度 | top-1 | top-3 | 口径 |
|---|---|---|---|
| d1 两词全拼 | 94.10% (1882/2000) | 99.35% | 静态 |
| d2 三词链 | 82.36% (1644/1996) | 86.02% | 静态 |
| d3 混拼 | 69.60% (1392/2000) | 84.70% | 静态 |
| d4 延续 | 52.37 / 71.95 (hit@1/@3, n=1854) | — | 提交 |
| d5 整句全拼 | 66.15% (1249/1888) | — | 提交 |
| d6 整句简拼 | 3.55% (67/1888) | — | 提交 |
| jp2 两词简拼 | 43.50% (870/2000) | 59.30% | 静态 |

对比 12-05 基线（同步前发货字节）：d1/d4/d6/jp2 逐位相同；d2 −0.10 /
d3 −0.05 / d5 −0.11（共 5 句被新热词翻转），全部 ≤0.3 守卫线。延迟逐键
avg 1.09~1.66ms，d5 全程 87~98s 噪声带。混输点验：英文语境五词全英文
top-1（en_keep 完好，melt_eng 在合并 dll 下正常加载）。

同步流程实录（4 轮配对）：dll 轮（基线→合并 dll，七维逐位相同）→ 数据轮
（全量 frost，d3 −5.55/jp2 −5.30 超线立案）→ A/B 归因（A=schema 还原仍坏
−3.75/−5.25，B=词典-only 全恢复）→ final 轮（新锚）。运行时数据目录在
`moqi-ime/input_methods/rime/data`，装前备份同目录 `data-backup-1205`；
prebuild 需 rime.dll 在 data 上级目录（pkg/input_methods/rime/ 布局）。

**lite 档独立锚（zh-moqi-lite 1.1MB，2026-11-22 实测同代码，罚分 −4）**：

| 维度 | lite | 标准 | 差 |
|---|---|---|---|
| d5 整句全拼 | 66.26% (1251/1888) | 67.74% | −1.48 |
| d2 三词链 | 80.31% (1603/1996) | 80.61% | −0.30 |
| d6 整句简拼 | 3.50% (66/1888) | 3.60% | −0.10 |
| d1 两词全拼 | 94.40% (1888/2000) | 94.20% | +0.20 |
| d3 混拼 | 68.05% (1361/2000) | 67.75% | +0.30 |
| d4 延续 hit@1/@3 | 52.42 / 71.94 (n=1860) | 52.04 / 71.86 | +0.38 / +0.08 |
| jp2 两词简拼 | 39.40% (788/2000) | 38.90% | +0.50 |

⚠️ **勘正（2026-11-22）**：此前本表把 d5 的 67.74→66.26 记成"搭配层 v3 合入的
整句代价 −1.48"，**归因错误**。真相是 gram 档位差：11-21 20:29 那轮 scratch 是
`grammar/language: zh-moqi-lite`、11-21 12:40 那轮是 `zh-moqi`——两次比的是不同
gram，不是不同代码。搭配层 v3 在标准档七维上零影响（fails 逐位相同）。当时被
读成"v3 收益"的 d1/d3/d4/jp2 四维小涨（+0.20~+0.50），实为 lite 小模型在短句/
简拼上的偏好；长句 d5/d2 它仍吃亏。**比两个分数前先 `grep grammar/language
<scratch>/rime_frost.custom.yaml` 核 gram 臂**，这条坑 11-21 已记过一次（裸目录
自动生成万象臂），这是第二次。

**教训（v1 并行版实证）**：多个 daemon 同时冷启动部署会在 onActivate 互踩致死
（打字阶段并发无碍）；suite-product 已改全串行，勿再改回并行部署。
daemon 意外退出会当场报错终止（不静默续跑）；跑批期间勿重装/换 DLL。

### 〇·一·三、ex 精确读音维度 + 12-06 锚（精确读音加成 / mixedPair 门槛 600）

**背景**：用户报 ganji 首选干净、gengx 首选更小。七维都是"打完想打的词"，没有一维
测"打完一串完整音节、读音更长的补全词来抢位"，一直是盲区——2026-12-06 起新增第八维。

**ex（精确读音）**：键集由装机词典源生成（`python eval-exact.py --build` →
`exact.keys.tsv`，1500 键固定种子）：两字词读音 `s1 s2`，词典里存在读音 `s1 s2x`
（s2 是 s2x 的字母前缀）且词频更高的条目——即补全词在词频上压过精确词的读法。
指标 = 首选候选的读音与输入完全一致。静态口径。**词库变更后先 --build 再跑。**

```bash
python eval-exact.py --build                      # 仅词库变更后
python eval-exact.py --tag t1 --dump t1-fails.txt # suite-product.sh 已内置
```

干净态单键核对（隔离 daemon，零学习）：`python probe-clean.py gengx ganji ...`；
查带学习记录的真实现态：`python probe-live.py "gengx,ganji"`（只读）。

**12-06 改动**（两刀，代码未提交、本机已装标准档 2.2.0 本地包待真机验证）：
1. librime `translator/exact_match_bias`（默认 ln 15）：输入每个音节都打完时，读音与
   输入完全一致的整词按 weight+bias 参与词候选排序，补全候选不加（dictionary.cc
   `SetExactMatchBias` + script_translator.cc EvaluateWithGraph）。
2. daemon mixedPair 词对门槛 `pair_floor` 300 → 600（LocalRerank.h）。

| 维度 | 改前（1206-pre，= std-1205 锚） | 改后（1206-v2） | 差 |
|---|---|---|---|
| d1 两词全拼 | 94.10 (1882) | 94.45 (1889) | +0.35 |
| d2 三词链 | 82.36 (1644) | 82.46 (1646) | +0.10 |
| d3 混拼 | 69.60 (1392) | 69.85 (1397) | +0.25 |
| d4 延续 hit@1/@3 | 51.99 / 71.88 | 51.99 / 71.88 | 0 |
| d5 整句全拼 | 67.00 (1265) | 67.00 (1265) | 0 |
| d6 整句简拼 | 3.60 (68) | 3.60 (68) | 0 |
| jp2 两词简拼 | 43.50 (870) | 44.15 (883) | +0.65 |
| **ex 精确读音** | **43.13 (647/1500)** | **77.87 (1168/1500)** | **+34.74** |

**否决记录（同日，勿重试）**：gengx 先试过两道新闸都超守卫线——
(a) mixedPair 置信闸"词对次数 ≥ 首词后继总量 × p"：3% 修好 gengx 但 d3 −1.50 / jp2 −0.50，
≤1% 保住 d3 但 gengx 复发（更\|小 1.37% 与 我\|做 1.28%、有\|我 2.95% 重叠）；
(b) 词典词频闸"候选词频 ≥ 首名词频 / K"：拦住更小后更像顶上，要同时拦住须 K≤5，
代价 d3 −0.95 / jp2 −0.80。最终解是扫现成的 `pair_floor`：离线仿真
（`dump-d3-keys.py` + `sim-mixedpair.py`，4686 键）显示 300~800 次区间的提升无一命中
gold，取 600。
**已知取舍**：加成 15 倍——补全词词频高出精确词 15 倍以上时仍在前（gengxi 更新 >
更细；renji 中间态 人际 会暂时压 人际关系，打完即恢复）。

## 〇·二、单维直跑（suite 内部用的就是这些）

```bash
python eval-product.py --mode d5 --readingsTSV readings/zhihu3466.final.tsv --tag t1
python eval-product.py --mode d1 --burstTSV mining/subs-bigram.txt,mining/news-bigram.txt,mining/ted-bigram.txt,mining/leipzig-bigram.txt --tag t1
# 其余模式：d2 d3 d4 d6 jp2，参数同上
```

## 〇·二·二、前缀稳定性（长句逐音节追踪，2026-11-25 新增）

```bash
cd Z:/dev/IME/MoqiIME/MoqiIME-docs/eval-workspace
python eval-prefix.py --tag base                    # 全语料逐音节追踪，静态口径，约 7 分钟
python prefix-stats.py prefix-base.jsonl            # 翻转账本
python prefix-stats.py prefix-base.jsonl prefix-exp.jsonl --diff --verbose   # 两版逐句对比
python prefix-table.py base exp1 exp2               # 多轮汇成一张表
python prefix-side.py prefix-base.jsonl prefix-exp.jsonl 20                   # 终句变化的句子逐帧并排
```

记什么：每打完一个音节，首位候选文字、当前页、组字串。账本按**字符位置**记
"上一步已显示对的字，这一步被改错"（回退步），分"只动末字"与"动到前面"。
不要用"整段前缀是否全对"当翻转——最新一个字本来就没定下来，那样会把正常
收敛算成翻转。

锚（3465 句，全 zhihu3466，静态口径）：

| | 惯性关（v2.1.5 发货引擎） | 惯性 0.75 分（11-25 定稿，本机装机态） |
|---|---|---|
| 终句 top-1 | 59.34% (2056) | 60.14% (2084) |
| 曾显示对过、终句被改错 | 477 | 379 |
| 回退步 | 2316 | 1638 |
| 动到前面的改错 / 改对 | 1198 / 4186 | 611 / 3436 |
| 长句头 5 字"早就对、终句改错" | 113 | 40 |

**串行**：跑的途中不要另起第二个评测 daemon（换 tag 也不行），两个同时冷启动
部署会互相踩死，表现为 pipe closed。改引擎取值的扫参期间同样适用。
**停后台扫参**：先杀循环所在的 bash，再杀 python 和 daemon；只杀 python 循环会
立刻拉起下一轮。
机理、扫参与踩坑见文档仓 80 号交接。

## 〇·二·三、出字速度校准（2026-11-25 新增）

```bash
cd Z:/dev/IME/MoqiIME/MoqiIME-docs/eval-workspace
bash speed-calib.sh 4                    # 两臂交替每臂 4 轮，四种打字形态，约 25 分钟
bash speed-calib.sh 5 short speed-calib-short.log   # 只测一个形态，指定日志名
python speed-summary.py speed-calib.log  # 汇总成对照表
```

- **被测树必须在本地盘**（脚本已固定 `C:\ime-lab\speed\`，tree 缺了会自动从
  安装目录拷）；Z: 的 IO 会给出假数据。
- 两臂只差 `C:\ime-lab\speed\rime-on.dll` / `rime-off.dll`（拷进 tree 后启动）。
- 主指标 = 输出里的 `cpu/key`（daemon 累计 CPU/键数）；墙钟受机器负载影响，
  同一引擎自己两轮就能差 20%，只当参考。`net=` 已扣 daemon 后台速率。
- 形态：words 两词连打 / short 5~10 音节 / mid 11~25 / long 26+（不提交）。
  `--only` 单测一档；`MOQI_CALIB_NOCOMMIT=1` 全程不上屏（测学习污染）。
- 基线数字见文档仓 80 号交接"出字速度校准"节。
- 临时插桩测过惯性代码本身：每键 3~57 微秒，占比 <0.4%，插桩已撤。

## 〇·二·四、任意两套引擎交错对照 + 采样画像 + 逐键尖峰（2026-11-28 新增）

```bash
cd Z:/dev/IME/MoqiIME/MoqiIME-docs/eval-workspace
# 任意多套"实验树 + rime.dll"交替跑（每轮内臂序轮换）；主指标 cpu/key
bash perf-ab.sh 2 perf-ab.log "" base=C:/ime-lab/speed/tree,C:/ime-lab/speed/rime-on.dll new=C:/ime-lab/speed/tree,C:/ime-lab/speed/rime-memo.dll
bash perf-ab.sh 3 perf-ab-mid.log mid base=... new=...          # 只测一个形态
```

- **"已学后"状态**：四形态连跑（不给 `--only mid`）时 mid/long 就是前面 450 次
  提交已学进用户词典后的状态，比全新目录单跑慢 2~3 倍——日常体感以它为准
  （11-28 根因：用户词典 pending_ 每节点整表扫描，见文档仓 83 号交接）。
- **本机不同时段速度可差 40%**，只认同一会话的交错对照；11-25 记录的绝对值
  今天复现不出。
- **本机在两档速度间成片翻转（11-28 实测）**：同一引擎同一考卷，words 每键 CPU
  约 0.6 与约 1.0 毫秒（1.65 倍）、short 0.96 与 1.4 毫秒，一档持续几十秒到几分钟；
  墙钟 p50 几乎不变所以看墙钟发现不了；钉核无效、根因未定位。两臂落在不同档的
  那一轮作废——**5% 级的差异在这里测不出来**，只比同档配对。`MOQI_CALIB_REPEAT=<k>`
  把考卷连打 k 遍拉长单次测量（words 段只有 1.8 秒 CPU，`GetProcessTimes`
  15.6 毫秒一格 = 每键 8.5 微秒的台阶）。任何两套"树+数据+引擎"的对照用
  `C:\ime-lab\perf\ab2.sh <轮数> <日志> <形态,逗号分隔> 臂=树 ...`（整棵树各带
  自己的数据和 daemon，可测数据层改动）。
- **真机按键冒烟**：`python blackbox/perf/smoke.py <blackbox目录>`（记事本里打
  几句、读回上屏文字）、`lat.py <blackbox目录> [轮数]`（逗号/句号/空格/回车
  顶屏从按键到落字的毫秒数）。判"输入法没接管"之前先核前台窗口是不是自己的
  记事本、按键有没有带修饰键（11-28 两个假阴性见 83 号交接 §八·9）。
- **采样画像**（看时间花在哪个函数）：`perf/sampler.cpp`（外部采样器，挂起
  线程回溯栈、按函数聚合 flat/inclusive），二进制 `C:\ime-lab\perf\bin\moqi-sampler.exe`。
  `speed-calib.py` 的钩子：`MOQI_PROFILE_OUT=<out>`（配 `MOQI_PROFILE_SYM` 符号路径、
  `MOQI_PROFILE_BANDS=mid,long` 只在指定形态采样）。带符号的 daemon 用
  `perf/build-daemon-perf.bat`（build-x86-perf）；被测树 `C:\ime-lab\perf\tree`。
  `bash perf-profile.sh perf 120 mid`（单形态）、`bash /c/ime-lab/perf/prof2.sh <名> mid,long`
  （四形态连跑=学习后状态）。`python /c/ime-lab/perf/agg.py <out> 40` 按函数聚合。
- **逐键尖峰**：`MOQI_CALIB_DUMPTSV=<tsv>` 让 speed-calib 落逐键墙钟，
  `python spikes.py <tsv> [慢阈值ms]` 列最慢的键、尖峰在句子里的位置；
  `python prof-spikes.py <out> "<输入串>"...`（`MOQI_SPIKE_ROUNDS=1`）对指定输入
  逐键打并采样。
- **校验开关（引擎内）**：`RIME_VERIFY_USER_TRIE=1`（用户词典前缀树定位与真
  二分逐次比对）、`RIME_VERIFY_SENTENCE_MEMO=1`（组句词图跨帧记忆每帧与全量
  重查逐格比对）。两者不一致都会写引擎 ERROR 日志；改这两处后必跑一遍
  speed-calib 四形态（配 `MOQI_EVAL_KEEP=1` 留用户目录看日志）。
- 源码注释纪律：不经 `/utf-8` 编译的 C++（如 sampler.cpp）注释必须纯 ASCII。

## 〇·二·五、引擎单元测试 + 白盒候选逐位对比（2026-12-09 新增）

```bash
cd Z:/dev/IME/MoqiIME/librime
build-unit-test.bat                        # 编 x64 Google Test + rime_test 并全量跑；不碰 build\ 与 build-x86\
build-unit-test.bat RimeSyllabifierTest*   # 只跑一个套件（裸 pattern 会被自动加 --gtest_filter= 前缀）
GTEST_FILTER='RimeSyllabifierTest*' cmd //c build-unit-test.bat   # bash 下用环境变量传过滤（= 号传参会截断）
```

- 仓库根的 `lib\gtest.lib` 是 x86 残留，链不进 x64 测试（LNK C1905）；脚本自建
  `build-test-deps\gtest`。
- 新增/删除 test/*.cc 后 `cmake --build` 不触发 GLOB 重配置，先 `cmake -S . -B build-test`。
- 两个既有失败（改动前后都在，不是回归）：`LoggingTest.WritesSeverityThresholdFilesAndLinks`
  （断言仍是上游日志文件名格式）、`UserDictionarySharedCacheTest.TransactionUpdatesAndRollbackAcrossInstances`
  （时过时不过，`user_dictionary_test.cc:139`）。

白盒候选逐位对比（改引擎后跑；比 suite 更细，证明的是"逐位一致"而不只是"分数相同"）：

```bash
cd Z:/dev/IME/MoqiIME/eval-workspace
python wb-keys.py ../MoqiIME-docs/eval-workspace wbkeys        # 四组键集：精确词/整句/错字/加全分隔符
python wb-dump.py <干净用户目录> wbkeys/keys-sent.txt wbdump/old-sent.tsv <旧 rime.dll> old
python wb-dump.py <干净用户目录> wbkeys/keys-sent.txt wbdump/new-sent.tsv <新 rime.dll> new
python wb-cmp.py wbdump/old-sent.tsv wbdump/new-sent.tsv       # 逐行比首页候选
python wb-bench.py <干净用户目录> wbkeys/keys-exact.txt old <rime.dll> 3   # 进程内逐键计时，新旧交替跑
```

- 干净用户目录副本：`python probe-pages.py clean x`（MoqiIME-docs\eval-workspace）生成
  `users/prodstack-pages-probe`。
- 白盒只发按键按下事件（产品只转发 Shift/CapsLock 的抬起），Esc 用 `0xFF1B`。
- **wb-dump/wb-bench 的暂存用户目录名冲突**：wb-dump 的 tag = dll 所在目录名
  （第 5 参未给时），wb-bench 的 tag = 显式第 3 参。两路并发时 wb-dump 必须用不同
  dll 目录（`dll-base\rime.dll` / `dll-new\rime.dll`），wb-bench 必须用不同 tag——
  不然后启动的 rmtree 把先启动那路正在用的目录删半截（12-09 实炸，两路全作废重跑）。
  拿不准就 base→new 串行一路跑。
- 真机候选窗抓法：候选窗是独立顶层窗口（类名 LibImeWindow），**记事本自身窗口截图
  不含它**——先 CUA 打键保持组字，再 `enum-win.ps1` 拿 LibImeWindow 的 rect，
  `grab-rect.ps1` 按该 rect 抓。桌面当前输入法可能不是墨奇（谷歌拼音/英文环），先
  Win+Space 循环到 LibImeWindow 出现再开测（12-09：切到墨奇前直通出字母，
  一切换即出候选）。中文环里各 IME 的次序在
  `HKCU\Software\Microsoft\CTF\SortOrder\AssemblyItem\0x00000804`（墨奇
  CLSID={8F204C91-2D7A-4B3E-9E1F-6A5C0D8B2E7F}）。
- 延迟只认同档配对：本机在约 0.6 与约 1.0 毫秒两档间成片翻转，两臂落不同档的那一对作废。

## 〇·三、与 suite-v2 的关系

suite-v2.sh（下文一~四节）保留为**引擎层回归对照**（base/essay/prod 臂 +
native 栈），其 d5/d6 的 ime 格走完整 Go 管线（真管线口径），单格 1~3 小时，
只在引擎级改动需要三臂归因时才跑。日常开发守卫一律用 suite-product。

## 一、快速门（改引擎/词库/gram 后必跑，约 7 分钟）

```bash
cd Z:/dev/IME/MoqiIME/eval-workspace
bash suite-v2.sh --guard
```

只跑 d1 + d3 的 prod 臂。对照基线（`baseline-frozen-2026-1120.txt`，2026-11-20）：

| 维度 | 基线 | 阈值 |
|---|---|---|
| d1 两词全拼 prod/ime | 94.30% (1886/2000) | ≤0.3 点波动 |
| d3 混合连打 prod/ime | 68.95% (1379/2000) | ≤0.3 点波动 |

## 二、d5 整句（发版前才跑，约 13 分钟）

```bash
bash suite-v2.sh --guard-d5
```

基线 **67.58% (1276/1888) macroCER 0.0843**（maxLen10 口径，2026-11-20 锚；
旧全量口径 63.07/3466 与 71.98 锚均不可跨比，演变见 d5-regression-1120.md）。

**为什么慢**：2026-11-13 `fab354a` 让 `--noFastPath` 对整句路径真正生效，d5 走完整 Go 产品管线。
11-11 锚记录的 28 秒是**快路径假象**（当时 `--noFastPath` 对整句无效），不可作为耗时基准。

## 三、全矩阵（重大改动/发版，40 格，数小时）

```bash
bash suite-v2.sh
```

## 四、单格调试

```bash
./run-cell.sh <维度> <off|on> <native|ime> <full|jianpin>
# 例：./run-cell.sh d5 off ime full
```

## 五、显微镜（看候选全页）

```bash
./dump-all.exe nihao
```

## 六、路径清单（脚本已内置，不要手拼）

| 用途 | 路径（相对 eval-workspace） |
|---|---|
| 评测主程序 | `eval-sentences.exe` |
| 引擎（x64，白盒） | `rime.dll` ← 来自 `librime\build\bin\Release\rime.dll` |
| 词典（预编译） | `data/build/*.bin` |
| 考卷 | `../../google-input-tools/reference/corpus/eval-zhihu-3466.txt` |
| 拼音表 | `../../google-input-tools/reference/pinyin-data/pinyin.txt` |
| 冻结读音 sidecar | `readings/zhihu3466.final.tsv`, `readings/mining-burst.final.tsv` |
| bigram 语料 | `mining/{subs,news,ted,leipzig}-bigram.txt` |
| 用户目录（每格独立） | `users/<维度>-<臂>-<栈>` |

## 七、硬约束

1. **每格必须全新用户目录**（脚本内 `mkuser` 已做），否则用户词典跨格污染出假数据。
2. **串行跑**，绝不并发（rime.dll 非并发安全）。
3. 换引擎**或改动词典源码**后**必须重建 data 词典**（`cd ../moqi-ime && go run ./cmd/rime-prebuild -data <data路径>`），
   否则测的是旧词典。11-20 实案：地名重定档只重建了安装包 data，eval data 没重建，
   当天全部守卫数字跑在旧词典上（dump yichang 首选可快速验证词典新鲜度：重定档后应「一场」第一）。
4. 后台跑格的停止必须杀**进程树**。
5. 基线对照只认 `baseline-frozen-*.txt`（冻结读音口径）；跨口径数字不可比。
