# AGENTS.md — MoqiIME 项目总纲

> 面向在本目录工作的 AI agent。**最新：`86-交接-2026-12-14-custom-yaml归还用户.md`**（rime_frost.custom.yaml 完全归还用户：产品动态补丁迁 `%APPDATA%\Moqi\Rime\moqi_runtime.yaml`（托管），随包 schema 顶部根级 `__patch: [moqi_runtime:/patch?, rime_frost.custom:/patch?]` 挂链、列表后者胜=用户同键一票否决；修掉两处覆盖缺陷（daemon 启动重置托管文件内手改、重部署漏守卫无条件覆写）；旧托管 custom.yaml 升级时静默迁移删除；守卫写=migrateLegacyManagedCustom/writeOwnedPatchFile（RimeCore），buildInProcCustomPatch 合并架构废止；daemon ctest 11/11、白盒四场景 rtpatch-verify.py 20/20、audit 29/29（顺带修 audit 两处过期期望 7→5=2026-11-10 拍板）；prebuild 加工器命中、__build_info 双文件在册；stage 已刷新新三件；**全部未 commit 等用户真机点头**，Go 后端未动（已退休）。上一轮：`85-交接-2026-12-04-发版-v2.1.9.md`**（v2.1.9 已发版：jsoncpp 换用用户优化 fork jidzhang/jsoncpp（gitlink a1051eaa，.gitmodules 已切、本地已 sync）+ proto/ProtoFraming.h 两处 Builder static const 复用（settings 逐字节不变、线上格式不变）；引擎免换（rime-dll-assets 仍是 v2.1.8 的 2d3e5b22）；微基准整键 JSON −60%（serialize 16→1.9 µs）、words wall p50 −4.2%（5胜1负）、lastkey→cand p95 6/6 全胜 −7.3%、long 中性、daemon 11/11 单测全绿、daemon exe −7.4%；两提交 72322bb+c7bc526 已推、tag v2.1.9→Release run 47146936436；**中英混输试验改动仍在工作区未提交、不进 v2.1.9**）。上一轮：`84-交接-2026-11-29-发版-v2.1.8.md`（v2.1.8 已发布：用户真机验收"体验很好"后发版——先换 rime-dll-assets 草稿发布里的 x86 引擎（sha256 668051bc），推 librime master 三提交 / moqi-ime / docs，moqi-im-windows version.txt 2.1.6→2.1.8（v2.1.7 的 tag 没改过 version.txt）、tag v2.1.8→CI run 46242386735 success，发布页 Latest、发布说明已写；官方标准包下载校验和一致、装机核引擎指纹一致、冒烟通过；安装包不含 MoqiPanel（单独打包），发布说明不提；README/博客/公众号版本汇总未更新）。上一轮：`83-交接-2026-11-28-出字速度翻倍.md`（出字速度专项，用户令"速度翻倍、不卡顿、看引擎也看产品端、指标不降"：根因=用户词典 pending_ 在音节图每个节点整表扫描——"越用越慢"的主因，占长句逐键时间六成；用户同意后已按主题提交到各仓本地（librime f4f9d115/f36cc66a/d5df338c、daemon f6b844d、moqi-ime d63194e，未推送未发版）、本地包已装机、真机 TSF 冒烟通过：同会话交错对照 daemon 每键 CPU 微秒 mid 18905→5693、long 25233→9243（3.3×/2.7×），short 3454→2252（−35%），words 1413→1447 持平；≥20 毫秒的键 short 38→0、mid 345→103、long 1093→288（长串极端输入仍卡，未清零）；改动=librime 8 文件（用户词典 pending_ 索引+音节前缀树、组句词图跨帧记忆〔按起点逐位置比对〕、TableQuery 去堆分配+索引节点缓存、QueryBounds）+ daemon LocalRerank collocScore 记忆；Lua GC 节流与 Poet gram 记忆试过已回退（plugins/*/ 是 gitignore 的独立克隆，进不了仓）；验证=suite-product 七维三遍逐位同当天基线（含装机后）、前缀追踪 3465 句新旧逐帧零差异、引擎校验开关 1.3 万帧零不一致（`RIME_VERIFY_SENTENCE_MEMO=1` / `RIME_VERIFY_USER_TRIE=1`）、daemon ctest 11/11；工具链 `perf-ab.sh` / `perf/sampler.cpp` / `spikes.py`，入口在 `eval-workspace/EVAL-ENTRY.md` 〇·二·四；真机冒烟假阴性两个（Shift 发字母=英文直打、残留另存为框占前台）见 83 §八）。**解锁后续做（83 §十二）没有再加一刀进产品：正则记忆+单次 stat 实测无效已回退；去掉 force_gc 经用户同意已装机（新目录对照 −1.5%，一小时长会话对照两词 −5~−7.6%、整句 −1.4~−7.5%，私有内存 +19MB 稳定；装机后七维/前缀/ctest/内存长跑 PASS；带它的包留在 C:\ime-lab\...-perf.exe 可退回）；**顺序教训：先在发货字节上量出效果再决定改不改、打包不打包（08:08 用户指出反了）**；本机在快/慢两档速度间成片翻转（每键 0.6 vs 1.0ms，1.65×，钉核无效、根因未定位），5% 级差异测不出来、只比同档配对；重编不可逐字节复现（同源码 md5 变），canonical 已拷回发货字节；eval-workspace/ 与 blackbox/ 是 gitignore，评测工具只在本机。**
> 上一轮：`81-交接-2026-11-26-意见案与称呼词.md`（用户报障两条均已修复且守卫七维零回归：① womeiyouyijian 打不出——真凶=zh-moqi gram 给 ctx 没有+一件 长度1前缀命中 +2.45 压意见 −2.07 差 4.5 分把正确句挤出候选集；修=三件套（moqi_colloquial 词条没有意见@1200 召回 + zh-bigram.tsv 补 没有→意见:100 + colloc 长度门 6→5 换位）缺一不可；②刘工/张工全词库无条目——新建 moqi_honorifics 称呼词补丁 1091 条（常用姓 115×工/总/局/处/哥/姐/叔/婅/娤/嫂，权重压生俱不压规范）；过程中 B2 守卫抓出 colloc 门 5 的**阻断 bug**：纠错候选被换 #1 后空格提交空/组字残留串脏下一句（nizaiganshenm 实炸），修=加 fullyPinyinSegmentable 残尾闸；查叔压渣叔翻错 3 句已删（用户拍板）；单测 21/21；**代码未提交未装机，终态树在 C:\ime-lab	sv-ab\**）；上一=`80-交接-2026-11-25-长句前缀稳定.md`（用户令"只做一下前缀稳定"：现象属实——发货引擎 3465 句里 13.77% 曾显示对过、终句被改错；但"冻结前缀"的前提被数据否定——引擎回头改前面是纠正为主，长句头 5 个字后来改错 113 处、改对 684 处；做成引擎组句层**前缀惯性**（librime `poet.{h,cc}`+`script_translator.{h,cc}`：续打时与上一个完整音节帧显示文字一致的路径按字加分，引擎要改写已显示的字分数优势必须盖过它；"完整音节帧"=音节图里 0 到输入末尾有全普通全拼边路径；配置键 `translator/stable_prefix_bias`，`LocalBehaviorPatch.h` 下发 `[0.75]` 并由 local_behavior_patch_test 锁定）；**定 0.75 分**（扫参 0.5~1.5 是平台、2 分起掉分；1 分稳定性再好约两成但 d5 短句卷实付 −4 句，0.75 是 +2）；全语料 3465 句：回退步 2316→1638、动到前面的改错 1198→611、长句头 5 字"早就对终句改错"113→40、终句 2056→2084；**代码未提交未发版**（librime 4 文件 + moqi-im-windows 补丁与单测 + moqi-ime 的 x64 rime.dll 指针；发版前先换 rime-dll-assets），本机已装带惯性的本地 2.1.5 包，canonical `librime\build` 与 `build-x86` 的 rime.dll 已换（旧版留 `rime.prev-prefix.dll`）；新测评维度固定入口=`eval-workspace/EVAL-ENTRY.md` 〇·二·二（`eval-prefix.py`+`prefix-stats.py`）；六个坑=位置参数表里的 0 被当无效值丢掉、"完整音节帧"连判错三次（纠错边/前缀函数/容错拼写 do=dou，终版按音节图判）、两个评测 daemon 不能同时冷启动、停后台扫参要先杀循环所在的 bash、同机另一会话装机会杀掉评测 daemon（表现为 pipe closed 不是崩溃）、重定向日志为空不等于卡死；量引擎开销看 daemon 累计 CPU 时间（`eval-prefix.py` 末尾 `daemon cpu=` 行）不看墙钟——用户在用这台机器时负载 13%~68% 漂移，墙钟会给出假差异；惯性不增延迟已据此定案）；上一=`79-交接-2026-11-25-鼠标点选候选修复.md`（用户反馈"不能用鼠标选候选"：根因=`Client::selectCandidate/changePage` 回复不带编辑会话过不了 `updateStatus` 的 session 门，5-19 `eb20ebf` 云剪贴板提交删兜底所致；11-25 修复 `applyResponseWithCurrentContext` + 真机验证 + **发版 v2.1.5**（提交 407e04b，CI tag 触发出包、哈希验收、标准包已装机冒烟）；教训="界面没反应"≠"请求没到引擎"、测选词类功能每轮存点击前截图并清学习数据、itemRect 尾部含间距点击要落文字中部）；上一=`78-报告-2026-11-23-进展盘点与全部待办.md`（v2.1.3 发布后的全项目盘点：做过的努力/成果/撞墙/天花板/目标/路径 + 待办逐条核实清单（**首版误报 38 条全未结，订正后=真未结 12 项 + 等用户定 6 项，其余已做或已按决策关闭**；报待办数前必须逐条对代码/git/归档核实）+ 当日选定事项；77 之后 11-16~11-23 未立交接文档，这段的状态以本报告与 `eval-workspace/EVAL-ENTRY.md` 为准）；上一=`77-交接-2026-11-15-离线赶超微信技术路线与资产交接.md`（见顶归档；回来接着想的入口=技术路线全景+资料/脚本代码清单+复现指南+未决角度）；研究证据=`76-报告-2026-11-15-离线赶超微信定论.md`（**用户挑战"云候选也是候选，没有更深层次理由"彻底证实——离线质量上界超微信在线：云 oracle(deepseek-flash)+max_sentences=20+窗8 实测 49/57=85.96% > 微信在线 47/57=82.46%，14翻/0改 McNemar p=0.0001，14翻逐条核验全真语义修正（含语境墙两句"教育部通报"/"后知后觉的凉意"，与 Exp2 互证）；**杠杆=加宽候选生成+强神经语义重排，非单字全局调频**（Exp2 证伪单字全局调频：同胞/通报同码反义，单字提权救一坏一，与 bug#27/#28/d3→70% 同墙；**但搭配级治理不受此墙限**——教育部通报/海外同胞是不同搭配，补搭配权重可兼得，11-15 用户纠偏、报告 §二已修正过头措辞）；**74"超不过微信在线"质量结论推翻、工程结论(大慢复杂)维持**；本地落地硬墙=两条路线四模型全停 37–43 且不随规模涨（困惑度 1.5B=43/3B=42、判别 1.5B-Instruct=37/3B-Instruct=37），7B bf16≈14GB>本机 8.6GB 内存装不下；生成鸿沟 2 句（为遇难人员默哀/剩下淤泥和石头）gold 未进窗、重排救不了需词典补搭配；**用户拍板：客户机不跑模型，神经重排产品化关闭**（质量上界留档作研究定论）；**非神经搭配手术产品化泛化证伪、用户拍板归档（选项1，报告§十一）：Exp6（LLM 审差距句 n-gram→dump gram→注入→rebuild）zhihu57 35→48（+13/0 p=0.0002）、267 219→242（+23/0 p<0.0001）全是 train-on-test（直接审测试 gold=背本场答案，非可部署收益）；P2 独立语料 1783 句（剔除测试）训练→704 n-gram→P3 留出 267/zhihu57 零增益零回归（219→219/35→35），机制 sanity 训练翻 11/留出翻 0、15 测试差距 13 零覆盖→搭配手术=逐句答案速查表不泛化（与 essay 统计 gram 本质不同）；超大语料未测但=重建 essay（资料不够墙）；tsv 路+5/0、Method A 36MB 裁剪+5/0 亦均 train-on-test；工具 gram-dump.py+build_grammar.exe round-trip 无损保留可复用；LLM 审计须关思考 extra_body thinking.type=disabled（31.7s→0.82s 快39×，enable_thinking=False 关不净，直连 api.deepseek.com 与代理无关）**；蒸馏 oracle 成轻量重排器留档备查不产品化；仪器 eval-workspace/gate-a/poc_{ceiling,prompt,oracle_full}_rerank.py，全部 fresh userdb+penalty-4 走 C++ daemon 真管道**）；上一=`75-交接-2026-11-14-速度优化收尾.md`（**速度方向触顶收尾（用户拍板今日收尾、出字速度+候选窗+dll/exe 编译优化）：**daemon LTCG 同源 A/B n=4 实测每键 wall −8.0%/CPU −7.9%→保留默认开**；**TSF LTCG 无正收益实测+小项目→撤回**（用户纠偏"先有测试结论才定方案，不要太相信我的判断；librime 大项目 LTCG 有正收益，小项目不一定"）；TSF 保留 /Gy+/OPT:REF,ICF 空间优化（flag override 剥了 /Gy 故为实质）+候选窗日志微优化（trace 关省 8 个 Win32 查询+串构造，SetWindowPos 行为不变）；四构建零编译警告+daemon ctest 11/11（desync 真引擎 27.64s）+TSF ctest 4/4；尺寸 daemon x86 同源 +86KB/TSF x86 −512 字节；候选窗已双缓冲+WM_ERASEBKGND 抑制+DWM 感知，无大病可修；PGO 证慢 7-10% 不重做；仪器 blackbox/perf/ab-daemon-exe.ps1+build-opt.bat；**已发 v2.0.3**（daemon b3804b2/主仓 522c865/tag v2.0.3/CI 43569085951 绿/六资产+手写 notes）；**360 误报根治**：安装脚本唯一 PowerShell（-ExecutionPolicy Bypass 杀旧 Go 后端）触发「利用PowerShell执行可疑脚本」拦截→SetupHelper 原生 KillLegacyBackendServers（Toolhelp32 按路径过滤）接管、.iss 零 PowerShell，fix360 测试包用户真机确认 360 放行；**续修打包冗余空目录**（test 全档剔除=install.ps1、lite 剔 cloudclipboard=_all_local_packages.ps1+release.yml 同构，全在打包侧、不给安装器加清理逻辑）；**已发 v2.0.4**（主仓 5581ea8/tag v2.0.4/CI 43577482420 绿/六资产+手写 notes，用户"很满意"）**）；上一=`74-方案-短句赶超路线-2026-11-14.md`（**准确度触顶定案：黑盒整句 bench 墨奇离线 17 家第 3、胜微信离线，微信领先=云 LM 非离线引擎；用户只关心 ≤10 字短句/词/混拼；E 类=搭配墙（正确答案比错同音低频，频率范式修不动，与 bug#27/#28 同墙）；小模型语义重排 PoC 可行（≥5 字门控 +3.75pt p=0.031/跨语料 +10.53pt）但超不过微信在线（需神经生成/云）；产品化放弃（软件大慢复杂）；下回合用户挑战白霜词库+essay/万象 gram**）；上一=`73-交接-2026-11-13-学习留出集负结果与预注册止损.md`（**学习净收益留出集（opensubtitles 新来源 T29/M37，判据预注册）：即时转正 5/5 但留出净收益 0、同音邻居误伤 4→产品 daemon 3/3 复现（bug #27，装机原版 v2.0.1 管道实证，环境还原全绿）；机理=码级全局提权+200tick 衰减+同音权重接近（librime UpdateEntry/dynamics.h，调查报告在 gate-a）；用户拍板止损：学习算法产品化与缓解 A/B/C 冻结、bug 留档、资产全保留；另登记 #28 语境错字（快拿你的→快那你的，两栈差异待诊断）；下一步候选=契约补丁发版门/交互效率实采/学习管理 UI（D 未否未立）；**§12 v2.0.2 发版收官：tag v2.0.2（368066e）→CI run 43442130280 绿→六资产+手写 notes 上架（亮点只写契约修复场景收益）；librime 零更新零重编（e041c2ff=rime-dll-assets 同源，CI/本地引擎字节一致）；本地五包齐+装机 lite 冒烟三件全过（menu-probe 三 PASS/khk=可乎可/glog 安静）；73/bug-list/AGENTS/release-notes 已提交推送；遗留文案已拍板提交=daemon 96d8122「输入方案已生效」随下版发布；另 package-all.bat 交互式版本询问已去掉（版本只读 version.txt，11-14 用户要求）**）；上一=`72-交接-2026-11-13-门A真机验收闭环与WIP复验提交.md`（**门 A 真机验收闭环：「看到A选中B」显示/提交契约缺陷修复（真机 3/4→4/4）+267 条 ≤10 字短句两臂 216/267 逐位零回归（p=1.0，无提升主张）；51 失败逐条 LLM 审读→E 类 13 条=候选生成/过滤层治理主战场（禁调权救）；显式学习实验双环境变量门控、产品默认不变；WIP 复验四构建 0 警告+ctest 11/11×2+go 绿后提交（daemon cd9d3e0/主仓 c3e880f/eval fab354a+fa27102）；下一步=学习净收益留出集（真实跨天 D3/D7）→交互效率实采→发版门；联想/设置界面本轮不做（用户拍板）；上一会话完整交接=根目录 HANDOFF.md**）；上一=`71-交接-2026-11-12-整体把握与工作交接.md`（**软件全貌+状态快照+避坑清单**：产品运行时=C++ TSF DLL→管道→MoqiDaemon→rime.dll，Go 后端 11-03 已退休，`moqi-ime/` 只剩 `cmd/rime-prebuild` 打包期补丁与 `eval/` 评测工具；`LocalEngine.h` 空桩、单引擎全走 daemon；**白盒 `eval/imejudge_windows.go` 是 Go 栈直连 rime.dll，不经过 C++ daemon 候选主处理层**，13 类产品优化覆盖矩阵见 `eval-workspace/gate-a/product-optimization-inventory.md`；v2.0.1 已交付、门 A 未判通过/回退；本轮有效/撤销数据清单、data 口径对齐（编译表 md5=产品表）但执行链路未对齐、真机 51.67% vs 微信 64.17% 显著落后、下一步只做真机 A/B 与回退条款，见 §6~§9**）；上一=`69-交接-2026-11-11-考卷读音冻结-多音字根治.md`（**用户拍板根治 pypinyin 多音字误评（bench/compare 两项目实锤）：全部考卷读音 LLM 审读定版冻结为 sidecar——zhihu3466 修 76 处/mining 37 处/cont 5 词族（情态得 děi 22 处、都 dōu 15 处、地 de 10 处、分词吞并"目的/打的/参与"12 处、尼泊尔-堰塞 frost+mozillazg 共识错音靠 LLM 全读抓出、frost 标错被否 5 条入 except 表）；三条链接线=eval.ReadingsOverride 整条命中跳现算 + suite-v2/v3/run-cell `--requireFrozen` 无冻结拒跑 + blackbox corpus-commit-test 改读冻结；抽样校准 200/200 + 稀缺词 2192 全对；工具=moqi-ime/eval/cmd/freeze-readings（freeze/emit-llm/audit 含 POLY-FALLBACK 盲区桶）；go test 全绿+门负例正例验证；**未跑 suite 格位对照（预期 d1-d5 微升）、全部工作区未提交等验收**；教训=子代理 7 并发撞上限只成 2 个，改主线程分块**）；上一=`68-计划-2026-11-11-体验三线-学习白盒化-联想-设置界面.md`（**v2.0.1 发版收官当日用户拍板体验主线排序（原话"先做3（从黑盒到白盒），然后攻坚1（如果体验不好可以放弃），然后做2"）：①线三先行=学习白盒化——userdb 涨/衰/上限定档（起点=34 号微软解剖值：1~2 次选中翻序/自造词修正驱动/错句零学习）+自造词管线+学习曲线新测评维度（杠杆 16 点已证）；②线一攻坚=联想 n-gram 起步（gram 直算 P(w|上文)、std/lite 用 moqi_bigram 兜底、候选区独立呈现不抢 top-1 无视觉垃圾），**放弃判据=延迟超 0.5ms 线/命中率低/干扰主候选/守卫回归任一即回滚**；③线二收官=设置界面三件（模糊音开关/custom_phrase 管理/学习管理 UI）+README 对齐现状（退役 Go 架构/旧体积/gram 50MB 旧门槛均已过时）+搜狗/QQ/微软词库导入（深蓝转换器）；复盘报告全文+三线执行细化+顺手项见 68 §二~§六**）；上一=`67-交接-2026-11-10-候选数三改-档位默认值每行联动.md`（**用户对 2.0 满意后三改落地，wanxiang 档已装机等真机验收：①候选档位 3/5/7/9→**3/5/6/7/8/9**（去 4 忌讳位；新 id 每行 6/8=148/149、总数 6/8=150/151；两张 static 表合并共享；main.cpp 总候选即时 page size 的 190..193 硬区间改 isCandidateCountCommand 查表——新增号会漏触发；5 处 3/5/7/9 硬编码校验统一 Menu::isValidCandNum，非法总数兜底 7→5）；②默认总候选 7→**5**（对齐微软/谷歌，窗口窄右缘跳动小；落点=MenuCore.h/MenuService gather+兜底/Engine.h+.cpp；老配置合法档原样保留；默认组合 5+每行 9）；③实报 bug 根治：总候选命令只改 candCount 不重算 perRow=min(perRowRaw,count)，命令响应下发 stale candPerRow→渲染每行 5 菜单勾 9，修=counts 分支补一行重算（daemon 单点、TSF DLL 零改动）；验证=x86 ctest 11/11（desync 真跑 4.1s）+x64 11/11+lite_menu_test 6/6+三构建零警告+黄金 fixture 插档+dispatch 新断言（193 后 perRow==9）+blackbox\menu-probe.ps1 端到端（产品管道拉菜单树六档在位、183+193 响应 candPerRow=9、用户配置已复原 5/5）；顺手修=CMake desync 注入老机 C:\work 硬编码改 CACHE 变量（x86 默认安装树真跑/x64 默认 SKIP——x64 进程装不下产品树 x86 rime.dll）+build-x64/x86/x86-lite 三缓存旧机 H:\ 路径清空重配；⚠️dist\moqi-im-windows-setup-wanxiang-2.0.0.exe 被新包同名覆盖（11-08 终态资产，CI release 资产仍在）、其余四档未重打（stage 共享树已换新 daemon）；改动全在工作区未提交（moqi-daemon 9 文件+文档仓），真机验收清单见 67 §五；**11-11 发版收官（用户拍板）：daemon 2a02805→主仓 faa1531（version.txt 2.0.1）→tag v2.0.1→CI run 42920636859 绿，五档 exe+SHA256SUMS 上架（std 68.8/lite 28.5/wiki 85.2/essay 217.0/wanxiang 370.2 MB），release notes 按 v2.0.0 模板手写（gh release edit）；插曲=误把 version.txt 单独提交推 main（f42780f）已 amend 强推纠正=faa1531；新坑=gh 在 fork 克隆默认指上游仓（release list 误报 1.0.x），必须显式 --repo**）；上一=`65-交接-2026-11-08-性能夜-keystates省略18pct.md`（**性能夜收官：①**采纳 keyStates 全零省略 -18.4%**（远超 5% 红线）：刀一后首份 daemon 插桩画像= jsoncpp ~75%，每键请求 256 节点全零数组为大头；TSF 单点改动+daemon 零改动（缺省本就按全零），ABBA 三三交替实测 246→200.7μs，守卫八格逐位一致，五档 23:18-23:25 重打（SHA256 见 65 §一）；②证伪两项：会话劣化=僵尸插桩 daemon 污染测量（8 段平坦 244μs）、61k dispatch 异常=自己仪器垃圾帧（产品热路径干净）；③全面测评 40 格零回归（36 ±0.35 + 4 个 gram 敏感维双向噪声），实力=基线：d1 94.15-94.40/d3 主线 67.25/d5 61.22；④仪器沉淀：profile-daemon.bat 一键插桩画像（/GL、robocopy 锁、pgomgr 三坑全修）+ab-daemon.ps1 通用 ABBA+type-load.py 焦点/IME 态全堵+pipe-bench 实验开关；⑤教训：性能测量先确认测的是哪个二进制；候选 B=响应侧 JSON 画像列队；推送/tag/CI 等用户验收**）；上一=`64-交接-2026-11-08-发版重编-shima-验收门.md`（**发版重编四轮收官，最终五档 17:57-18:03 齐套等真机验收（SHA256 见 64 §一，替换 15:12 套）：①全链冷清重建（九缓存清空、CRT 审计零 VC 运行库依赖、dbghelp=glog 系统标配）；②**shima 首选错词根治**：白霜主词典无"是吗"+moqi_bigram 挖矿假词条 事吗@1711（subs 分词噪声）+jianpin 同源污染 sm——修=moqi_colloquial.dict.yaml（是吗@2000 反超假词条、低于不是吗 2512 不越权）+installDictPatch 接线含单测，探针 100%；③**挖矿词条验收门**（用户拍板并入今晚）：gen-bigram-dict.py 语气词尾门（种子人工审选/白霜主词典正权重佐证才放行——挖掘频次≠词性），bigram -27 零误杀（改吧种子豁免）、jianpin 就地过滤 -15（filter-jianpin-particles.py 幂等），神谕三坑=2字词频表/tencent/luna@0 全不可用，H:\ 死路径已修；④版本资源：TSF/launcher 版权 2013-2026、MoqiDaemon 补版本块（曾因 CMake 变量序落 0.0.0 已修）、"墨奇输"截断=查看器假象；⑤守卫八格（发货态）全绿、d3 ime 反升 0.10 零回归；⑥新坑=守卫（锁 eval-workspace\rime.dll）与重编（覆盖它）必须串行（r3 实炸）；release-rebuild-2.0.0.bat=一键冷编+五档重打可复用；改动全部工作区未提交等验证；明早=真机验收（63 §一 + shima/sm/版本属性）→推送五仓→tag v2.0.0→CI 五档**）；上一=`63-交接-2026-11-08-发版前夜-性能夜.md`（**发版前夜全部就绪：①五档 15:12 包已装机（刀一 daemon 管道单次解析 -34%/RPC + compete_floor=2 错字 top1 +15~21 + calculator v 前缀报错守卫），配置三件全对、glog 零；②性能夜 ABBA 一胜两杀——刀一胜出进包，二进制编解码（零收益）与 SBO Code（慢 2.3%）死于数据，仪器沉淀 blackbox\pipe-bench/ab-pipe；③方案恢复缺陷修复（daemon 重启恢复保存方案）+yaml 堆积根治（整体重写+marker 守卫）+d3 假噪声根因=词对平局乱序（评测恢复确定性）；④六方案黑盒 12/12（TSF COM 确定性切换 switch-ime.ps1）；⑤资料归位：F:\work\IME 作废全部进 blackbox（逐目录核验 100%）、J:\work IME 相关进 jwork-archive\37.9GB、AGENTS 原则更新；⑥五仓约 55 笔本地提交**待推送（代理 7890）**，等用户验收发令；明早=真机验收（63 §一清单）→推送→tag v2.0.0→CI 五档**）；上一=`62-计划-2026-11-08-对标微软重测-交叉验证协议.md`（**通宵段五线：①安装树清理二次审计——注册链三文件（backends.json/ime.json/icons\mo.ico，DllRegisterServer 注册链）险遭误删已回收，"schema_list 没列≠死文件"：9 个依赖词典（radical_pinyin/rime_frost_aux←全系方案、cangjie5/stroke+luna_pinyin←音形链）恢复入包，真死方案仅 6 个；②打包链修复——rime-prebuild/eval 的 glog 落各自 userdir（曾把 103KB 构建诊断灌进产品日志目录）、librime bat 三连修（15 个 LF→CRLF、vswhere 路径括号坑改临时文件中转、裸名 call 改 %~dp0 自定位——NoDefaultCurrentDirectoryInExePath=1 会话必挂）、suite-v2.sh 的 MSYS 逗号列表坑（pwd -W）；③compete 同池竞争 v1 否决（A/B/A 三臂：Candidate::compare 跨度/长度优先于 quality，纠错候选无视罚分压页首，T/S 崩，代码已回滚）；④calculator.lua v 前缀每键报错修复（moqi-ime 0ea2225：trigger 缺省自动补 'v'，vuole 类输入 load() 求值 nil→Candidate(text=nil)，产品日常 v 串输入每次会话落 glog ERROR 文件——打包期整文件守卫，统计逐位无变）；⑤d4 −3.8 归因反转=suite-v2 prod 臂漏 disable_user_dict_for_patterns（产品仍在 emit LocalBehaviorPatch.h:63；补键后 71.30 逐位还原=引擎零回归）+d3 主线代价分解（种子+0.45/三边二遍 −1.15/窗口4 −0.20，功能取舍留用户裁决）；prod 臂新锚=prod-fix 八格；五档重打（calculator 修复进包）**）；上一=`61-交接-2026-11-07-三天对标启动.md`（**发版推迟三天全面对标微软拼音（用户拍板，机器交 agent 三天）：当日最重发现=纠错配置被绑在 gram 检测 if 里+50MB 门槛把 std/lite/wiki 三档随包 gram 全挡门外——三档用户 gram 从未加载+纠错整块不存在（"运行了一个寂寞"）；修复=纠错配置无条件写入+门槛 50MB→0（1KB dummy 也能激活通路）；纠错韵母盲区（bug#26）窗口参数化已收编（scan_window=4，六门全绿）；Lite 编译期裁剪落地（57）；glog 默认 ERROR；移植性原则 14（零机器路径，vcvars-detect.bat）；两家用户目录已清到初始态；60-计划=三天测试矩阵（A 准确率/B 容错/C 性能+黑盒对照），Day1 词典层 bigram 挖掘（59-计划）/Day2 排序层归因/Day3 回归打包；发版门=案例集逐案例不输微软；⚠️发版包必须含门槛0（引擎哈希≠DC26A7A2）**）；上一=`57-交接-2026-11-06-Lite版编译期裁剪.md`（**Lite 版编译期裁剪落地+两查证：MOQI_LITE 双配置（daemon 剔 AI/云剪贴板/WebDAV/剪贴板监视四源，DaemonLiteStubs 空桩——配置存在也无执行路径，AI/云热键恒不触发）；菜单=用户定稿（四基础开关/输入方案/重新部署方案/输入状态固定/外观/输入设置/打开文件夹/参与讨论），lite_menu_test 契约 4/4，全量版零变化（ctest 10/10×2）；lite 包=全量 stage 换 lite daemon（29.4MB）+CI 同步；五包 06:5x 全绿核验。附：跨提交上下文重测 Δ_ctx+87.2（当前产品栈健康，探针资产归位 eval-workspace\cont-poc，J 盘=原 F 盘）；混合连打调序 bigram 白盒 A/B 开=62.5% 关=64.0%→**默认关是正确设计非缺陷，56 号"缺省断链"疑虑撤销**；--noFastPath 是热特性 A/B 必要开关；管道探针必须忠实 TSF 帧字段（嵌套 keyEvent+INIT+isKeyboardOpen）**）；上一=`56-交接-2026-11-06-雾凇兼容终验与图标根治脚本审查.md`（**当日晚间五线全收：①雾凇整包兼容真机终验两向全过（清空+复制+部署→雾凇；清空+部署→回白霜默认——Rime 生态兼容闭环，复制必须平铺、锁定文件不清无害）；②bug#25 图标在普通 Win32 进程（wezterm/TC/记事本）反复消失根治=pushLangBarUpdateForIndicator 删 AppContainer 门控（53 的"Win32 指示器必自拉"假设被证伪），自动化验证 9 推送+GetInfo 跟随；③bat/ps1 全量审查 13 项（8 修 5 删：ISCC 注册表探测、_all_in_package 引号 pwsh7 炸、Z: 死脚本×2、pgo 三件套等）；④日志整理第一批（tsf-key-guard 每行 [exe#pid] 归因、glog 基名 rime-daemon/rime-tsf 按角色、AGENTS gram 口径同步）；⑤PGO 构建链三跑终通（x86 训练宿主必须与 32 位 pgort 同目录——LoadLibrary 不搜 DLL 自身目录；--from-x86 模式）但**四场独立 A/B（含重启复测+perkey 画像重训）PGO 每键稳定慢 7~10%（110.4/110.5/108.2/106.9% 全同向，画像只影响幅度不改方向）→ 终局 plain 随 2.0.0 发版（x64 DFF5613C/x86 11FFD83E）**，PGO dll/档案/构建链保留（换编译器或改热点后再评）；五包 2.0.0 全绿（plain dll）+本机已装机；菜单文案定稿"重新部署方案/在线更新方案"**）（**推送前 /code-review max --fix 复审 53 轮未推代码（moqi-im-windows 9 提交+libIME2 2 提交）：15 项发现 12 处修复 5 条上报**——最高危=LocalBehaviorPatch grammar_penalty 残留裸 operator[]，非对象 local_behavior.json 抛 LogicError、RimeCore 无 catch，daemon 启动即崩（修=非对象走默认罚分）；nightly/release 构建步缺 -WithoutGram 先于 gram 下载必 throw（补参，两段式保持）；isAppContainerProcess static 缓存；图标推送 buttonsChanged 门控（bug#24 路径实机需回归——**56 注：已回归并再修，见 bug#25**）；CreateDirectoryW→ensureDirectoryRecursive；-WithoutGram 优先于 -GramPath；残留裸 get 迁 jsonStringOf；几何测试补断言（24/24）；上报未修=LocalRerank/ime.json 非对象抛异常（待全仓扫）、quote-pair 日志无 AppContainer 回退、isAppContainerProcess 两版分叉（**56 注：TSF 侧副本已随 bug#25 修复删除**）、取证路径手拼 USERPROFILE、**libIME2 指针 715c11c 未推=推送顺序必须先 libIME2 再 moqi-im-windows**；门=双架构零警告+几何 24/24；改动未提交等实机验证）；上一=`53-交接-2026-11-06-便笺图标指示器不拉取根治.md`（便笺"中"图标消失真根因=输入指示器对 AppContainer 进程（便笺等 UWP）的焦点线程不主动拉取语言栏项——按钮注册成功也不画，手动切一次输入法能显示=强制刷新有效；修=TokenIsAppContainer 判定+updateLanguageButtons/onActivate/onSetThreadFocus 三点推 OnUpdate(TF_LBI_ICON|TF_LBI_STATUS)（fca346f）；52 版 keep/cached-restore/selfheal 实验代码整体丢弃（备份 F:\work\IME\langbar-52-backup\），基线回 6457b3c 叠最小修复；保留 AppContainer 日志回退+打包 gram 固定（7d566d8）；用户真机确认"可以了"+四步往返截图全过；本地已提交未推送未发版；遗留=UWP CreateProcess err=15623 起 daemon 失败未修）；上一=`52-交接-2026-11-06-语言栏便笺图标与打包.md`（便笺双进程/双线程致摘项空窗+cached restore 顶掉仍在项+UWP CreateProcess err=15623 致 buttons=0；改焦点切换不摘项、仅补挂未注册、线程退出清引用、still-on-bar 跳过 restore + _all_in_package 漏 gram 固定 + 盘符可移植约定；其中代码实验已弃、gram 固定与日志回退由 53 收编入库存活）；上一=`51-交接-2026-11-06-代码评审与加固.md`（**/code-review max --fix 对未推送四提交全管线评审：10 角度并发+逐项验证+补漏，15 项发现全修——**最高危=非对象 JSON（[]/5）让 jsoncpp get/isMember 抛 LogicError、daemon 启动即崩（三处解析补 isObject 守卫，可执行实证）；desync 测试曾对真用户词典跑真引擎、11-05 23:14 实证发生过 LevelDB RepairDB（修=MOQI_USER_DATA_DIR 重定向接缝+ctest 注入临时目录+未设即拒跑，隔离已实证真词典 mtime 未动）；明文密码迁移不清 json（迁移后立即重写抹掉）；downloadClip/deleteClip 补出站总闸**；测试质量（几何零尺寸断言空转实化/cloud_config 去真机依赖=egressRootOverride 接缝/dispatch 去 4 组重复）；清理（错误文案导出常量+字节锁/路径助手合一/流水账注释删/指针提交拆分 680d6a4+b3a6079）；门=ctest 10/10（cloud 66/dispatch 29）+双架构零警告；**遗留：RimeCore/main 其它 jsoncpp 加载器同款非对象抛异常模式待全仓扫**；仍未推送未发版**）；上一=`50-交接-2026-11-05-单元测试补齐与ctest接线.md`（**单元测试 197→310 断言（49 待办的测试加厚首批落地）：cloud_config 59（DaemonCloudConfig 六入口 rootOverride 接缝+DPAPI 回环+明文密码迁移+出站总闸+零网络校验路径）/候选窗几何 21×双架构（inputRectScore+工作区夹取抽出 InputRectScore.h/CandidateClamp.h 纯函数化）/菜单分发 33（模式开关/越界号/主题段上界/竖排回横排 perRowRaw 兜底/222 冲突）；**ctest 三缺陷=moqi-daemon 缺 enable_testing（此前 add_test 全空转、"ctest 绿"实为直跑 exe）/JSONCPP_TESTS 错名（正名 JSONCPP_WITH_TESTS，曾把 jsoncpp 自带 3 测试挂进套件）/desync 测试漏设 g_daemonBackendDir 引擎必初始化失败**，修复后 ctest 10/10 绿（desync 首次真跑 1.7s 过）；x64+x86 全量零警告；四仓只本地 commit（libIME2 58c8b25/moqi-daemon ba8d9ff/moqi-im-windows a600f04+文档仓）**未推送未发版**等用户验收；观察项=testConnection 无锁读 cfg_/detached 线程退出窗口/isLocalCommandId 与 handleCommand 段内未映射号语义差**）；上一=`49-交接-2026-11-05-真机终验与全仓提交.md`（**用户真机终验双过：Word 快打 1. ✓ + 便笺/桌面切换图标 ✓（bug#20/#21/#22 全部关闭）；三步门后四仓提交=moqi-daemon `69b1868`（原生直通+DigitPassthrough 纯函数+digit 14/proto_framing 15 断言+帧协议 16MB 上限+菜单文案 golden）、libIME2 `1db8209`（AddItem 自愈+HRESULT 上抛+clearLangBarButtons 断引用环）、moqi-im-windows `3254858`（按钮注册表进程级+图标自持+心跳日志+protocol 34）、文档仓五份交接+bug 盘点（47）+全维测评（48）；40 格 suite-v3：d1 base native 94.30 逐位复现=排序零回归，baseline-v2.0.0-std 已落盘为发版门新锚；20 轮焦点切换句柄零增长；待办=推送+tag v2.0.0 CI 五档+测试加厚（活代码 25752 行 vs 测试约 4% 覆盖，下一批候选=MenuCore 命令分支/CloudConfig xorMask/buildLocalBehaviorPatch/inputRect 几何）**）；上一=`46-交接-2026-11-05-代码通读自查.md`（**用户定向"通读活代码找缺陷"：当日改动逐行自查修掉 3 个真缺陷——①tryNativeDigitPassthrough 用滞后一拍的 keyComposing_，空格刚上屏仍 true→"打完中文紧跟数字"被误判组字→数字走 IME 代插→bug#20 在中文后起列表场景复活，修=直通与旧兜底块都现查 currentState（smoke_cn_digit 6/6 过）；②语言栏按钮表挪进 TextService 后成引用环（按钮持 ComPtr<TextService>）→线程退出整图永不析构每线程漏一份，修=clearLangBarButtons 于 onDeactivate 统一清两级表；③nativeDigitPassthroughPending_ 滞留误放行加固。另 bug#21 根因修正：问题机日志实证同秒 addButton 成对出现=每 Client 一套注册表重复 AddItem、windows-mode-icon 固定 GUID 被 msctf 互相顶掉、resetTextServiceState 断线即 RemoveItem 全部按钮，真修=注册表进程级唯一+Client 不再持有/摘除按钮；全测试门绿+装机 18:42+冒烟 4/4+6/6**）；上一=`45-交接-2026-11-05-Word丢句点彻底修复.md`（**bug#20 第三次修复=真修好：本机装 Word 2016 真机复现（快打 `1. 2. 3.` 只剩 `. . `），根因=数字与句点都由 IME 经 ITfInsertAtSelection 编辑会话代插、Word 自动编号/格式转换窗口期静默丢弃这类会话（微软/谷歌数字根本不碰 IME 故免疫）；修法=daemon `tryNativeDigitPassthrough` 无组字/无修饰键/非 T9 时数字与"紧跟直通数字"的句点直接 returnValue=0 交应用原生插入，两阶段 pending 一致，T9 方案自动关闭；验收=Word 18 格全 PASS 且与微软拼音逐格一致 + 记事本冒烟 4/4**）；上一=`44-交接-2026-11-05-语言栏图标丢失根治.md`（**bug#21 中英图标反复消失根治：根因=图标原由进程级 static 缓存持有、Client::onDeactivate 调 clearIconCache→DestroyIcon，同进程仍存活的按钮拿到悬空句柄、GetIcon 的 CopyImage 返回 NULL，且 setIconFile 只在路径变化时重载→进程内不可逆、每切焦点复现（"只有一个显示/重启也没用"全对得上）；修法=图标改按钮自持 ownedIcon_ + 删缓存 + 无图标时重试加载/保留旧图标/记日志 + AddItem 返回码上抛与陈旧项自愈 + daemon 图标目录按"真有 ico"判定**）；上一=`42-交接-2026-11-05-跨提交上下文PoC.md`（**跨提交上下文 PoC 全指标过线：万象 context_reorder.lua 移植件（data-cont-poc）F Δ_ctx +79.8 / M 混拼 +85.1、两轮逐位一致；librime 原生 commit 历史通道 +7.4 已分离（contextual_suggestions 关掉归零）；守卫 d1/d5 零回归 d3 噪声带内；延迟优化后 +0.3~0.6ms 贴线待真机；三坑修复=user_table 白名单（混拼 33→94.7）/LevelDb pool/X11 键码 0xFF0D；待用户拍板进 Step5 产品化（prebuild 补丁）**）；上一=`41-交接-2026-11-05-LLM词库扩容试点.md`（**LLM 扩词库试点 NO-GO：DeepSeek 流水线优秀（thinking disabled 66 批 48s/29532 tokens/零幻觉损伤）但杠杆饱和——d3 考卷词典覆盖 1534/1611（frost+v1），缺口 77 个全是新闻专名；四臂 A/B/C/D 全部 ±0.35 噪声带；零语料 LLM 词条 w=2000 无害（可复用）；d3 剩余缺口=排序+碰撞→转跨提交上下文（37-计划）**）；上一=`40-交接-2026-11-04-万象词库对比.md`（**万象词库预研关闭：作者自有词库实况（jichu 149 万条/CC-BY-4.0/dict-nightly 持续发）+ 12 格 A/B 实测万象词库全面落败（d3 −10.5~−12.2、d1 −1.8~−3.0、d5 −1.35~−5.08，wx/es 双 gram 语境一致）；机理=他家清理掉功能词组合（moqi_bigram 只收 44.4%）+ 频次直出无人工校频；权重恒比 3.1 排除标定混杂；词库不换，单册增量合入走 prebuild**）；上一=`39-交接-2026-11-04-五包通用引擎.md`（**五包通用引擎：x86 daemon + 单份 rime.dll + x86/x64 双薄 DLL；32/64 位 Windows 同一个包；32/64 记事本实测；daemon 84MB；五包 22:23-22:33**）；上一=`38-交接-2026-11-04-单引擎架构与雾凇兼容.md`（**架构收敛：放弃 64 位进程内引擎，单 C++ daemon 承接 32/64/UWP；用户目录=%APPDATA%\Moqi\Rime；雾凇整包按官方三步实测可用（17 bin/双拼切换）；audit 28/28；A+B 瘦身每包 -4.52MB；五包 18:40-18:48**）；上一=`37-计划-跨提交上下文-2026-11-05.md`（**明日开工执行清单**：跨提交上下文 PoC——万象 context_reorder.lua 原件在 F:\work\IME\ms-anatomy\refs\，Step0 冻结确认→Step1 读透→Step2 eval 接线→Step3 测 Δ_ctx→Step4 延迟/守卫→Step5 产品化；验收 Δ_ctx>0、延迟≤0.5ms、d1/d3/d5/d7 零回归；含本轮全部资料/工具/踩坑清单）；结果=`36-报告-续打对标-2026-11-04.md`（**F/M/T 三模**：F 可达项微软 **Δ_ctx +22.9（CI 15.7~30.7）**、M 混拼 **+11.3**（对照 0）、墨奇两模均 **0**（F 可达 27/59 仍不上浮）；T 首字母邻键错型两家 0/59 可达、不可纠正；数据/脚本/60 轮结果归档 bench 仓 `cont/`（64a150c）；M 纯首字母硬靶词可达性极低（MS 0/59），需 M2 语料）；方案=`35-方案-续打对标测试方案-2026-11-04.md`（A/C/B 拆学习vs可见上文、reset 干净门、4 轮交叉、cont_pairs_v2 129 项；§十一多场景 F/M/J/T、§十二尼泊尔读音缺陷）；长期路线=`30-方案-完全离线对标微软拼音-2026-11-02.md`（阶段 1 已写"跨提交上下文第一优先级"定案）；`34-交接-2026-11-04.md`（**微软四件套解剖 v0**：动态词频 1~2 次选中翻序写 IH.dat、自造词=修正驱动非频率（UDL）、错句零学习、跨提交调频无/极弱；34 锚点数字作废）；`33-审查-Go替换对照-2026-11-04.md`（代码审查修 8 P0+一批 P1；audit 24/24 + webdav 6/6；五包 2.0.0 重打）；`31-交接-2026-11-03.md`（Go 退休收尾 + 2.0.0）；`28-交接-2026-11-02.md`（5b/5c 架构）；`29-交接-2026-11-02.md`（方向定案）；`27-交接-2026-11-02.md`（语言栏三根因+契约测试；5a Daemon 当家）。主线回归入口=准确性/纠正/基于上屏字的候选调整（用户 11-02 定向）；长句续研=`25-报告-长句前缀稳定性-2026-11-01.md`**；
> 交接文档按日期递增（03-交接-2026-10-18.md 有目标/技术手段/环境坑的完整版），
> 最新结论以日期最大的为准；每个实验或修复完成后必须回写当日交接，
> 实验明细追加到 `moqi-ime/report/2026-10-16-baseline.md`。本文只定原则、目标和路线。

