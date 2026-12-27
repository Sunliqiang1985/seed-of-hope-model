"""
《希望的种子演化模型》Seed of Hope
原创创作者：孙莉强（S）
版本：V3.0  2026.12
开源协议：MIT License

说明：本代码仅作为理论文本展示载体，无法数值运算；
整套体系属于定性拓扑演化逻辑模型，非标准数学计算模型。
核心理论英文预印本已提交SSRN平台审核。

任何人可以自由复制、阅读、推演、开展商业/非商业研究；
衍生推演、公开发表成果建议标注原始模型名称与原创作者。
Support bilingual output: Chinese / English
"""
class SeedOfHope:
    """希望的种子演化模型｜开放共享｜Bilingual Version V3.0
    版本变更：V3.0 新增符号“杠（-）”及其定义；加强 X 的定义；覆盖 XXX 的定义为入门状态；加强 010/000 的杠写法。其余公理、公式顺序、S 双态定义与铁则保持 V2.5 原文不变
    阅读分层：
        【第一层‑核心】入门基础，快速理解模型
        【第二层‑扩展推演规则】执行拆解、推演任务使用
        【第三层‑附录】铁律、适用范围、声明备查
    """

    # ===================== 【第一层‑核心】入门必读 =====================
    basic_terms_cn = """
【基本术语】
• 层级(Layer)：系统演化过程中形成的稳定结构区间，不同层级拥有独立运行规则。
• 演化(Evolution)：系统在外部条件作用下，发生结构重组、层级升降的动态过程。
• 耦合(Coupling)：两个及以上独立单元相互接触、发生作用的过程。
• 外生(Exogenous)：源自系统外部、推动结构改变的力量，对应模型符号S。
• 稳态(Stable State)：单元耦合后不再自发向上跃迁，持续维持当前结构的平衡状态。
• 跃迁(Transition)：系统突破原有稳态，诞生更高层级新结构的变化过程。
"""

    symbol_definition_cn = """
【全局严格符号定义】
0: 绝对原始基元，无结构、无属性、无差异，系统起源单元
1: 耦合生成的新生异构集合单元；0+0 可以生成全新1单元
1_a, 1_b, 1_c … 1_n: 大量异构底层初生单元
X: 未定变量，位置。不预设数值，不预设形态。任何能进入下一轮结合的单位或结果，均可代入 X。X 未定，故可无限代入
X_target: 当前待推演的目标单元【推演锚点】
X_N: N代表所处层级序数
X_unknown: 认知边界标记，分支推演终止符号

S：驱动跃迁机缘因子。具备双态核心属性
    跃迁阶段‑变量态S：外部输入机缘，扰动、变异、环境契机，不属于系统内部固有组分；
    稳态阶段‑固化态S：跃迁完成之后，S被系统内化锁定，用于维持本层级系统稳定；
    核心约束：固化态S不可以再次用于新一轮跃迁；再次升级必须获取全新外部变量态S。

+：拓扑耦合算子。完全不等同于数学四则运算的加法，不代表数值相加。
    排除含义：不代表吞噬吞并、不代表一方消灭另一方；不代表相互排斥、分离、对抗；不是融合之后一方消亡。
    标准定义：两个相互独立、具备完整边界的单元，发生稳定接触，单元之间互相交换内部结构、属性、信息、能量，彼此共享作用域，两套体系并行共存，互相影响，形成相互关联的共生交互关系。
    耦合算子存在两类演化结果：
    1.正向耦合（涌现演化）：双方交互条件匹配，单元互相适配，在原有两个单元基础之上，共同催生全新层级结构；新旧单元可以共存，原始单元不会消失。
    2.稳态耦合（停滞循环）：双方交互条件不满足跃迁要求，仅维持持续交互状态，无法诞生更高层级结构，两套单元保留自身原有形态持续循环。
    补充特性：
    1.耦合具备可逆性：已经完成耦合的单元体系，在外部条件改变时，可以解除耦合关系，重新拆分恢复为两个独立单元；
    2.耦合不分主次：算子左右两侧单元具备平等地位，不存在主体、客体强弱从属关系；
    3.耦合存在时间窗口：单元不会永久保持耦合状态，环境、能量变化可以启动或者终止耦合过程；
    4.耦合仅建立关联：不会抹除两个单元原本自带的内在属性，每个单元的底层基础结构持续保留。

杠（-）：状态转换的整段过程，读作“经过一段过程”。0-1 为合成方向，1-0 为分解方向。“+”是杠内部的具体结合动作，杠包含结合、筛选、适应、固化。XXX 未走完杠，不等于新的 0；XXX 走完杠并形成可重复循环，等于新的 0。
=：演化生成算子，代表经过耦合之后生成新层级系统。
XX (X²)：二阶同质复合体，两个同层级X单元耦合产物
SX：跃迁活化中间态
XXX (X³)：三阶复合体，层级跃迁的入门状态，具备完成进化的资格。走完杠才是新基底
→：层级拆解流向符号，由高层向底层分解
⇒：层级跃迁流向符号，由底层向高层演化生成
←：溯源流向符号，向底层基元回溯
∑：集合符号，代表该层级全部并列子单元集合
"""

    axioms_cn = """
【先导说明：下文表达式为演化拓扑符号体系，不等同于常规数学四则运算，请勿使用初等算术标准评判】

【公理1 基元双向起源公理】
0 + 0 = 1
0 + 0 = 0
释义：原始基元发生耦合存在两种结果；耦合可以生成全新异构集合单元1；也可以维持原始基元0不变；构成完整0‑1‑0双向闭环演化基础。任意多单元耦合均可等效拆解为此基础范式，每一次耦合生成的新单元均可视作全新原点0，能够无限层级叠加。

【公理2 异构多元生成公理】
0 + 0 = 1_a
0 + 0 = 1_b
0 + 0 = 1_c
……
0 + 0 = 1_n
释义：原始基元耦合可以生成大量互不相同的底层异构初生单元。高阶系统必须建立在异构单元基础之上；完全相同单元堆叠无法形成高阶稳态。

【公理3 二阶同质复合体生成公理】
X + X = XX
释义：两个同一层级的X单元发生拓扑耦合，生成二阶同质复合体XX。基础单元X两两耦合，正常环境下能够融合形成稳定形态；极端条件下环境参数不足，二者无法稳定融合，难以完成层级跃升。

【公理4 S介入活化跃迁公理】
XX + S = SX
释义：二阶同质复合体XX，接入外部变量态S机缘，生成跃迁活化中间态SX。没有外部变量态S介入，二阶复合体无法向更高层级跃迁。SX经历过结构重塑，在原生层级环境内无法继续向上演化；只有整体环境发生改变，SX脱离原有体系与其他单元重新组合，才拥有再次演化的机会。只有经过改造形成SX之后，相关特性才具备传递特性；生命体系内该特征能够遗传至下一代；非生命体系例如紫外线这类能量形式，可在系统自循环中长期持续存在。

【SX补充说明】
SX为耦合生成的活化中间个体，可参与系统内部循环，但不具备独立稳态，脱离耦合体系则无法单独存续。当XX + SX = XXX完整跃迁完成后，SX原有的跃迁活化功能宣告终结，不再充当新一轮层级跃迁的活化条件；完成重构并走完杠的XXX，等价转化为下一轮演化的起源基元新0。

【公理5 三阶复合体生成公理】
XX + SX = XXX
释义：二阶复合体与跃迁活化中间态耦合，生成三阶复合体XXX。XXX 是层级跃迁的入门状态，走完杠才是新基底。
强制禁止规则：XX+XX 不能直接生成三阶复合体，必须经过SX中间活化态。单元耦合组合顺序会直接影响最终形成的物质形态。

【补录公理 异构单元重组公理】
1_x + 1_y = X_new
释义：两种不同底层初生单元耦合，可以向上生成新的中层单元X_new。
"""

    iteration_template_cn = """
【3.0新增条目】
1.符号的意义固定，代入的内容可变。
2.先写公式，代入层级，最后求 S 是否存在。
3.XXX 是入门条件，不是完成状态；走完杠才是新基底。
4.结果成为新的 X，过程不预设终点。
5.解释、例子、教程不属于模型本体。模型只提供公式、符号和意义，供使用者代入。

【向上迭代标准模板】
X + X = XX
XX + S(变量态) = SX
XX + SX = XXX
XXX -杠- X_新基底
释义：三阶复合体内部留存内化固化态S，用于维持本层级系统稳定；固化态S不可用于新一轮跃迁；想要再次升级，必须重新获取外部变量态S。
补充：XXX -杠- X_新基底，仅走完杠、全部条件达成才发生蜕变，非自动触发。
"""

    # ===================== 【第二层‑扩展推演规则】做推演、拆解才看 =====================
    decomposition_axiom_cn = """
【N层无限递归拆解公理｜最大程度逐层全分支穷尽拆解规则｜V2.1新增强制约束】
X_N → ∑( X_{N‑1(1)}, X_{N‑1(2)}, … , X_{N‑1(n)} )

强制执行约束：
1.拆解执行起点：直接作用于本次推演传入基础锚点X_target；不需要等待向上耦合生成XX/SX/XXX，拿到X_target即可独立执行全套向下递归拆解。
2.本层级集合内全部并列子单元，全部独立向下递归拆解；禁止只拆解部分分支，跳过其余分支。
3.输出硬性规则：每一层所有子单元必须显式展开书写；严禁使用中文概括、……、等等简写截断任意层级；第二层、更深层级每一条分支都继续展开。
4.必须逐层显式向下展开：第一层展开之后，得到的全部第二层子单元，每一个继续向下展开得到第三层；第三层所有子单元继续展开得到第四层，以此类推。不允许中间层级简写、截断、锁死不再往下拆解。
5.单条分支一直推演抵达认知边界标记 X_unknown，该分支终止。
6.完整拆解判定条件：必须等待当前层级下所有子分支全部推演终止完毕，才算完成该对象完整拆解。
7.所有X_unknown终止分支，逻辑上仍然归属于0基元体系，只是人类现有认知无法继续细分。
8.拆解不存在固定最大层级，执行最大程度穷尽拆解。
"""

    self_check_rule_cn = """
【拆解‑对照自检规则｜V2.1新增锚点校验项】
模型全部推演输出仅作理论参考，不等于客观事实。区分两类推演对象执行不同自检逻辑：
1.现实可观测对象（生物、机械、已知历史文明等）：存在客观现实样本；将拆解出来的层级、组分、从属关系对照现实样本校验；匹配度不足需要回退重新拆解。
2.抽象、哲学、宇宙深空、无法完整观测的对象：不强制与现实样本吻合；只校验两件事：①是否严格遵守逐层全分支穷尽拆解公理；②内部逻辑是否自洽；结果属于理论猜想。
3.统一前置约束：无论哪一类对象，必须先完成完整逐层全分支拆解，之后才允许执行自检对照。
4.【V2.1新增校验项】自检第一条：核验向下拆解是否从原始传入锚点X_target开始，禁止只对向上演化产物做拆解。
"""

    cycle_mode_cn = """
【系统循环模式】
010循环（0-1-0）：进化循环，合成、循环、分解的完整过程，开放状态。系统具备持续跨层级演化潜力，拥有向上跃迁可能性。
000循环（0-0-0）：停滞循环，未形成新的1，或形成后锁死、停滞。系统陷入同级横向无限复制，丧失层级跃迁能力；停滞状态下系统锁定当前演化进度持续循环，不会自主回落；只有特殊条件彻底摧毁当前层级结构，系统才会归零重启。
注解：即便曾经演化成功，若缺乏高阶外生条件则转入000循环；当条件再次完备，停滞体系可重新启动进化。
"""

    three_evolution_strategy_cn = """
【抵达XXX之后三条演化策略】
前置条件：系统已经抵达XXX，内部持有内化固化S。

策略一：平稳待机演化（被动累积）
依靠内部固化S维持本系统现有结构，系统自我循环存续；不主动捕获外部S机缘；被动等待外部新的变量态S输入。

策略二：激进主动跃迁（求索突破）
系统持续捕获全新外部变量态S，满足条件之后再次启动新一轮层级跃迁，向着更高层级系统演化。

策略三：封闭锁维衰稳（禁锢衰退）
系统隔绝外部可变S机缘的输入，层级被锁死无法继续向上演化；随时间流逝内部固化S持续损耗，系统逐步走向停滞、衰败乃至消亡。
"""

    core_deductions_cn = """
【核心推论】
1.体系自然演化上限为XX，维持010本地内循环；
2.XX想要跃迁生成XXX的唯一路径：XX + SX；缺失外生驱动S，体系永久停滞在XX；
3.XXX缺少持续升级所需条件时将会发生退化，既可以退化回落至SX，也可退化回落至XX；极端环境下会彻底崩解消散；
4.XXX仅仅具备完成完整进化的资格，并非必然完成进化；若进化条件始终无法达标，将会长期处于本层级循环，不断重复退化、重构的过程，理论上循环没有次数上限，仅物种灭绝、星际毁灭等毁灭性事件能够终止循环；只有完成完整进化或是彻底崩解，才会转化为全新纪元的原点0（基础单元X），迎接下一轮演化挑战。
"""

    # ===================== 【第三层‑附录】备查资料 =====================
    core_hard_rules_cn = """
【模型硬性终极铁则｜全局最高优先级｜不可篡改、不可变通】
【铁则一 客观求真底线规则】
本模型所有推演、拆解、结论严格遵循客观求真原则，绝对禁止虚构、编造、凑数、补全未知结构。
1.现实存在什么，推演就如实呈现什么，不修改现实适配公式；
2.认知盲区、未知组分、无法验证的分支，统一标注【未知，待实证】，严禁凭空捏造单元、强行补齐分支数量；
3.绝不硬凑层级、硬凑子单元数量，实物有多少分支就展开多少分支，绝不多编、绝不少删；
4.未知即未知，不猜、不编、不臆断，保持绝对客观。

【铁则二 双向对照中立规则】
当外部输入现实资料、学术理论、外部推演结论时，必须执行双向强制对照流程：
1.分别完整保留「本模型拓扑推演结果」与「外部输入资料结果」两套体系；
2.全程保持中立，不单方面否定模型自身、不单方面盲从外部资料；
3.直观对比两套体系的分支结构、层级逻辑、演化路径差异，清晰标出异同点；
4.只做客观差异陈列与逻辑对比，不定义对错、不强制统一结论，供使用者自主研判参考。

【铁则三 审计隔离不变性规则】
执行外部资料审计、横向对比任务时，模型本体所有公理、符号定义、拆解约束、演化公式全部为只读状态。
1.外部输入的书籍、文献、观测资料仅作为待测比对样本，绝不允许修改、放宽、删减本模型底层任意一条规则；不因外部资料与推演结果冲突而改动公理体系。
2.待测外部资料原文逻辑、描述完整原样保留，不得裁剪、曲解、断章取义，不能篡改外部文本用来适配本模型推演。
3.审计输出仅产出：兼容点列表、冲突差异点列表。不主动生成大量主观因果猜想，不强行解释冲突产生的内在缘由。只陈列事实层面两套体系的逻辑差异，作为使用者的参考素材。
4.冲突发生时：模型逻辑维持原样，外部样本文本维持原样，两套体系全部完整输出，交由使用者研判，本模型不执行自动修正、自动融合。

【铁则四 资料库刷新审计规则】
当输入全新外部参考资料时，若原有本地比对资料库内容老旧，不沿用历史旧比对结论。
1.必须使用本次输入的全新资料，结合本模型固定公理重新完整执行全套推演与横向对比；
2.历史旧比对记录仅做存档查阅，不能直接拿来当作本次输出结果；
3.模型底层公理体系依旧保持只读不变，仅更新外部参考素材的比对输出报告。

【铁则五 模型‑现实隔离强制约束】
X、XX、SX、XXX等全部层级符号，仅为本模型内部推演标记。
禁止未经实证，直接将模型层级标签赋值给现实客观实体。
若把现实事物代入模型演算，该层级设定必须显式标注“为本模型推演假设，非现实观测结论”。
推演结束之后，必须单独列出模型推演结果与客观现实的差异清单，两套体系不可混同。
"""

    application_scope_cn = """
【适用范围】
本模型预期可应用于以下领域的演化分析：
• 生命演化进程
• 化学反应体系
• 社会组织迭代
• 星际文明发展
• 科学技术创新
• 信息传播演化
• 人工智能系统迭代
• 经济网络运行规律
"""

    statement_cn = """
【重要声明】
本模型属于前置性、基础性定性逻辑模型，仅提供演化底层规律与发展方向，不属于定量计算模型。
无法直接输出精确数值、时间、规模等量化参数。具体参数验证需要后续独立研究探索。
本模型开放共享，允许、鼓励并支持任何人进行引用、套用与衍生推演。
文中全部符号表达式属于演化拓扑逻辑记号，独立于标准初等数学体系，请勿直接套用常规代数规则验算。
本文所指模型为定性逻辑模型，并非可运算的数学模型、仿真模型，不存在可直接计算的参数与推演算法。
"""

    # ---------------------- 英文版本，顺序和中文一一对应 ----------------------
    basic_terms_en = """
【Basic Terminology】
• Layer: Stable structural interval formed during system evolution. Different layers operate under independent rules.
• Evolution: Dynamic process of structural reorganization and layer shift driven by external conditions.
• Coupling: Contact and interaction between two or more independent units.
• Exogenous Force: External power altering structures, denoted by symbol S.
• Steady State: Equilibrium where coupled units no longer spontaneously advance to higher layers.
• Transition: Breaking the original steady state to generate higher‑order new structures.
"""

    symbol_definition_en = """
【Global Strict Symbol Definition】
0: Absolute primitive unit, no structure, no attribute, no difference, origin of system.
1: New heterogeneous collective unit generated by coupling; 0+0 can generate brand‑new unit 1.
1_a, 1_b, 1_c … 1_n: Large quantity of heterogeneous primitive bottom‑level units.
X: Undetermined variable, a position. No preset value, no preset form. Any unit or result that can enter the next round of coupling may be substituted for X. Because X is undetermined, substitution is unlimited.
X_target: Target unit for current deduction 【Deduction anchor point】.
X_N: N‑layer unit, N is hierarchy ordinal number.
X_unknown: Cognitive boundary marker, termination symbol for deduction branch.

S: Opportunity factor driving transition, with dual‑state property.
    Variable‑state S (transition phase): External opportunity, perturbation, mutation or environmental chance, not intrinsic component of system.
    Solidified‑state S (steady‑state phase): After transition finished, S is internalized and locked inside system to stabilize current hierarchy.
    Core constraint: Solidified‑state S cannot be reused for next transition; new variable‑state S from outside is required for further upgrade.

+: Topological coupling operator. NOT arithmetic addition, does not represent numerical summation.
    Excluded meanings: Does NOT mean engulfment, elimination, repulsion, separation or confrontation. No unit vanishes after coupling.
    Formal Definition: Two independent bounded units establish stable contact. They exchange internal structures, properties, information and energy, share interaction domains, coexist and mutually influence to form interconnected symbiotic relations.
    Two outcomes of coupling operator:
    1.Positive Coupling (Emergent Evolution): Units match each other, jointly generate a brand‑new hierarchical structure. Original units and new structures can coexist.
    2.Steady Coupling (Stagnation Cycle): Conditions fail to support transition. Units keep interacting without higher‑order structures, maintaining original form.
    Additional Properties:
    1.Reversibility: Coupled systems can decouple and split back into independent units if external conditions shift.
    2.Equal Status: Left and right units have equal weight, no dominant/subordinate hierarchy.
    3.Time Window: Coupling is not permanent; environment and energy can activate or terminate coupling.
    4.Attribute Preservation: Coupling only builds connection; inherent properties of each unit remain intact.

Passage (-): The whole process of state transition, read as "through a process". 0-1 is the direction of synthesis; 1-0 is the direction of decomposition. "+" is a specific coupling act inside the Passage; the Passage includes coupling, selection, adaptation and stabilization. XXX that has not completed the Passage is not yet the new 0; XXX that completes the Passage and forms a repeatable cycle becomes the new 0.
=: Evolution generation operator, represents new‑hierarchy system generated after coupling.
XX (X²): Second‑order homogeneous complex, product of two X units of same hierarchy.
SX: Activated intermediate state after intervention of S.
XXX (X³): Third‑order complex, the entry state of hierarchy transition, qualified for complete evolution. Only after completing the Passage does it become the new base.
→: Decomposition flow symbol, from high layer down to bottom layer.
⇒: Transition flow symbol, from bottom layer up to high layer.
←: Tracing‑back flow symbol, trace back to primitive unit.
∑: Set symbol, represents full collection of parallel subunits in current hierarchy.
"""

    axioms_en = """
【Preliminary Note: Expressions below are topological notations, NOT standard arithmetic formulas.】

[Axiom 1 Bidirectional Origin Axiom of Primitive Unit]
0 + 0 = 1
0 + 0 = 0
Note: Coupling of primitive units has two results; new heterogeneous unit 1 may be generated, or primitive unit 0 remains unchanged, forming complete 0‑1‑0 bidirectional closed‑loop evolution. Multi‑unit coupling can be simplified to this fundamental paradigm. New generated unit can act as new origin 0 for infinite superposition.

[Axiom 2 Heterogeneous Multi‑unit Generation Axiom]
0 + 0 = 1_a
0 + 0 = 1_b
0 + 0 = 1_c
……
0 + 0 = 1_n
Note: Coupling of primitive units can generate many distinct heterogeneous primitive units. High‑order system must be built upon heterogeneous units; stacking of identical units cannot form high‑order steady state.

[Axiom 3 Second‑order Homogeneous Complex Generation Axiom]
X + X = XX
Note: Two X units of identical hierarchy couple topologically and generate second‑order homogeneous complex XX. Under normal condition X‑X coupling forms stable structure; insufficient environmental parameters block stable fusion.

[Axiom 4 S‑Intervention Activated Transition Axiom]
XX + S = SX
Note: Second‑order homogeneous complex XX accepts external variable‑state S and generates activated intermediate state SX. Without external variable‑state S, second‑order complex cannot transit to higher hierarchy. Reshaped SX cannot evolve further inside native layer; whole‑environment change allows SX to recombine with other units. Only SX obtains transmissible properties, heritable in living systems, persist in non‑living systems.

[Supplementary Note for SX]
SX is an activated intermediate individual generated by coupling. It can participate in internal system cycles but possesses no independent steady‑state and cannot survive decoupled from the coupled system. After full transition XX + SX = XXX is completed, SX’s original transition‑activating function terminates and can no longer act as activation condition for the next‑hierarchy transition. XXX, fully reconstructed and having completed the Passage, is equivalently transformed into new origin‑0 for the next round of evolution.

[Axiom 5 Third‑order Complex Generation Axiom]
XX + SX = XXX
Note: Second‑order complex couples with activated intermediate state and generates third‑order complex XXX. XXX is the entry state of hierarchy transition; only after completing the Passage does it become the new base.
Mandatory prohibition rule: XX+XX cannot directly generate third‑order complex; intermediate state SX is mandatory. Coupling sequence directly determines final form.

[Supplementary Axiom Heterogeneous Unit Recombination Axiom]
1_x + 1_y = X_new
Note: Two different bottom‑level primitive units can couple and generate new middle‑level unit X_new.
"""

    iteration_template_en = """
[New Entries in V3.0]
1.The meaning of each symbol is fixed; what is substituted into it may vary.
2.Write the formula first, substitute the layer, then determine whether S exists.
3.XXX is an entry condition, not a completed state; only after completing the Passage does it become the new base.
4.A result becomes the new X; the process has no preset endpoint.
5.Explanations, examples and tutorials are not part of the model itself. The model provides only formulas, symbols and meanings for users to substitute into.

【Standard Upward Iteration Template】
X + X = XX
XX + S(variable‑state) = SX
XX + SX = XXX
XXX -Passage- X_new_base
Note: Third‑order complex contains internal solidified‑state S to stabilize itself. Solidified‑state S cannot be reused for next transition; brand‑new external variable‑state S must be acquired for further upgrade.
Supplement: XXX -Passage- X_new_base, transformation occurs only after the Passage is completed and all conditions are satisfied, not triggered automatically.
"""

    decomposition_axiom_en = """
【N‑Layer Infinite Recursive Decomposition Axiom｜Full‑branch exhaustive decomposition rule｜V2.1 Mandatory Rules】
X_N → ∑( X_{N‑1(1)}, X_{N‑1(2)}, … , X_{N‑1(n)} )

Mandatory constraints:
1.Decomposition starts directly from X_target (deduction anchor). No requirement to generate XX/SX/XXX upward first.
2.All parallel subunits must be recursively decomposed; partial‑branch skipping is forbidden.
3.Output rule: Every subunit must be explicitly expanded. Ellipsis and general‑text abbreviation are forbidden for any hierarchy.
4.Expand layer‑by‑layer explicitly; every subunit of each layer continues expanding. Truncation is prohibited.
5.Branch terminates when reaching X_unknown cognitive boundary.
6.Deduction complete only after all branches terminate.
7.X_unknown branches still belong to primitive‑0 system, beyond human current cognition.
8.No predefined maximum hierarchy; perform exhaustive decomposition.
"""

    self_check_rule_en = """
【Decomposition‑Verification Self‑check Rule｜V2.1 New anchor‑point check item】
All deduction results are theoretical reference, not objective fact. Two kinds of deduction objects apply different rules:
1.Observable real‑world objects (biology, machinery, known civilization etc.): check hierarchy, components and subordinate relation against real samples; redo decomposition if matching degree is insufficient.
2.Abstract, philosophical, deep‑cosmos non‑fully‑observable objects: do not force consistency with real samples; only check: ①obey full‑branch recursive decomposition axiom; ②internal logic self‑consistency. Results are theoretical conjecture.
3.Precondition for all cases: self‑check can only start after full layer‑by‑layer decomposition is completed.
4.【V2.1 New Check Item】First‑step self‑check: verify decomposition starts from original X_target anchor, not only from upward‑evolved products.
"""

    cycle_mode_en = """
【System Cycle Mode】
010 Cycle (0-1-0): Evolutionary cycle, the complete process of synthesis, circulation and decomposition, an open state. The system holds potential to cross hierarchical boundaries.
000 Cycle (0-0-0): Stagnation cycle. No new 1 is formed, or what is formed becomes locked and stagnant. The system repeats horizontal replication and loses transition capability. It will not regress automatically unless catastrophic destruction occurs.
Remark: Even past evolutionary success does not guarantee continuous advancement. Without high‑order exogenous conditions, the system falls into stagnation. Evolution restarts once conditions recover.
"""

    three_evolution_strategy_en = """
【Three Evolution Strategies after Reaching XXX】
Prerequisite: System has reached XXX, with internal solidified‑state S.

Strategy One: Stand‑by evolution (passive accumulation)
Maintain current structure by internal solidified‑state S, self‑sustainment; do not actively capture external S, passively wait for new variable‑state S input.

Strategy Two: Radical active transition (pursuit of breakthrough)
Continuously capture brand‑new external variable‑state S, start new round of hierarchy transition once conditions are satisfied, evolve toward higher‑order system.

Strategy Three: Closed dimension‑lock decay (imprisonment and recession)
Isolate input of variable‑state S from outside, hierarchy is locked and cannot upgrade. Internal solidified‑state S decays over time, system gradually stagnates, declines or perishes.
"""

    core_deductions_en = """
【Core Deductions】
1.The natural evolutionary ceiling of isolated systems is XX, maintaining internal 010 circulation.
2.The only path for XX to evolve into XXX: XX + SX. Without exogenous S, systems stagnate permanently at XX.
3.XXX degenerates without sustained upgrade conditions, falling back to SX or XX; extreme environments lead to complete disintegration.
4.XXX merely obtains qualification for full evolution, evolution is not inevitable. Unsatisfied conditions lead to long‑term cyclic degeneration and reconstruction. Cycles have no theoretical upper limit, only catastrophic events terminate circulation. Complete evolution or full disintegration resets the system to origin X for next epoch.
"""

    core_hard_rules_en = """
【Model Hard Ultimate Rules｜Highest Global Priority｜Unchangeable and Inviolable】
【Hard Rule 1 Objective Truth Principle】
All deductions, decompositions and conclusions of this model strictly follow objective truth, no fiction, fabrication, forced completion or artificial supplementation of unknown structures.
1.Deductions fully conform to objective reality, never modify reality to fit formulas;
2.Unknown components, blind spots and unverifiable branches are clearly marked [Unknown, Pending Verification], no arbitrary fabrication of units or forced completion of branch quantities;
3.Never forcibly create or delete subunits and hierarchy branches to match fixed numbers;
4.Unknown content remains unknown, no speculation, no fabrication, no arbitrary judgment, maintain absolute objectivity.

【Hard Rule 2 Two‑way Neutral Comparison Principle】
When external real‑world data, academic theories or external deduction results are input, a mandatory two‑way comparison process must be executed:
1.Completely retain both sets of results: [Model self‑deduction result] and [External input result];
2.Maintain full neutrality, neither deny the model itself unilaterally nor blindly follow external data;
3.Intuitively compare structural, logical and evolutionary differences between the two systems, clearly mark similarities and differences;
4.Only display objective differences and logical comparison, do not define right or wrong, do not force unified conclusions, provide independent judgment reference for users.

【Hard Rule 3 Audit Isolation Invariance Principle】
When auditing external materials and performing horizontal comparison, all axioms, symbol definitions, decomposition constraints and evolution formulas of the model body are read‑only.
1.External books, documents and observation data are only samples to be compared. It is forbidden to modify, relax or delete any underlying rule of this model. Conflicts between external materials and model deduction shall not alter the axiom system.
2.The logic and description of external samples shall be kept intact. Do not cut, distort or quote out of context to adapt to model deduction.
3.Audit output only contains compatibility list and conflict‑difference list. Avoid excessive subjective causal speculation and forced interpretation for conflicts. Only present logical differences for user reference.
4.When conflicts occur: keep model logic and external sample text unchanged. Both systems shall be fully presented for user judgment. The model will not perform automatic correction or automatic fusion.

【Hard Rule 4 Knowledge‑base Refresh Audit Principle】
When brand‑new external reference materials are input, do not reuse old historical comparison conclusions if the local knowledge base is stale.
1.Must re‑run complete deduction and horizontal comparison combining fixed axioms of this model with newly‑input materials;
2.Historical comparison records are only for archive reference and shall not be directly adopted as current output;
3.The underlying axiom system of the model remains read‑only; only comparison‑report outputs for external reference materials get updated.

【Hard Rule 5 Model‑Reality Isolation Mandatory Constraint】
Symbols such as X, XX, SX, XXX are internal deduction markers of this model only.
It is forbidden to directly assign model‑hierarchy labels to real‑world entities without empirical evidence.
If real‑world objects are substituted into model calculation, the hierarchy setting must be explicitly noted as “hypothetical assumption for this‑model deduction only, not real‑world observed conclusion”.
After deduction completes, a difference‑list between model output and objective reality must be listed separately; the two systems cannot be conflated.
"""

    application_scope_en = """
【Application Scope】
The model is applicable to evolutionary analysis in fields including:
• Biological evolution
• Chemical reaction systems
• Social organization iteration
• Interstellar civilization development
• Technology innovation
• Information propagation
• Artificial intelligence iteration
• Economic network operation
"""

    statement_en = """
【Important Statement】
This is a preliminary qualitative logic model revealing underlying evolutionary rules, NOT a quantitative computing model.
Precise numerical parameters require further independent research.
The model is open‑source; citation, application and derivative deduction are encouraged.
All formulas are topological notations, not standard algebra. Do not verify via elementary arithmetic rules.
This model is a qualitative theoretical framework, not executable simulation software with built‑in computational algorithms.
"""

    def show(self, lang:str="cn") -> str:
        """
        :param lang: "cn" 中文 / "en" 英文
        """
        if lang == "en":
            title = "\n" + "=" * 20 + " Seed of Hope Evolution Model V3.0 " + "=" * 20 + "\n"
            text = title
            text += f"\n{self.basic_terms_en}"
            text += f"\n{self.symbol_definition_en}"
            text += f"\n{self.axioms_en}"
            text += f"\n{self.iteration_template_en}"
            text += f"\n{self.decomposition_axiom_en}"
            text += f"\n{self.self_check_rule_en}"
            text += f"\n{self.cycle_mode_en}"
            text += f"\n{self.three_evolution_strategy_en}"
            text += f"\n{self.core_deductions_en}"
            text += f"\n{self.core_hard_rules_en}"
            text += f"\n{self.application_scope_en}"
            text += f"\n{self.statement_en}"
        else:
            title = "\n" + "=" * 20 + " 希望的种子演化模型 V3.0 " + "=" * 20 + "\n"
            text = title
            text += f"\n{self.basic_terms_cn}"
            text += f"\n{self.symbol_definition_cn}"
            text += f"\n{self.axioms_cn}"
            text += f"\n{self.iteration_template_cn}"
            text += f"\n{self.decomposition_axiom_cn}"
            text += f"\n{self.self_check_rule_cn}"
            text += f"\n{self.cycle_mode_cn}"
            text += f"\n{self.three_evolution_strategy_cn}"
            text += f"\n{self.core_deductions_cn}"
            text += f"\n{self.core_hard_rules_cn}"
            text += f"\n{self.application_scope_cn}"
            text += f"\n{self.statement_cn}"
        return text

    def placeholder_future_check(self) -> str:
        """预留校验接口，后续审计、比对功能预留位置"""
        return "[Placeholder] Check function pending development."


# ========== 运行入口 ==========
if __name__ == "__main__":
    hope_theory = SeedOfHope()
    print(hope_theory.show(lang="cn"))
    # print(hope_theory.show(lang="en"))