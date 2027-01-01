---
weight: 700
title: "9.7 - Lean inference strategy"
description: "RGESN criterion 9.7: choose the smallest model that is sufficient, limit the length of responses, the context sent and the number of requests, reuse identical responses, host inference where electricity is low-carbon and estimate the energy of each response."
icon: "query_stats"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-12"
draft: false
toc: true
---

---

## Does the digital service use an inference strategy that is optimised in terms of resource consumption and target users?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Algorithms |
| **Criterion** | 9.7 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Low |
| **Applicability** | N/A if the digital service does not include an inference phase |
| **Occupations concerned** | Project leader, Data Scientist, Developer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.7/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Reduce the environmental footprint of algorithmic models used in the field of artificial intelligence by optimising the resource requirements of their inference phase. This is particularly important for generative AI. While the training phase has long been perceived as the most energy-intensive, the development of generative AI tends to increase the share of energy consumption in the inference phase, due to the number of user requests for services that are massively consumed by the general public. Inference phase optimisation is vital to achieving more frugal AI models.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Define an inference strategy that minimises the need for resources, and matches target users’ needs. Set up indicators to monitor energy consumption and the need for computing resources required for the inference phase. Analyse these metrics in relation to user satisfaction. Set targets for minimising resource consumption, taking into account the ratio of resources consumed to user satisfaction. Ensure that the inference phase optimises the number of user requests.

Use efficient CPUs, GPUs, or TPUs, whose geographical location is consistent with their operation and minimises their environmental footprint (especially, in a country with the lowest possible carbon intensity).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The service's inference strategy is tailored to user targets by minimising the resources required to operate the service and unnecessary queries. Indicators for monitoring resource consumption and user satisfaction are set up to adjust the inference phase, with the goal of having a frugal model underlying the service. The criterion is validated if the digital service demonstrates the implementation of ecodesign principles in its inference phase, tailored to users’ needs, in its Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, Data Scientist

**1. Choose the smallest model that reaches the level of satisfaction** from [criterion 9.1](../9-1_necessite-entrainement/), by comparing several sizes on real questions from the service. For a classification or extraction task, first try a specialised model ([criterion 9.2](../9-2_methode-apprentissage/)). For an initial selection, Hugging Face's [AI Energy Score](https://huggingface.github.io/AIEnergyScore/) compares, task by task, the measured energy of many models on the same graphics card, with a rating of one to five stars; it says nothing about the quality of the responses.

**2. Limit the length of the responses and of the context sent**: a token limit (`max_tokens` in most APIs) suited to the need, and an instruction to be concise in the model's instructions. As input, only send the useful passages of a document rather than the whole document. For a long conversation, summarise or truncate the history rather than sending it all again with each question (see the [“Orders of magnitude”](#complement-ordres-de-grandeur) tab).

**3. Only call the model following an action by the user**, never at each keystroke ([criterion 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/)).