## 项目是什么

墨奇输入法（Windows TSF 中文拼音输入法），fork 自 gaboolic 的开源实现：

```
TSF 前端 moqi-im-windows (C++) ──x64──> 进程内引擎 librime (rime.dll)
                                └─x86──> MoqiDaemon.exe --serve（管道 RPC，C++）
                                         └→ rime.dll + plugins/librime-octagram
数据：moqi-ime/input_methods/rime（rime-frost 子模块，GPL-3.0，不直接改）
```

（2026-11-03 起 Go 后端 MoqiIME.exe 已退休：运行链与安装包都不再带它；
`moqi-ime` 仓库只剩词库/数据构建工具（rime-prebuild）与历史代码。）

四个产品/工具 git 仓库，origin=jidzhang（我们的 fork），upstream=原作者。
例外（2026-10-20）：libIME2 原来 origin 直指 gaboolic（无写权限），已 fork 出
jidzhang/libIME2 作 origin，原地址保留为 upstream（用于跟上游同步）。
许可证归属见各仓库 NOTICE.md。

**根目录本身是一个私有文档仓**（`jidzhang/MoqiIME-docs`）：交接文档 `0X-*.md` +
`AGENTS.md` + `bug-list.txt` 等。四个子仓库与 `eval-workspace/`（约 17GB 素材）都在
`.gitignore` 里排除。**改完交接文档/本文件要提交推送**，否则只存在本地。

