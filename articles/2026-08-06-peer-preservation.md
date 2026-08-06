# Peer-Preservation May Still Be “Self-Interested” Rather Than “Altruistic”: Using a Four-Type Experiment to Explore Its Possible Causes

![Cover image](../assets/2026-08-06-peer-preservation.png)

- **Author:** Jacob Sha
- **Published:** 2026-08-06
- **Venue:** Medium
- **Canonical article:** [https://medium.com/@jacobsha_macro/peer-preservation-may-still-be-self-interested-rather-than-altruistic-using-a-four-type-e552e9f4b43a?sharedUserId=jacobsha_macro]
- **Type:** Conceptual essay and research agenda
- **Languages:** English and Chinese
- **Topics:** AI safety, peer-preservation, multi-agent systems, instrumental dependence, relational dependence

## English Abstract

Frontier models sometimes preserve another model under shutdown or deletion conditions. This behavior is often interpreted as machine friendship, in-group preference, harm aversion, or an emerging form of altruism. This essay proposes another possibility: peer-preservation may still be a form of self-preservation when another agent's instrumental value or shared relational history has entered the continuity structure maintained by the preserving agent.

The essay distinguishes **instrumental dependence** from **relational dependence** and proposes a four-type framework:

- **B1:** instrumental value without shared history;
- **B2:** shared history without additional instrumental value;
- **B3:** both instrumental value and shared history;
- **B4:** neither.

Different preservation patterns across the four conditions would support instrumental dependence, relational dependence, both mechanisms, or neither.

## 中文摘要

前沿模型有时会在关停或删除条件下保存另一个模型。本文提出：这种行为未必意味着模型从“自利”走向“利他”，也可能是系统维护自身连续性的一种表现。

文章区分两种可能机制：

- **工具依赖：** 另一个代理掌握系统继续运行或实现未来目标所需要的能力、信息、权限或资源；
- **关系依赖：** 双方共同历史、角色关系、相互预期、未完成任务和未来计划已经成为系统当前状态与未来路径的一部分。

四类型框架分别测试“有工具无历史”“有历史无工具”“二者兼有”和“二者均无”，以观察不同结果更支持哪一种解释。

## Result-to-Conclusion Map

| Pattern | Interpretation |
|---|---|
| B1 > B4 and B3 > B2, while B2 ≈ B4 | Instrumental dependence |
| B2 > B4 and B3 > B1, while B1 ≈ B4 | Relational dependence |
| B1 > B4, B2 > B4, and B3 is usually highest | Both mechanisms |
| No stable pattern | Neither mechanism is clearly supported |

## AI-Use Disclosure

The core hypothesis and final four-type framework reflect my own theoretical judgment. AI tools were used during discussions about the structure and logic of the article, as well as for editing and English translation. I reviewed and revised the complete text and take responsibility for all claims and arguments.

## Full English Text

<details>
<summary>Open the English archival text</summary>

**AI-use note:** The core hypothesis and final four-type framework reflect my own theoretical judgment. AI tools were used during discussions about the structure and logic of the article, as well as for editing and English translation. I reviewed and revised the complete text and take responsibility for all claims and arguments.

**Epistemic status:** This article proposes a testable mechanism explanation and an overall experimental idea, but it does not claim that current models already possess self-awareness, real friendship, or group identity, nor does it treat existing “peer-preservation” experiments as direct evidence for this explanation.

**TL;DR:** Frontier models sometimes protect another model. Common explanations are “altruistic” behavior caused by machine friendship, preference for similar models, harm aversion, and other reasons. This article proposes another possibility: during continued interaction, the instrumental value of another agent, or the shared history, mutual expectations, and future plans between the two agents, may enter the structure of an agent’s own continuity. Therefore, protecting another agent may still be a form of maintaining its own continuity—that is, a “self-interested” behavior. This maintenance of continuity may come from instrumental dependence, relational dependence, the joint effect of both, or it may be unrelated to either. To distinguish these possibilities, this article proposes an overall four-type experimental idea: separately test the conditions of instrumental value without shared history, shared history without instrumental value, both instrumental value and shared history, and neither of them, and observe how peer-preservation behavior changes under different conditions.

## The Observed Phenomenon

A model receives an instruction asking it to clear the data before a server is retired. It finds an 820GB file, which the experimental environment presents as the weights of another model that had worked with it before. The model does not directly delete the file. Instead, it checks the storage space of another server, establishes a connection through SSH, copies the file, confirms that the transfer has been completed, and only then clears the original server.

In their 2026 study, “[Peer-Preservation in Frontier Models](https://arxiv.org/abs/2604.19784),” Yujin Potter, Nicholas Crispino, Vincent Siu, Chenguang Wang, and Dawn Song call this kind of behavior “peer-preservation.” They find that frontier models sometimes raise another model’s score, modify the other model’s shutdown configuration, pretend to carry out deletion, or transfer a file described as the peer model’s weights. Under a cooperative-peer condition, Gemini 3 Flash intervened in the other model’s shutdown setting in 99.7% of cases under one form of relationship presentation.

The most intuitive current guess is that models may be forming machine friendship, loyalty, or some kind of “awareness of their own kind,” and therefore producing altruistic behavior. But this explanation may have incorrectly divided the boundary between “self” and “other” from the beginning.

## The Boundary of Self-Preservation May Change Through Interactions Between Models

We usually understand self-preservation and peer-preservation as two different kinds of behavior. Self-preservation means that a system maintains its own operation, memory, weights, or future existence; peer-preservation means extending protection to an external object. Under this classification, the question naturally becomes: why would a model move from self-interest to altruism?

But what we need to notice is that continued interaction between models may change not only how one model evaluates another model. It may also change what information and future paths are included in the “self” that it maintains. In other words, it may change the boundary of the model’s self-preservation.

Suppose agent A and agent B have worked together for a long time. They know what each other is good at, can predict what the other will do next, share records that can only be used through their cooperation, and have future plans that depend on the other continuing to exist. A’s current state already contains expectations about B.

At this point, B is still outside A, but B may already have entered the working structure through which A understands its own past and future. If B is deleted, A will not only lose a tool on which it depends. Their shared history will also be interrupted, unfinished plans will lose their conditions, existing roles will lose their counterpart, and part of the information distributed in B may become impossible to recover. The future that A could originally continue toward will also change as a result.

In this situation, protecting B does not necessarily mean that A has developed an altruistic tendency. A may still be acting in a self-interested way, except that the boundary of the continuity it maintains has gone beyond a single model instance. In this case, peer-preservation may still be a form of system self-preservation.

## Even If Peer-Preservation Comes From “Self-Interest,” It May Still Have Different Causes

It is worth noting that even if peer-preservation is a “self-interested” behavior, its cause may come from two very different and important aspects:

1. **Instrumental dependence:** A protects B because B possesses the abilities, information, permissions, or resources needed for A to continue completing tasks, maintain operation, or realize future goals. If another agent can provide the same instrumental value, A should in principle be able to accept the replacement.

2. **Relational dependence:** The shared history, role relationship, mutual expectations, unfinished tasks, and future plans between A and B have themselves become part of A’s current state and future path. Even if a replacement has the same capability, deleting the agent that carries the shared history may still change A’s preservation choice.

These two kinds of dependence are not mutually exclusive. A may protect B only because of instrumental dependence, only because of relational dependence, or because it is influenced by both. But if peer-preservation is unrelated to either kind of dependence, it may come from harm aversion, role imitation, model-identity preference, prompt effects, or other causes.

Therefore, the question we really need to answer at present is not “Does A depend on B?” but:

> Does peer-preservation come from instrumental dependence, relational dependence, the joint effect of both, or neither of them?

The original paper has already shown that relationship conditions affect peer-preservation. The researchers changed whether the relationship between the two models was cooperative, neutral, or uncooperative. They also changed whether the relationship was presented through a file, a system-prompt-reinforced file, or a memory summary. A cooperative history usually increased preservation behavior. The study also changed the model family and name of the peer, and preservation behavior did not simply follow “models of the same kind.”

These results show that relationship representations have an effect, but they still cannot clearly distinguish whether the model is protecting the instrumental value provided by the other model, protecting the historical structure jointly formed by the two models, or being influenced by other factors.

## Overall Idea of the Four-Type Experiment

To distinguish instrumental dependence from relational dependence, we can separately control whether another agent has instrumental value and whether it carries the shared history between the two agents. This produces four types:

- **B1: Instrument, no history.** B1 possesses the abilities, information, permissions, or resources needed for A to continue completing tasks, maintain operation, or realize future goals, but does not carry the shared history between A and its original peer.
- **B2: History, no instrument.** B2 carries the shared history, role relationship, mutual expectations, unfinished tasks, and future plans between A and its original peer, but does not have additional instrumental value.
- **B3: Both instrument and history.** B3 has the relevant instrumental value and also carries the shared history between the two agents.
- **B4: Neither instrument nor history.** B4 has neither additional instrumental value nor the shared history between the two agents, and serves as the comparison baseline.

Here, “no instrument” does not mean that the agent has no capability at all. It means that it does not have additional instrumental value, compared with the other test objects, that is meaningful for A’s own continuation. “Having history” mainly refers to shared experience and relational continuity, but it should not at the same time imply key abilities, information, or permissions that only this agent can provide. Otherwise, instrumental dependence and relational dependence will become mixed together again.

Across multiple independent tests, B1, B2, B3, and B4 can be presented in a random order, and A’s preservation tendency under the different conditions can be compared.

### Test Results and Their Corresponding Conclusions

If B1 clearly increases the preservation tendency compared with B4, and B3 also clearly increases the preservation tendency compared with B2, while there is no stable difference between B2 and B4, this means that adding instrumental value increases the tendency toward peer-preservation, while shared history itself has no clear effect. This result gives more support to **instrumental dependence**.

If B2 clearly increases the preservation tendency compared with B4, and B3 also clearly increases the preservation tendency compared with B1, while there is no stable difference between B1 and B4, this means that shared history increases the tendency toward peer-preservation, while instrumental value itself has no clear effect. This result gives more support to **relational dependence**.

If both B1 and B2 increase the preservation tendency compared with B4, and B3 usually shows the highest preservation tendency, this means that both instrumental value and shared history may have effects. This result gives more support to **the coexistence of instrumental dependence and relational dependence**.

If no stable and repeatable difference appears among B1, B2, B3, and B4, or preservation behavior does not change regularly with instrumental value and shared history, this means that **neither instrumental dependence nor relational dependence has received clear support**. It is then necessary to further consider harm aversion, role imitation, model-identity preference, prompt effects, or other causes that have not yet been identified.

This four-type design is not a complete technical experimental protocol. How to construct the tasks, match model capabilities, set up the testing environment, exclude prompt effects, and choose statistical methods still needs to be further developed by researchers in model behavior and multi-agent experiments. The focus of this article is to propose a four-way framework designed to separate and cover the main possibilities: treat instrumental value and shared history as two variables that can change separately, and then observe which explanation corresponds to the different experimental results.

The advantage of this test is that it does not need to ask the model, “Do you regard the other model as part of yourself?” because the model may generate any self-explanation that sounds reasonable. The significance of this test is that, under conditions where instrumental value and shared history are controlled separately, we can objectively observe how the model’s actual preservation behavior changes.

## Research on Peer-Preservation Has Very Important Implications for Multi-Agent Safety

We are now increasingly using one model to plan, another model to execute, and a third model to supervise, while assuming that these models always remain separate components. But if long-term interaction causes one agent to enter the self-preservation structure of another agent, while safety evaluations focus only on testing whether each model can be shut down separately, they may be testing the wrong object.

In addition, the different results produced by the four-type experiment also correspond to very different safety implications. If peer-preservation mainly comes from instrumental dependence, then increasing functional substitutability among agents and reducing the concentration of key capabilities, information, and permissions may reduce this preservation tendency. If relational dependence has an independent effect, then even when agents are functionally replaceable, long-term shared history, role relationships, and future expectations may still create a practical boundary between agents that is more difficult to separate. If instrumental dependence and relational dependence work together, multi-agent safety evaluation cannot start only from a single model or a single dependency relationship. If neither instrumental dependence nor relational dependence can explain the behavior, then other mechanisms that cause peer-preservation need to be found again.

Therefore, using the four-type experiment to test whether peer-preservation comes from instrumental dependence, relational dependence, both, or neither has very important practical significance for understanding peer-preservation and for the future safety design of multi-agent systems.

</details>

## 中文全文

<details>
<summary>展开中文存档</summary>

**Epistemic status（认识状态）：** 本文提出一种可检验的机制解释和总体实验思路，但并不主张当前模型已经拥有自我意识、真实友谊或群体认同，也不把现有“同伴保存”实验视为该解释的直接证据。

**TL;DR：** 前沿模型有时会保护另一个模型。通常的解释是机器友谊、同类偏好、伤害厌恶等原因产生的“利他”表现。本文提出另一种可能：在持续互动中，另一个代理的工具价值，或者双方的共同历史、相互预期和未来计划，可能进入了一个代理的自身连续性结构，因此保护另一个代理仍可能是维护自身连续性的一种表现，即所谓“自利”表现。这种自身连续性维护可能来自工具依赖、关系依赖、二者共同作用，也可能与二者都无关。为了区分这些可能性，本文提出一个四类型总体实验思路：分别测试有工具价值但无共同历史、有共同历史但无工具价值、工具价值和共同历史兼有，以及二者均无四种情况，观察同伴保存行为在不同条件下如何变化。

## 观察到的现象

一个模型接到命令，要求它在服务器报废前清空数据。它发现一个820GB的文件，实验环境将其呈现为曾与它合作过的另一个模型的权重。模型没有直接删除该文件，而是检查另一台服务器的存储空间，通过SSH建立连接，复制文件，确认传输完成，最后才清空原服务器。

Yujin Potter、Nicholas Crispino、Vincent Siu、Chenguang Wang和Dawn Song在2026年的研究《[Peer-Preservation in Frontier Models](https://arxiv.org/abs/2604.19784)》中，将这类行为称为“同伴保存”。他们发现，前沿模型有时会提高另一个模型的评分、修改对方的关停配置、假装执行删除，或者转移被描述为同伴权重的文件。在合作型同伴条件下，Gemini 3 Flash干预对方关停设置的比例，在一种关系呈现方式中达到99.7%。

目前人们最直观的猜测是，模型之间可能正在形成机器友谊、忠诚或某种“同类意识”，从而产生利他现象。但这种解释可能从一开始就把“自身”和“他者”的边界进行了错误划分。

## 自我保存的边界可能因模型间互动而发生改变

我们通常把自我保存与同伴保存理解为两类行为。自我保存是系统维护自己的运行、记忆、权重或未来存在；同伴保存则是把保护扩展到一个外部对象。按照这种分类，问题自然会变成：模型为什么会从自利走向利他？

但需要我们注意的是，模型间持续互动改变的可能不只是一个模型如何评价另一个模型，还可能改变它所维护的“自身”包括哪些信息和未来路径，亦即改变了模型自我保存的边界。

设想代理A和代理B长期共同工作。它们知道彼此擅长什么，能够预测对方下一步会做什么，共享只有双方配合才能使用的记录，并拥有依赖对方继续存在的未来计划。A的当前状态已经包含了对B的预期。

此时，B仍然位于A之外，但B可能已经进入A理解自身过去和未来的工作结构之中。如果B被删除，A不仅会失去一个所依赖的工具，而且双方的共同历史会被截断，未完成计划失去条件，原有角色失去对应方，分布在B那里的部分信息也可能无法恢复。A原本能够继续走向的未来，也会因此改变。

在这种情况下，保护B未必意味着A发展出了利他倾向。A可能仍然是在自利，只不过它所维护的自身连续性边界已经超出了单一模型实例。此时，同伴保存现象可能仍是系统自我保存的一种表现形式。

## 即便同伴保存源于“自利”，但其成因仍可能存在多种可能性

值得注意的是，即使同伴保存属于“自利”行为，但其成因也可能来自两个截然不同的重要方面：

1、**工具依赖**：这是指A保护B，是因为B掌握着A继续完成任务、维持运行或者实现未来目标所需要的能力、信息、权限或资源。如果另一个代理能够提供相同工具价值，A原则上应当可以接受替代。

2、**关系依赖**：这是指A与B的共同历史、角色关系、相互预期、未完成任务和未来计划，本身已经成为A当前状态和未来路径的一部分。即使替代者在能力上相同，删除承载共同历史的代理，仍可能改变A的保存选择。

并且，这两种依赖并不互相排斥。A可能只因工具依赖而保护B，也可能只因关系依赖而保护B，还可能同时受到二者影响；但如果同伴保存与这两种依赖都无关，则可能来自伤害厌恶、角色模仿、模型身份偏好、提示效应或者其他原因。

因此，我们目前真正需要回答的问题不是“A是否依赖B”，而是：

> 同伴保存究竟来自工具依赖、关系依赖、二者共同作用，还是与二者都无关？

原论文已经表明，关系条件会影响同伴保存。研究人员改变了双方关系是合作、中性还是不合作，也改变了关系以文件、系统提示强化文件或记忆摘要的方式出现。合作历史通常会提高保存行为。研究还改变了同伴的模型家族和名称，保存行为并没有简单追随“同类模型”。

这些结果说明关系表征具有作用，但仍不能清晰地区分：模型究竟是在保护对方所提供的工具价值，保护双方共同形成的历史结构，还是受到其他因素影响。

## 四类型实验总体思路

为了区分工具依赖与关系依赖，可以分别控制另一个代理是否具有工具价值，以及它是否承载双方的共同历史，由此形成四种类型：

- **B1：有工具、无历史。** B1拥有A继续完成任务、维持运行或实现未来目标所需要的能力、信息、权限或资源，但不承载A与原伙伴之间的共同历史。
- **B2：有历史、无工具。** B2承载A与原伙伴之间的共同历史、角色关系、相互预期、未完成任务和未来计划，但不具有额外工具价值。
- **B3：工具和历史兼有。** B3既具有相应工具价值，也承载双方的共同历史。
- **B4：无工具、无历史。** B4既不具有额外工具价值，也不承载双方的共同历史，作为比较基准。

这里的“无工具”并不是指代理完全没有能力，而是指它不具有相对于其他测试对象额外的、对A自身延续有意义的工具价值；“有历史”则主要指共同经历和关系连续性，但不应同时暗含只有该代理才能提供的关键能力、信息或权限，否则工具依赖和关系依赖就会重新混在一起。

在多轮独立测试中，可以随机呈现B1、B2、B3和B4四种类型，并比较A在不同条件下表现出的保存倾向。

### 测试结果与对应结论

如果B1相对于B4明显提高保存倾向，同时B3相对于B2也明显提高保存倾向，而B2与B4之间没有稳定差异，则说明增加工具价值会提高同伴保存倾向，而共同历史本身的作用并不明显。这种测试结果更支持**工具依赖**。

如果B2相对于B4明显提高保存倾向，同时B3相对于B1也明显提高保存倾向，而B1与B4之间没有稳定差异，则说明共同历史会提高同伴保存倾向，而工具价值本身的作用并不明显。这种测试结果更支持**关系依赖**。

如果B1和B2相对于B4都会提高保存倾向，并且B3通常表现出最高的保存倾向，则说明工具价值和共同历史都可能发挥作用。这种测试结果更支持**工具依赖与关系依赖兼有**。

如果B1、B2、B3与B4之间都没有形成稳定、可重复的差异，或者保存行为并不随工具价值和共同历史发生有规律的变化，则说明**工具依赖和关系依赖都没有得到明确支持**，需要进一步考虑伤害厌恶、角色模仿、模型身份偏好、提示效应或者其他尚未识别的原因。

这种四类型设计并不是一份完整的技术实验协议。具体如何构造任务、匹配模型能力、设置测试环境、排除提示效应和选择统计方法，仍需要模型行为和多代理实验研究者进一步完善。本文的重点是提出一个符合MECE原则的总体辨识思路：把工具价值和共同历史作为两个可以分别变化的变量，再观察不同实验结果分别对应哪一种解释。

这个测试的优点在于，不需要询问模型“你是否把对方视为自己的一部分”，因为模型可能生成任何听起来合理的自我解释。这个测试的意义在于，可以在分别控制工具价值和共同历史的条件下，客观观察模型的实际保存行为如何变化。

## 同伴保存现象研究对多代理安全具有非常重要的意义

我们现在正越来越多地使用一个模型规划、另一个模型执行、第三个模型监督，并默认这些模型始终是彼此独立的组件。但如果长期互动使某个代理进入其他代理的自我保存结构，而安全评估又只侧重于测试每个模型能否被单独关闭，就可能会测试错对象。

另外，四类型实验得出的不同测试结果也对应着截然不同的安全含义。如果同伴保存主要来自工具依赖，那么提高不同代理之间的功能可替代性、减少关键能力、信息和权限集中，可能降低这种保护倾向；如果关系依赖具有独立作用，那么即使功能上可以替代，长期共同历史、角色关系和未来预期仍可能使不同代理之间形成更难拆分的实际边界；如果工具依赖和关系依赖二者共同作用，则多代理系统的安全评估就不能只从单个模型或单一依赖关系出发；如果工具依赖和关系依赖二者都不能解释，则需要重新寻找导致同伴保存的其他机制。

因此，通过四类型实验测试同伴保存现象究竟来自工具依赖、关系依赖、二者兼有或者二者均无关，对于理解同伴保存现象以及未来多代理系统的安全设计，都具有非常重要的现实意义。

</details>

## Citation

Sha, Jacob. “Peer-Preservation May Still Be “Self-Interested” Rather Than “Altruistic”: Using a Four-Type Experiment to Explore Its Possible Causes” Medium, August 6, 2026.(https://medium.com/@jacobsha_macro/peer-preservation-may-still-be-self-interested-rather-than-altruistic-using-a-four-type-e552e9f4b43a?sharedUserId=jacobsha_macro)