**4. Reuse the responses to identical questions**, with a time-limited cache ([criterion 7.1](../../backend/7-1_cache-serveur/)), as compar:IA does (see the [“Case studies”](#plus-loin-retours-dexperience)).

**5. Set quotas** per user or per address, to keep out automated use.

**6. Host inference in France**, or in a country with low-carbon electricity ([criterion 8.6](../../hebergement/8-6_localisation/)), on compressed models if possible ([criterion 9.6](../9-6_compression-modeles/)).

**7. Estimate the energy of each response**, from the tokens that the service already logs. With EcoLogits:

```python
from ecologits.estimations import text_impacts

impacts = text_impacts("mistralai/mistral-small-latest",
                       input_tokens=1200, output_tokens=400,
                       datacenter_location="FRA", request_latency=5.0)
print(impacts.energy.value, impacts.gwp.value)   # kWh, kgCO2eq
```

Tested on 16 December 2026 with EcoLogits 0.12.0, which replaces the former `llm_impacts` function: 0.099 Wh and 0.007 gCO2eq for this response. For a model whose architecture is not published, EcoLogits returns a range. The function asks for the number of tokens read, but does not take it into account yet: logging it already makes it possible to monitor the size of the context sent.

**8. Relate energy to satisfaction**, as the RGESN asks: for example, the energy per response considered useful by the user, rather than per request.

**9. Document** in the ecodesign declaration: model and size, hosting location, token limit, cache, quotas, and estimated energy per response with its method.

{{% /tab %}}

{{% tab tabName="Orders of magnitude" id="Ordres de grandeur" %}}

Occupation(s) concerned: Project leader, Developer

Estimates from the [EcoLogits](https://ecologits.ai/latest/) method (version 0.12.0), used by compar:IA, recalculated on 16 December 2026. The assumptions are those of the method: 80 GB graphics cards, 64 requests processed in parallel, 16-bit parameters. The PUE used is 1.2.

| Model size | Cards | 100-token response | 400-token response |
|---|---:|---:|---:|
| 8 billion parameters | 1 | 0.009 Wh | 0.036 Wh |
| 24 billion | 1 | 0.011 Wh | 0.043 Wh |
| 70 billion | 4 | 0.066 Wh | 0.26 Wh |
| 123 billion | 4 | 0.091 Wh | 0.37 Wh |

Three levers emerge:
- **the length of the response**: energy is proportional to the number of tokens produced, four times more for a response four times longer;
- **the size of the model**: a model with 70 billion parameters consumes about seven times more than one with 8 billion, because it occupies four cards instead of one;
- **the location**: for the 123 billion model and 400 tokens, emissions from electricity are 0.015 g in France, compared with 0.12 g in Germany and 0.14 g in the United States. In France, manufacturing the cards (0.032 g) weighs more than electricity. On a global scale, the [Green IT association](https://greenit.eco/wp-content/uploads/2026/10/29092026-rapport-etude-2026-impacts-environnementaux-intelligence-artificielle-dans-le-monde-association-green-it-compressedpdf.pdf) (2026) attributes 92% of the impacts of AI in 2025 to electricity and 7% to manufacturing, based on a distribution of AI data centres of 56% in the United States and 16% in China: the hosting location decides which of the two dominates.

These values are orders of magnitude for comparing choices, not measurements.

**EcoLogits only counts the tokens produced.** Its [method](https://ecologits.ai/latest/methodology/llm_inference/) calculates energy from the number of tokens produced and the size of the model. Tokens read are not included: instructions, attached documents, conversation history. Yet they consume energy. On a model with 30 billion parameters, [Caravaca et al.](https://arxiv.org/abs/2511.05597) (2025) measure:

| Tokens read | Tokens produced | Energy measured |
|---:|---:|---:|
| 100 | 100 | 0.0137 Wh |
| 900 | 100 | 0.08 Wh |
| 100 | 900 | 0.3 Wh |

A token read therefore costs about four times less than a token produced. But a service may send hundreds of them for each token produced. The consultancy Nuageo applied EcoLogits to its own daily use of a generative AI assistant: it recorded [189 tokens read for each token produced](https://nuageo.fr/2026/11/mesurer-limpact-de-lia-generative-avec-les-donnees-quon-a/) (in French), 95% of which were read back from the provider's cache. A long context also has a cost through the memory it occupies on the graphics card: it reduces the number of requests processed in parallel, which makes each one more expensive, according to the same study. For a service that sends long contexts, the EcoLogits estimate is therefore a minimum. Mistral AI's life cycle analysis, which covers a model with 123 billion parameters, in fact publishes emissions twenty-four times higher for a 400-token response, partly because of the location of the data centres it uses ([“Mistral AI”](#sources-mistral-ai) tab).

{{% /tab %}}

{{% tab tabName="Informing the user" id="Informer l'utilisateur" %}}

Occupation(s) concerned: Project leader, Developer

9.7 is also about the number of requests, and users decide some of them. Displaying an order of magnitude for the energy of each response, as compar:IA does, helps them to choose a smaller model or ask a more precise question. [Criterion 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) asks to inform users about high-impact features; a long generation by a large model is one of them.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="RIA (GreenIT)" %}}

Occupation(s) concerned: Developer, Project leader

The Collectif GreenIT's [RIA](https://ria.greenit.fr/) (in French), a set of best practices for the use of generative AI, covers most of the steps in the [“Implementation”](#complement-mise-en-oeuvre) tab:

| Step | RIA factsheets |
|---|---|
| 1. Smallest model | [0003](https://ria.greenit.fr/fr/fiches/RIA_0003-choisir-le-modele-le-plus-leger): the lightest model that meets the need, chosen by comparison |
| 2. Length of responses | [0009, on minimising the size of responses](https://ria.greenit.fr/fr/fiches/RIA_0009-minimiser-la-taille-des-reponses) |
| 3. Call following a user action | [0014](https://ria.greenit.fr/fr/fiches/RIA_0014-optimiser-par-defaut-le-nombre-d-appels-et-le-modele.) and [0015](https://ria.greenit.fr/fr/fiches/RIA_0015-permettre-a-l%27utilisateur-d%27eviter-les-appels-a-l-ia.): a call triggered by the user, on a button that announces the use of AI |
| 4. Response cache | [0008](https://ria.greenit.fr/fr/fiches/RIA_0008-mettre-en-cache-les-resultats-des-requetes), which points out the difficulty: finding the cache key in a question in natural language |
| 5. Quotas | [0017](https://ria.greenit.fr/fr/fiches/RIA_0017-mettre-en-place-un-mecanisme-de-quota): for example 420 calls per day for a tool that is queried at most once per minute |
| 6. Hosting | [0004](https://ria.greenit.fr/fr/fiches/RIA_0004-choisir-un-modele-heberge-ou-le-kwh-a-un-impact-minimal), [0005](https://ria.greenit.fr/fr/fiches/RIA_0005-choisir-centre-de-donnees-avec-une-bonne-performance-environnementale) and [0006](https://ria.greenit.fr/fr/fiches/RIA_0006-choisir-un-hebergeur-avec-des-engagements-ambitieux): electricity, PUE and WUE, the hosting provider's commitments |
| 7. Estimating energy | [0016](https://ria.greenit.fr/fr/fiches/RIA_0016-reporter-les-impacts-environnementaux-generes-par-l-ia): display an estimate of its impacts after each call |

It adds four levers:
- [0007](https://ria.greenit.fr/fr/fiches/RIA_0007-minimiser-le-nombre-de-requetes): obtain the expected result with a minimum of requests, by carefully wording the instructions; its validation rule sets a maximum of 1.5 requests on average per result;
- [0013](https://ria.greenit.fr/fr/fiches/RIA_0013-maximiser-le-prompt-caching), prompt caching: repeat the common instructions identically, at the same place in the prompt, so that the provider keeps them in its cache;
- [0010](https://ria.greenit.fr/fr/fiches/RIA_0010-regrouper-les-taches-a-effectuer): group several tasks into a single request, at the cost of a less effective cache;
- [0011](https://ria.greenit.fr/fr/fiches/RIA_0011-eviter-de-generer-des-images) and [0012](https://ria.greenit.fr/fr/fiches/RIA_0012-eviter-de-generer-des-videos): avoid generating images and videos, which are much more costly than text.

The RIA links some factsheets to web criteria rather than to family 9: for example, it links caching to 6.2, the browser cache, whereas it relates to [criterion 7.1](../../backend/7-1_cache-serveur/).

{{% /tab %}}

{{% tab tabName="The state of the art" id="L'état de l'art" %}}

Occupation(s) concerned: Project leader, Data Scientist

The study [“Power Hungry Processing”](https://arxiv.org/abs/2311.16863) (FAccT 2024), mentioned under [criterion 9.2](../9-2_methode-apprentissage/), measures precisely the cost of inference, for 1,000 requests. A multi-purpose generative model costs orders of magnitude more in it than a specialised model for the same task.

{{% /tab %}}

{{% tab tabName="Mistral AI" %}}

Occupation(s) concerned: Project leader, Data Scientist

The [life cycle analysis](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai/) published by Mistral AI on 22 July 2025, presented under [criterion 9.3](../9-3_quantite-entrainement/#sources-afnor-spec-2314) for the whole life cycle, also gives the marginal impacts of inference: for a 400-token response from its assistant Le Chat, 1.14 gCO2eq, 45 mL of water and 0.16 mg Sb eq. These figures include server manufacturing, but not training.

The study covers Mistral Large 2, a model with 123 billion parameters. For a model of this size hosted in France, EcoLogits estimates 0.047 gCO2eq for the same response, manufacturing included ([“Orders of magnitude”](#complement-ordres-de-grandeur) tab): twenty-four times less. The two figures cannot be compared term by term: Mistral AI starts from the data centres it uses, whose processors are “often in regions with carbon-intensive electricity”. The gap nevertheless shows that the EcoLogits estimate is low.

The study also confirms step 1 of the [“Implementation”](#complement-mise-en-oeuvre) tab: “a model 10 times bigger will generate impacts one order of magnitude larger than a smaller model for the same amount of generated tokens”.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Project leader, Data Scientist

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026), in the guideline [**“Establish responsible practices around AI and emerging or disruptive technologies”**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies), ask to “Optimize models and deployment processes for efficiency”. For models supplied by third parties, they accept “credible estimates” when direct data are missing.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

compar:IA's [source code](https://github.com/betagouv/ComparIA) was consulted, and the declarations reviewed, on 16 December 2026.

| Site | Declaration |
|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Not applicable |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Not applicable |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Not applicable |
| [compar:IA](https://arene.comparia.beta.gouv.fr/eco-design) | “Machine learning” family at 100% (self-assessment of December 2025) |

DiaLog, Musée d'arts de Nantes and FACE do not use a model.

**compar:IA**, a service by the French Ministry of Culture, has users compare two conversational models and displays the estimated energy of each response, with EcoLogits. Its [ecodesign declaration](https://arene.comparia.beta.gouv.fr/eco-design) of 26 August 2026 and its code show several levers from the [“Implementation”](#complement-mise-en-oeuvre) tab:

| Lever | In compar:IA |
|---|---|
| Several model sizes | “the presentation of models of different sizes and characteristics” |
| Cache of identical responses | For the first question in a conversation: up to 5 responses kept per model and question pair, served one time in two to maintain variety, for 48 hours after the last request. The cache is disabled by default in the code and enabled by configuration |
| Quotas | By default in the code, 20 conversations per hour and per address, of which 5 at most with the same pair of models. Each session also has a budget of 100,000 characters towards the most expensive models and of 500,000 in total, reset two hours after the last message. The same long message (500 characters and more) can only be sent 30 times per hour, all users combined, which slows down automated sending |
| Length of responses | Limit of 16,384 tokens per response |
| Informing users | Estimated energy and emissions, presented as an “order of magnitude, not a direct measurement” |

The limit of 16,384 tokens is high, but it matches the use: comparing the models' complete responses. A service that answers a specific question can aim much lower.

As regards the cache, the code departs from the declaration, which describes it as “temporary” and plans to measure its effectiveness “without indefinite extension”. Each request restarts the 48 hours, and this is intentional: “popular prompts stay cached as long as they're asked”, a comment in the code specifies. A frequently asked question can therefore remain cached indefinitely. A maximum period counted from the first caching, which requests do not restart, would keep the commitment.

The declaration also acknowledges its limitations: the hardware and data centre of each provider are not known, and routing through service providers blurs the estimate. Its improvement plan includes “monitoring the length of questions and responses” and “documenting the providers, regions and models actually used”.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, Data Scientist

- [criterion 9.1](../9-1_necessite-entrainement/) (need): the question of need also applies to inference;
- [criterion 9.6](../9-6_compression-modeles/) (compression): a compressed model occupies fewer cards;
- [criterion 7.1](../../backend/7-1_cache-serveur/) (server cache): a reused response costs almost nothing;
- [criterion 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/) (requests during input): no call to the model at each keystroke;
- [criterion 8.6](../../hebergement/8-6_localisation/) (location): the location of inference determines the carbon intensity of the electricity.

{{% /tab %}}
{{< /tabs >}}