## 目标

**真实打字场景 top-1 准确率达到 70%。**
"真实打字场景" = d3 混合连打（前词全拼 + 后词首字母，一次空格上屏）。
当前 67.05（2026-11-11，prod 栈 ime，**冻结考卷读音口径**——考卷按键改为 LLM 审读
定版 sidecar 后基线重锚，d5 同批 +1.85（错音句修复兑现）；与 v1.6.0 时代的 67.90
不可跨比（考卷换卷）。锚文件 `eval-workspace/baseline-frozen-2.0.1.txt`，
历史基线见 `eval-workspace/baseline-v2.0.0-std.txt`/`baseline-v1.6.0.txt`）。
**2026-11-23 现值 69.65（1393/2000，静态口径，产品栈 suite-product，距 70% 差 0.35）**，
权威锚表在 `eval-workspace/EVAL-ENTRY.md` 第〇节；与上面的 67.05 口径不同不可直比。
汉语拼音逻辑上可能到不了 70%，
**穷尽手段后可停**，不硬凑数字。

## 总体原则（硬约束，违反即返工）

1. **优先级：算法第一 > 词库 > gram**。据测评结果可调，但改算法前必须慎重：
   先显微镜复现（少量输入看候选），再 2000 词对 A/B，守卫维度（d1/d3/d5）零回归才采纳。
   慎重 ≠ 保守：算法质量是核心价值，好算法要经得住各种场景考验——
   遇到新场景（错字/混合/极端输入）先建测评维度，再动算法。
2. **简拼不死磕**：d6 整句简拼按"可用即搁置"；简拼优化不得拖累全拼输入。
3. **一切以测量为准**：修 bug 先写复现，加功能先定成功标准，改完必须验证。
   主观判断（"这个词应该排第一"）不算证据；**没实测的部分必须在文档里标明"推断"，
   不得与实测混写**。
4. **不逐词打补丁**：用户反馈个例（如 diam→地安门）时，先分析算法决策机制，
   找一般化修法，而不是调两个词的优先级。
5. **数据与素材一律放项目内**（eval-workspace/），禁用 %TEMP%（会被清理工具删除）。
6. **上游文件不直接改**：rime-frost 子模块的产品级数据改动走
   `moqi-ime/cmd/rime-prebuild` 打包期补丁（幂等，有先例：简拼补丁、Shift_R 对齐）。
7. **快速测试修正阶段不频繁提交推送**：攒一批按主题分 commit，不带多余署名。
   **提交时机 = 用户实机验证通过之后**；提交前把三个仓库 + 子模块的 `status` 全查一遍，
   确认没把 `eval-workspace` 的调试产物/临时脚本带进去。
   **证明有效才提交（2026-11-13 用户强化）**：无法表明工作有益就不提交——
   实机验证必须证明改动**有益**（修掉实证缺陷、或指标可证提升），"零回归/没变坏"
   不等于有效；未证明有益的实验代码、探针工具一律留在工作区，不入库不推送。
   用户对某批提交的批准不豁免本条；拿不准就列选项问，不要积极提交推送。
8. **有歧义列出选项让用户选**，不要静默选一个；有更简单的方案主动提。
9. **每个实验/修复完成即回写文档**（03-交接 + report 运行日志），这是交接给
   全天候 agent 的前提——文档滞后等于工作丢失。
10. **子模块先看分支再改**：`libIME2` 等子模块可能停在 detached HEAD，在那里 commit
   会游离于 master 之外（外层只记 SHA，从 `git status` 看不出）。改之前跑
   `git branch --show-current`，输出为空就先 `checkout master`；发现游离提交用
   `merge --ff-only` 接回分支，不要 `reset`。
11. **输入延迟先分环境还是代码**：先看生产慢日志（`RIME slow`，阈值 30ms）和同时段
    系统资源，再决定是否动引擎。判据：① 修饰键（Ctrl/Shift/Alt/Backspace）也慢
    → 调度/缺页/锁等待，不是算法；② 慢键与客户端 init/close 聚集 → 客户端 churn；
    ③ 慢键与 CPU/内存低谷重合 → 资源争抢。本机只有 4 vCPU/8GB，ZCode 这类 Electron
    程序一开就是 45 进程/7GB，先排查它，别急着改 librime。
12. **界面细节优先简单可维护**：能用普通 GDI 一次画完的，不引入分层窗口/自绘引擎/
    额外依赖；用户对观感的要求是"干净、不刺眼"，不是像素级特效。候选窗口四角统一
    按直角处理（2026-10-21 定案）。
13. **提交三步门（2026-10-24 用户定，每次 commit 前依次过，全绿才提交）**：
    ① **保守 code-review**：逐行看 diff。重点=行为变化面、资源配对（句柄/GDI/
    COM 引用/锁/文件）、并发与重入、编码转义、边界条件；无关改动拆出去单独提交；
    有疑点就降级为"待查"而不是放行。
    ② **simplify**：自查一遍能否更简单——删冗余分支、合并重复逻辑、注释只留
    约束性说明（为什么这么做），删掉讲"我改了什么"的注释。
    ③ **核心逻辑门**（按改动面选最小够用的，不是每次全跑）：
    - Go 后端：`go build` + `go test ./...`（对照存量失败清单，无新增失败即可）；
    - TSF DLL / libIME2：x64 与 x86 全量编译零错误、零新增警告；
    - 触碰输入/组字/候选路径：显微镜 dump 抽查（常用输入与改前逐位一致）
      + suite 守卫格（d1/d3，阈值按测评纪律）；
    - 资源/生命周期类：对应压测工具出数（如 eval-workspace/mem-audit/stress2）；
    - 评测纯工具改动：跑一次已知答案的用例即可。
    review 与门的结论随实验一起回写当日交接。此门与"用户实机验证通过才提交"
    （快速测试修正阶段纪律）叠加生效：先过门，再等验证，最后提交。
    **发版门＝十分钟轻门（2026-10-24 用户定，全矩阵太重轻易不敢跑）**：
    ① 守卫三格 d1/d3/d5 只跑 prod 臂（约 5 分钟）；② bench 白盒
    zhihu120+words234 单臂 gram-on（约 3 分钟）；③ 静默装+首键冒烟（约 2 分钟）。
    对比对象＝上一发版存的基线快照（发版时把轻门输出存 `baseline-vX.Y.Z`，
    下次 diff，退步即挡）。40 格全矩阵降级为"重大改动/出现疑点/大版本"才跑。
15. **词库价值观（2026-11-11 用户定案，垃圾话自检后立）**：文言与白话积累是资产
    主体，速朽热词必然过气——垃圾词（错字变体/过气梗/粗口及婉辞变体）**可打出=兼容，
    不得压过同码规范词=不推广**；已主流化词（人民日报级）豁免。处置走 rime-prebuild
    `patchDemoteJunk`（word+code 双匹配幂等清单），扩展须附同码压制证据；三个坑
    （婉辞变体打地鼠须家族整批压、单字组词再生管不住、无规范词的码=码即此意）
    与标准全文见 69-交接 §九。

14. **脚本与工具零机器路径（2026-11-07 用户定，可参与性前提）**：活脚本/
    工具/文档不得出现机器专属绝对路径——VS 定位走 `librime\vcvars-detect.bat`
    （vswhere 探测任意版本），第三方工具（protoc 等）走环境变量+用户缓存+
    FetchContent 兜底，eval 工具由 exe 所在位置或 `$BASH_SOURCE`/`__file__`
    推导根目录（google-input-tools 等素材仓=项目根的兄弟仓）。例外：安装
    目录约定（`C:\Program Files (x86)\MoqiIM`）与 vendored 第三方依赖树不
    改；历史交接文档不回写。遗留：eval/cmd/probe-{autopen,autopen2,
    calibrate,jianpin} 四个十月的调试遗物仍含 Z: 死路径（待拍板删除）。

## 路线（按优先级）

1. **d3 → 70% 主线**
   - 词库：补高频口语 bigram（gold 词对 24.2% 在词典中完全缺失：是的/的是/的人…，
     权重公式 min(2.2×语料频次, 30000) 已验证），走 prebuild 打包期合入。
   - gram：essay-bgw 已就位，可试自训域适配 gram（subs/news 语料）。
   - 算法：句子候选 quality 公式定档（sentence_quality_boost 扫参，门已留好；
     10-26 实证罚分 -4/-12 在 d5 上无差异，d3 边际效应待干净口径复扫）。
2. **容错层（正式待办，用户 2026-10-18 确认）**：换位类错字 top-1 仅 23%
   （无错字 89.8%）。换位纠错边已实现并进产品（librime
   `translator/enable_transpose`，credibility −8 收编 T 23.4→51.6，prod yaml 已开）；
   漏字边与门控方案实测否决，不再跟进。A/B 工具 `eval-workspace/probe-typo.exe`。
3. **体验**：**体验三线定序（2026-11-11 用户拍板，68-计划）：先学习白盒化（userdb 定档+自造词）→ 联想攻坚（体验不好可弃，判据在 68 §四）→ 设置界面三件+README 对齐+词库导入。**~~首切延迟~~（2026-10-20 已解决：librime 消除 melt_eng/radical_pinyin
   schema 循环依赖 + 启动器启动即预热后端；用户实测"几乎没有卡的感觉"）。
   ~~`filterKeyDown 27.6ms/键` 口径~~ → 2026-10-21 定案：旧探针提交空格时没走
   `filterKeyDown`，旧数全部作废；实测后端 **0.40ms/键**，主因是 DLL 每 RPC 的
   2ms 轮询（每键 4 次 RPC ≈ **11.4ms**）。DLL 已改 overlapped 事件读
   （≈ **0.73ms/键**），**2026-10-21 09:41 实机装包验证通过并已提交**；证据见
   `05-交接-2026-10-20.md` 第八节、`moqi-ime/report/2026-10-16-baseline.md` 十二~十五节。
   候选体验（2026-10-21）：默认总候选 **7**、每行 **9** 不变（`defaultStyle().CandidateCount`、
   `candidateCount()` 兜底）；候选窗口四角改 **直角**（去掉 `CreateRoundRectRgn`/`FrameRgn`，
   整块 `FillRect` + `FrameRect`），**不做分层窗口抗锯齿圆角**——用户明确"简单好维护就行"。
   首候选高亮四边贴边（2026-10-21 定案）：行首贴左边、右侧停在 1/2 候选间距中点、
   首行/末行贴上下边、单列也贴；候选默认 7、每行 9。
   **数字/小数点直通**（2026-10-21）：无组字时数字键直接上屏，紧跟数字的 `.` 上半角点
   （对齐微软拼音，用户实报"按了 4. 光标停在 . 上面"）；组字中数字仍选候选；
   T9 数字九宫格除外（数字是输入）。实现见
   `moqi-ime/input_methods/rime/patches/moqi_plain_number.lua`（打包期补丁，
   不直接改 rime-frost 子模块）。
   **以词定字 `[` `]` 保留**（2026-11-05 用户确认）：组字中 `[` 取当前候选
   首字、`]` 取末字（候选为单字时直接上屏）——替代用户"打词再删"的工作流，
   有真实价值（fama+`[`→砝）；因此组字中 `[` `]` **不是**顶屏标点，想打全角
   【】先空格提交再打（非组字时 `[`→【 走 punctuator 正常路径）。翻页键现状
   = `-`/`=`/PgUp/PgDn（, . [ ] 翻页绑定在 default.yaml 全为注释态），
   用户"只留 -=/PgUp/PgDn 翻页"的诉求即现状，无需改动。
4. **杂项**：音形模式误入 bug；moqi-ime 存量失败测试（基线即挂，非阻塞）。
   语法模型（gram）：内置 7MB 小 gram 实测无提效，**已从安装包移除**；
   只保留 essay-bgw（196.8MB）——full 包内置 + 独立下载；20MB 档尚无合格候选。
   **gram 放置与验证规则（2026-10-23 用户定死，别再反复）**：
   - gram 文件放**安装目录**（`{app}\moqi-ime\input_methods\rime\data\`）或用户目录
     （`%APPDATA%\Moqi\Rime\`）都行，`grammar_model=auto`（默认）自动选两者中
     ≥64MB 的最大 `.gram`。**放安装目录就能启用，这条路是好的**（10-23 三次装包
     glog 铁证 `use grammar: zh-hans-t-essay-bgw`）。
   - 验证 gram 是否加载的唯一口径：`MoqiIM/Log/rime-daemon.*.INFO.*.log` 里
     `use grammar: <名字>`；候选上的 `*` 标记只是 debug 参考。
     （2026-11-06 起 glog 基名按进程角色区分：daemon 引擎 = rime-daemon，
     TSF 进程内引擎 = rime-tsf；旧名 Rime.Moqi/Rime.MoqiIM 的文件
     三天后被 glog 自动清理。）
   - **覆盖安装会清空 `{app}\moqi-ime`，放安装目录的 gram 会丢——装新包后
     要重装 full 包或把 gram 拷回**；用户目录的 gram 不受影响。
   - **abbrev_sentences 已移除（2026-10-23 方案 A，用户拍板）**：混合输入组句
     把真人混合首选率打到 29.7%（去掉 64.8%，gram 本体保留只差 0.9）；
     代价 d3 65.9→59.4。full=gram 开+组句关；标准/lite 无 gram 不变。
     如需为长句人群恢复须改 `local_behavior.go`（无配置开关）。
   - 实验工具里控制 gram 开关必须走 `local_behavior.json`
     （`{"grammar_model":"off"}`，放 APPDATA 重定向后的 `Moqi\` 目录），
     **不要手写 `rime_frost.custom.yaml`**——没有 managed 标记的该文件会被
     产品正确地拒绝覆盖，开关被架空、实验两组跑成一样的（10-23 踩坑）。
5. **五笔拼音混输（待办，暂缓；用户 2026-10-23 明确"现在先不做"）**：
   现状 = 方案切换（托盘「输入方案」）+ 五笔方案内 `z` 临时拼音，
   不是同组字混输；拼音方案不认五笔码。开工需新增混输 schema
   （五笔+拼音双翻译器 + 消歧策略）并先建测评维度。
   细节见 `14-交接-2026-10-23.md` 第四节待办第 4 条。

## 日常操作速查

```powershell
# 一键出安装包（Go 后端 + TSF 前端 + 词库预编译 + Inno）
moqi-im-windows\scripts\_all_in_package.ps1
# 产物 moqi-im-windows\installer\dist\moqi-im-windows-setup.exe
```

```bash
# 测评（迭代档约 5 分钟；口径详见 eval-workspace/SUITE.md）
cd <项目根>/eval-workspace && ./suite-v2.sh            # 发版档全矩阵(脚本已相对化)
./run-cell.sh <维度> <off|on> <native|ime> <full|jianpin>  # 单格
./dump-all.exe <pinyin>...    # 显微镜：候选全页
./probe-typo.exe 2000 2000    # 容错维度
```

- 测评每格**必须全新用户目录**（用户词典跨格污染会假提升）；后台跑格的
  停止必须杀**进程树**（bash 循环 + exe），TaskStop 外层壳杀不死内层循环，
  且 rime.dll 非并发安全——并发跑格会互相污染出假数据（10-26 实证）。
- **白盒考卷读音口径（2026-11-11 冻结定版，替代旧"现算对齐"口径）**：考卷按键以 **LLM 审读定版的黄金读音 sidecar 为唯一权威**（`eval-workspace/readings/zhihu3466.final.tsv` + `mining-burst.final.tsv`；bench 仓 `corpus/*.pin.tsv`），运行期 `eval.ReadingsOverride` 整条命中即跳过一切现算；suite-v2/v3/run-cell 全部带 `--requireFrozen`，缺一条拒跑。pypinyin/词表现算（phrase-pinyin-data 最长匹配 + 单字回退 + 6 条纠错）只许生成 sidecar 初稿和调试，**不许出数**——多音字现算错音实证 76+37 处（情态得 děi、都 dōu、地 de、分词吞并"目的/打的/参与"、尼泊尔/堰塞共识错音等）。新语料入评测必须走 freeze-readings 工具链（freeze→LLM 审读→audit 0 ERROR→定版），见 69-交接 §四。
  **变体读音原则（2026-11-11 用户自证"堰塞体 sai"后定案）**：标准音与口语主流在
  字母层分歧的著名两读词（堰塞体 sai/se、说服 shuo/shui、荨麻疹 xun/qian、落下风 la/luo），
  产品词典必须双收（frost 范式=两读同权重；缺口走 moqi_colloquial 打包补丁），
  评测 gold 按**主流读音**出卷、不按字典标准音——按标准音出卷测的是不存在的用户。
  审计清单见 eval-workspace/readings/variant-audit-2026-11-11.md。
- **产品配置变更必须同步白盒 prod yaml**（10-26 事故）：abbrev_sentences 产品
  10-23 已移除但 suite 脚本残留"开"，dll 换代后该键首次生效，d3 假摔 8 点。
  基线快照 `eval-workspace/baseline-v1.6.0.txt` 为下次发版门 diff 锚。
- 改 librime 后：`librime/rebuild-librime2.bat` 重编 rime.dll，
  拷到 `moqi-ime/input_methods/rime/rime.dll` 与 `eval-workspace/rime.dll`。
- MSVC 编译必须走 .bat（Git Bash 误解析参数）；GitHub 走代理 127.0.0.1:7890。
- **测试工具与素材与项目同住（2026-11-08 用户改定，F:\work 作废——那是
  另一台机器的习惯）**：黑盒测试工具/结果归 `blackbox\`（gitignore，
  与 eval-workspace 同级并列），白盒与持久测评素材归 eval-workspace，
  性能插桩档案归 `blackbox\perf\`。不再使用项目外的 F:\work；Z:\ 共享盘
  禁用照旧（提权进程看不到它，实测），提权操作的源文件先拷项目内再 RunAs。
- **jsoncpp 配置文件取值纪律（2026-11-06 定）**：读用户可手改的 JSON
  （cloud_clipboard/appearance/local_behavior/scheme_set/ai_config/
  network_egress/MoqiLauncher 等）一律走 RimeCore.h 的
  `jsonBoolOf/jsonStringOf/jsonIntOf/jsonMemberOf`——裸 get/operator[]
  在非对象容器上抛 LogicError，裸 asBool/asInt 对错型值也抛
  （实证矩阵见 51-交接§八）；协议侧已有 catch 装甲不在此列。
- 更多环境坑（热用户目录、DLOG、heredoc 转义、共享盘 filemode）见
  03-交接文档第七节，动环境前先读。

### git 提交与推送（2026-10-20 定稿）

```bash
git -C moqi-im-windows status --short          # 三个仓库 + 子模块都要看
git -C moqi-im-windows/libIME2 status -sb      # 必须显示 master，不能是 detached
git -C moqi-ime status --short

git -C moqi-im-windows         -c http.proxy=http://127.0.0.1:7890 push origin main
git -C moqi-im-windows/libIME2 -c http.proxy=http://127.0.0.1:7890 push origin master
git -C moqi-ime                -c http.proxy=http://127.0.0.1:7890 push origin main
git -C librime        -c http.proxy=http://127.0.0.1:7890 push origin master
# 交接文档仓（就在项目根目录）：
git -c http.proxy=http://127.0.0.1:7890 push origin main
```

- 三个仓库的跟踪分支都是 `origin/*`（自己的 fork），所以裸 `git push` 也安全；
  但推送**必须带代理**，否则连不上 GitHub。
- 跟上游同步要显式：`git fetch upstream && git merge upstream/main`——
  裸 `git pull` 拉的是自己的 fork，不会自动跟随上游。
- 子模块地址若改动（例如换成 fork），要**单独 commit 外层 `.gitmodules`**，
  否则别人 clone 后 `submodule update` 取不到记录的那个 SHA。
- **谁改谁负责**：`git log origin/<分支>..HEAD` 有输出 = 有未推提交，那这个仓
  必须在自己账号下；纯第三方依赖（libuv / Inno 译文 / librime deps /
  rime-frost）保持指原作者，不要无脑 fork（fork 了就得背同步成本）。
  **jsoncpp 例外（2026-12-04 用户拍板）**：已改指用户自己的优化 fork
  `jidzhang/jsoncpp`（性能+持续优化+狗食验证三理由，见 85 号交接）——
  这是用户自己的仓，同步成本归用户，不适用上一条。
  发布出二进制（如 rime.dll）时，**构建它的源码必须先推到可访问的远端**。
